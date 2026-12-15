#!/usr/bin/env python3
"""Offline unit & regression tests for Dual-Account Gmail MCP Server (gmail_mcp_server.py).

Covers:
  - Thread-local Gmail service cache, mtime_ns invalidation, expired-token reload,
    cross-thread isolation, and symlink/mode-0600 enforcement on every call.
  - HTTP batching (new_batch_http_request) order preservation and fail-closed error
    propagation in gmail_status, gmail_search_messages, and gmail_list_drafts.
  - READ_NUM_RETRIES propagation across read endpoints.
  - Core security invariants (scope allowlist, Send-As validation, attachment jail).
"""

from __future__ import annotations

import base64
import json
import os
from pathlib import Path
import sys
import tempfile
import threading
import types
import unittest
from unittest import mock

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))


def _install_offline_import_stubs_if_needed() -> None:
    """Allow offline unit tests to run inside sealed sandboxes without the venv."""
    try:
        import googleapiclient  # noqa: F401
        import mcp.server  # noqa: F401
        return
    except ImportError:
        pass

    def _pkg(name: str) -> types.ModuleType:
        mod = sys.modules.get(name)
        if mod is None:
            mod = types.ModuleType(name)
            sys.modules[name] = mod
        return mod

    _pkg("google")
    _pkg("google.auth")
    _pkg("google.auth.transport")
    _pkg("google.auth.transport.requests").Request = object
    _pkg("google.oauth2")
    _pkg("google.oauth2.credentials").Credentials = object
    _pkg("google_auth_oauthlib")
    _pkg("google_auth_oauthlib.flow").InstalledAppFlow = object
    _pkg("googleapiclient")
    _pkg("googleapiclient.discovery").build = lambda *a, **kw: None
    _pkg("mcp")

    class _StubMCPServer:
        def __init__(self, *args, **kwargs) -> None:
            pass

        def tool(self):
            def _decorator(fn):
                return fn
            return _decorator

        def run(self, *args, **kwargs) -> None:
            pass

    _pkg("mcp.server").MCPServer = _StubMCPServer


_install_offline_import_stubs_if_needed()
import gmail_mcp_server as gms


class _FakeExecute:
    """Minimal googleapiclient HttpRequest stand-in recording num_retries."""

    def __init__(self, response: object, retry_log: list[tuple[str, int | None]], label: str) -> None:
        self._response = response
        self._retry_log = retry_log
        self._label = label

    def execute(self, num_retries: int | None = None) -> object:
        self._retry_log.append((self._label, num_retries))
        return self._response


class _FakeBatch:
    """Deterministic BatchHttpRequest stand-in supporting out-of-order and fault injection."""

    def __init__(
        self,
        callback,
        *,
        reverse_order: bool = False,
        fail_ids: dict[str, Exception] | None = None,
    ) -> None:
        self._callback = callback
        self._reverse_order = reverse_order
        self._fail_ids = fail_ids or {}
        self.requests: list[tuple[str, _FakeExecute]] = []
        self.executed = False

    def add(self, request: _FakeExecute, request_id: str) -> None:
        self.requests.append((request_id, request))

    def execute(self) -> None:
        self.executed = True
        seq = list(reversed(self.requests)) if self._reverse_order else list(self.requests)
        for req_id, req in seq:
            if req_id in self._fail_ids:
                self._callback(req_id, None, self._fail_ids[req_id])
            else:
                self._callback(req_id, req._response, None)


class _FakeGmailService:
    """Configurable mock for googleapiclient Gmail v1 Resource."""

    def __init__(
        self,
        *,
        profile: dict | None = None,
        labels: dict[str, dict] | None = None,
        messages_list: dict | None = None,
        messages_by_id: dict[str, dict] | None = None,
        drafts_list: dict | None = None,
        drafts_by_id: dict[str, dict] | None = None,
        threads_by_id: dict[str, dict] | None = None,
        attachments_by_id: dict[str, dict] | None = None,
        send_as: list[dict] | None = None,
        batch_reverse: bool = False,
        batch_fail_ids: dict[str, Exception] | None = None,
    ) -> None:
        self.retry_log: list[tuple[str, int | None]] = []
        self.batches: list[_FakeBatch] = []
        self._profile = profile or {
            "emailAddress": "orleacock@gmail.com",
            "messagesTotal": 100,
            "threadsTotal": 50,
        }
        self._labels = labels or {}
        self._messages_list = messages_list or {"messages": []}
        self._messages_by_id = messages_by_id or {}
        self._drafts_list = drafts_list or {"drafts": []}
        self._drafts_by_id = drafts_by_id or {}
        self._threads_by_id = threads_by_id or {}
        self._attachments_by_id = attachments_by_id or {}
        self._send_as = send_as or [
            {"sendAsEmail": "orleacock@gmail.com", "isPrimary": True, "verificationStatus": "accepted"}
        ]
        self._batch_reverse = batch_reverse
        self._batch_fail_ids = batch_fail_ids or {}

    def new_batch_http_request(self, callback=None) -> _FakeBatch:
        batch = _FakeBatch(
            callback,
            reverse_order=self._batch_reverse,
            fail_ids=self._batch_fail_ids,
        )
        self.batches.append(batch)
        return batch

    def users(self):
        svc = self

        class _Labels:
            def get(self, userId: str, id: str):
                return _FakeExecute(svc._labels.get(id, {"messagesTotal": 0, "messagesUnread": 0}), svc.retry_log, f"labels.get:{id}")

        class _Attachments:
            def get(self, userId: str, messageId: str, id: str):
                return _FakeExecute(svc._attachments_by_id[id], svc.retry_log, "attachments.get")

        class _Messages:
            def list(self, **kwargs):
                return _FakeExecute(svc._messages_list, svc.retry_log, f"messages.list:{kwargs.get('q', '')}")

            def get(self, userId: str, id: str, **kwargs):
                return _FakeExecute(svc._messages_by_id[id], svc.retry_log, f"messages.get:{id}")

            def attachments(self):
                return _Attachments()

        class _Drafts:
            def list(self, **kwargs):
                return _FakeExecute(svc._drafts_list, svc.retry_log, "drafts.list")

            def get(self, userId: str, id: str, **kwargs):
                return _FakeExecute(svc._drafts_by_id[id], svc.retry_log, f"drafts.get:{id}")

        class _Threads:
            def get(self, userId: str, id: str, **kwargs):
                return _FakeExecute(svc._threads_by_id[id], svc.retry_log, "threads.get")

        class _SendAs:
            def list(self, userId: str):
                return _FakeExecute({"sendAs": svc._send_as}, svc.retry_log, "sendAs.list")

        class _Settings:
            def sendAs(self):
                return _SendAs()

        class _Users:
            def getProfile(self, userId: str):
                return _FakeExecute(svc._profile, svc.retry_log, "getProfile")

            def labels(self):
                return _Labels()

            def messages(self):
                return _Messages()

            def drafts(self):
                return _Drafts()

            def threads(self):
                return _Threads()

            def settings(self):
                return _Settings()

        return _Users()


class _FakeCreds:
    def __init__(self, valid: bool = True) -> None:
        self.valid = valid


def _write_secure_token(cfg_dir: Path, filename: str, scopes: list[str] | None = None) -> Path:
    cfg_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(cfg_dir, 0o700)
    token_path = cfg_dir / filename
    payload = {"scopes": scopes if scopes is not None else list(gms.SCOPES)}
    token_path.write_text(json.dumps(payload), encoding="utf-8")
    os.chmod(token_path, 0o600)
    return token_path


class TestThreadLocalServiceCache(unittest.TestCase):
    def setUp(self) -> None:
        if hasattr(gms._THREAD_LOCAL, "gmail_services"):
            delattr(gms._THREAD_LOCAL, "gmail_services")

    def tearDown(self) -> None:
        if hasattr(gms._THREAD_LOCAL, "gmail_services"):
            delattr(gms._THREAD_LOCAL, "gmail_services")

    def test_cache_hit_and_mtime_invalidation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg_dir = Path(tmp) / "cfg"
            tok = _write_secure_token(cfg_dir, "token_personal.json")
            creds1 = _FakeCreds(valid=True)
            creds2 = _FakeCreds(valid=True)
            svc1, svc2 = object(), object()

            with mock.patch.dict(os.environ, {"AGY_GMAIL_CONFIG_DIR": str(cfg_dir)}), \
                 mock.patch.object(gms, "load_credentials", side_effect=[creds1, creds2]) as m_load, \
                 mock.patch.object(gms, "build", side_effect=[svc1, svc2]) as m_build:
                self.assertIs(gms.get_gmail_service("personal"), svc1)
                # Second call hits thread-local cache
                self.assertIs(gms.get_gmail_service("personal"), svc1)
                self.assertEqual(m_load.call_count, 1)
                self.assertEqual(m_build.call_count, 1)

                # Bump mtime_ns -> forces reload
                st = os.lstat(tok)
                os.utime(tok, ns=(st.st_atime_ns, st.st_mtime_ns + 1_000_000))
                self.assertIs(gms.get_gmail_service("personal"), svc2)
                self.assertEqual(m_load.call_count, 2)
                self.assertEqual(m_build.call_count, 2)

    def test_expired_creds_invalidate_cache(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg_dir = Path(tmp) / "cfg"
            _write_secure_token(cfg_dir, "token_personal.json")
            creds1 = _FakeCreds(valid=True)
            creds2 = _FakeCreds(valid=True)
            svc1, svc2 = object(), object()

            with mock.patch.dict(os.environ, {"AGY_GMAIL_CONFIG_DIR": str(cfg_dir)}), \
                 mock.patch.object(gms, "load_credentials", side_effect=[creds1, creds2]) as m_load, \
                 mock.patch.object(gms, "build", side_effect=[svc1, svc2]):
                self.assertIs(gms.get_gmail_service("personal"), svc1)
                creds1.valid = False
                self.assertIs(gms.get_gmail_service("personal"), svc2)
                self.assertEqual(m_load.call_count, 2)

    def test_thread_isolation_gives_independent_services(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg_dir = Path(tmp) / "cfg"
            _write_secure_token(cfg_dir, "token_personal.json")
            results: list[object] = []

            def _worker() -> None:
                results.append(gms.get_gmail_service("personal"))

            with mock.patch.dict(os.environ, {"AGY_GMAIL_CONFIG_DIR": str(cfg_dir)}), \
                 mock.patch.object(gms, "load_credentials", side_effect=lambda _: _FakeCreds(valid=True)), \
                 mock.patch.object(gms, "build", side_effect=lambda *a, **kw: object()):
                t1 = threading.Thread(target=_worker)
                t2 = threading.Thread(target=_worker)
                t1.start()
                t2.start()
                t1.join()
                t2.join()

            self.assertEqual(len(results), 2)
            self.assertIsNot(results[0], results[1])

    def test_insecure_mode_or_symlink_rejected_even_when_cached(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg_dir = Path(tmp) / "cfg"
            tok = _write_secure_token(cfg_dir, "token_personal.json")
            with mock.patch.dict(os.environ, {"AGY_GMAIL_CONFIG_DIR": str(cfg_dir)}), \
                 mock.patch.object(gms, "load_credentials", return_value=_FakeCreds(valid=True)), \
                 mock.patch.object(gms, "build", return_value=object()):
                gms.get_gmail_service("personal")
                # Loosen permissions to 0644 -> must fail closed before returning cached svc
                os.chmod(tok, 0o644)
                with self.assertRaisesRegex(RuntimeError, "Insecure permissions"):
                    gms.get_gmail_service("personal")


class TestBatchedGmailEndpoints(unittest.TestCase):
    def test_gmail_status_batches_radar_labels_and_handles_partial_label_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg_dir = Path(tmp) / "cfg"
            _write_secure_token(cfg_dir, "token_personal.json")
            fake_svc = _FakeGmailService(
                labels={
                    "INBOX": {"messagesTotal": 42, "messagesUnread": 7},
                    "UNREAD": {"messagesTotal": 9, "messagesUnread": 9},
                },
                messages_list={"resultSizeEstimate": 3},
                batch_fail_ids={"SPAM": RuntimeError("temporary 503")},
            )

            with mock.patch.dict(os.environ, {"AGY_GMAIL_CONFIG_DIR": str(cfg_dir)}), \
                 mock.patch.object(gms, "get_gmail_service", return_value=fake_svc):
                res = gms.gmail_status()

            personal = res["accounts"]["personal"]
            self.assertTrue(personal["ready"])
            self.assertEqual(len(fake_svc.batches), 1)
            self.assertTrue(fake_svc.batches[0].executed)
            self.assertEqual(len(fake_svc.batches[0].requests), 8)
            self.assertEqual(personal["visibility_radar"]["INBOX"]["messages_unread"], 7)
            self.assertIsNone(personal["visibility_radar"]["SPAM"])
            self.assertEqual(personal["visibility_radar"]["unread_outside_inbox_estimate"], 3)
            # Confirm READ_NUM_RETRIES passed on non-batch reads
            retry_map = dict(fake_svc.retry_log)
            self.assertEqual(retry_map["getProfile"], gms.READ_NUM_RETRIES)
            self.assertEqual(retry_map["sendAs.list"], gms.READ_NUM_RETRIES)
            self.assertEqual(retry_map["messages.list:is:unread -in:inbox -in:spam -in:trash"], gms.READ_NUM_RETRIES)

    def test_gmail_search_messages_preserves_order_on_out_of_order_batch_callbacks(self) -> None:
        fake_svc = _FakeGmailService(
            messages_list={"messages": [{"id": "m1"}, {"id": "m2"}, {"id": "m3"}]},
            messages_by_id={
                "m1": {"id": "m1", "threadId": "t1", "snippet": "first", "labelIds": ["INBOX"], "payload": {"headers": [{"name": "Subject", "value": "S1"}]}},
                "m2": {"id": "m2", "threadId": "t2", "snippet": "second", "labelIds": ["INBOX"], "payload": {"headers": [{"name": "Subject", "value": "S2"}]}},
                "m3": {"id": "m3", "threadId": "t3", "snippet": "third", "labelIds": ["INBOX"], "payload": {"headers": [{"name": "Subject", "value": "S3"}]}},
            },
            batch_reverse=True,
        )

        with mock.patch.object(gms, "get_gmail_service", return_value=fake_svc):
            out = gms.gmail_search_messages(account="personal", query="in:inbox", max_results=5)

        self.assertEqual(len(fake_svc.batches), 1)
        self.assertEqual([m["id"] for m in out["messages"]], ["m1", "m2", "m3"])
        self.assertEqual([m["subject"] for m in out["messages"]], ["S1", "S2", "S3"])
        self.assertEqual(dict(fake_svc.retry_log)["messages.list:in:inbox"], gms.READ_NUM_RETRIES)

    def test_gmail_search_messages_fails_closed_on_batch_error(self) -> None:
        fake_svc = _FakeGmailService(
            messages_list={"messages": [{"id": "m1"}, {"id": "m2"}]},
            messages_by_id={
                "m1": {"id": "m1", "threadId": "t1", "snippet": "ok", "payload": {"headers": []}},
                "m2": {"id": "m2", "threadId": "t2", "snippet": "ok", "payload": {"headers": []}},
            },
            batch_fail_ids={"1": RuntimeError("429 rateLimitExceeded")},
        )
        with mock.patch.object(gms, "get_gmail_service", return_value=fake_svc):
            with self.assertRaisesRegex(RuntimeError, "429 rateLimitExceeded"):
                gms.gmail_search_messages(account="personal", query="in:inbox")

    def test_gmail_list_drafts_batches_preserves_order_and_fails_closed(self) -> None:
        fake_svc = _FakeGmailService(
            drafts_list={"drafts": [{"id": "d1"}, {"id": "d2"}]},
            drafts_by_id={
                "d1": {"id": "d1", "message": {"id": "dm1", "threadId": "dt1", "snippet": "one", "payload": {"headers": [{"name": "Subject", "value": "D1"}]}}},
                "d2": {"id": "d2", "message": {"id": "dm2", "threadId": "dt2", "snippet": "two", "payload": {"headers": [{"name": "Subject", "value": "D2"}]}}},
            },
            batch_reverse=True,
        )
        with mock.patch.object(gms, "get_gmail_service", return_value=fake_svc):
            out = gms.gmail_list_drafts(account="personal", max_results=10)

        self.assertEqual(len(fake_svc.batches), 1)
        self.assertEqual([d["draft_id"] for d in out["drafts"]], ["d1", "d2"])
        self.assertIn("compose=dm1", out["drafts"][0]["gmail_web_urls"]["draft_compose_url"])
        self.assertEqual(dict(fake_svc.retry_log)["drafts.list"], gms.READ_NUM_RETRIES)

        # Fail closed when a draft batch callback returns an error
        failing_svc = _FakeGmailService(
            drafts_list={"drafts": [{"id": "d1"}]},
            drafts_by_id={"d1": {"id": "d1", "message": {}}},
            batch_fail_ids={"0": RuntimeError("503 backendError")},
        )
        with mock.patch.object(gms, "get_gmail_service", return_value=failing_svc):
            with self.assertRaisesRegex(RuntimeError, "503 backendError"):
                gms.gmail_list_drafts(account="personal")

    def test_get_thread_and_save_attachment_pass_read_retries(self) -> None:
        raw_b64 = base64.urlsafe_b64encode(b"hello world").decode("ascii")
        fake_svc = _FakeGmailService(
            threads_by_id={
                "t123": {
                    "id": "t123",
                    "messages": [
                        {
                            "id": "m123",
                            "labelIds": ["INBOX"],
                            "payload": {
                                "mimeType": "text/plain",
                                "headers": [{"name": "Subject", "value": "Test"}],
                                "body": {"data": raw_b64},
                            },
                        }
                    ],
                }
            },
            attachments_by_id={"att1": {"data": raw_b64}},
        )
        with tempfile.TemporaryDirectory() as tmp:
            jail = Path(tmp) / "attachments"
            with mock.patch.dict(os.environ, {"AGY_GMAIL_ATTACHMENT_DIR": str(jail)}), \
                 mock.patch.object(gms, "get_gmail_service", return_value=fake_svc):
                thread_res = gms.gmail_get_thread("personal", "t123")
                self.assertEqual(thread_res["message_count"], 1)
                self.assertIn("hello world", thread_res["messages"][0]["body"])

                att_res = gms.gmail_save_attachment("personal", "m123", "att1", "note.txt")
                self.assertTrue(Path(att_res["saved_path"]).exists())

        retry_map = dict(fake_svc.retry_log)
        self.assertEqual(retry_map["threads.get"], gms.READ_NUM_RETRIES)
        self.assertEqual(retry_map["attachments.get"], gms.READ_NUM_RETRIES)


class TestSecurityInvariants(unittest.TestCase):
    def test_verify_token_scopes_rejects_overprivileged_and_empty(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / "cfg"
            ok_tok = _write_secure_token(cfg, "ok.json", list(gms.SCOPES))
            gms.verify_token_scopes(ok_tok)

            bad_tok = _write_secure_token(cfg, "bad.json", [*gms.SCOPES, "https://www.googleapis.com/auth/gmail.send"])
            with self.assertRaisesRegex(RuntimeError, "Over-privileged OAuth scopes"):
                gms.verify_token_scopes(bad_tok)

            empty_tok = _write_secure_token(cfg, "empty.json", [])
            with self.assertRaisesRegex(RuntimeError, "Missing or malformed"):
                gms.verify_token_scopes(empty_tok)

    def test_validate_from_address_enforces_domain_and_send_as_and_crlf(self) -> None:
        cleaned, lower = gms.validate_from_address(
            "alchemical",
            "we@alchemical3d.net",
            verified_send_as={"orin@alchemical3d.net", "we@alchemical3d.net"},
        )
        self.assertEqual((cleaned, lower), ("we@alchemical3d.net", "we@alchemical3d.net"))

        with self.assertRaisesRegex(ValueError, "not permitted"):
            gms.validate_from_address("personal", "we@alchemical3d.net")

        with self.assertRaisesRegex(ValueError, "NOT registered as a verified Send-As"):
            gms.validate_from_address(
                "alchemical",
                "other@alchemical3d.net",
                verified_send_as={"orin@alchemical3d.net"},
            )

        with self.assertRaisesRegex(ValueError, "Header injection"):
            gms.validate_from_address("personal", "orleacock@gmail.com\r\nBcc: evil@example.com")

    def test_attachment_jail_blocks_traversal_and_bad_subdir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            jail = Path(tmp) / "attachments"
            with mock.patch.dict(os.environ, {"AGY_GMAIL_ATTACHMENT_DIR": str(jail)}):
                dest = gms.resolve_quarantined_attachment_path("../../etc/passwd")
                self.assertEqual(dest.parent, jail.resolve())
                self.assertEqual(dest.name, "passwd")

                with self.assertRaisesRegex(ValueError, "Invalid attachment subdir"):
                    gms.resolve_quarantined_attachment_path("a.txt", subdir="../escape")

                with self.assertRaisesRegex(ValueError, "Control characters"):
                    gms.resolve_quarantined_attachment_path("bad\x00name.txt")


if __name__ == "__main__":
    unittest.main()
