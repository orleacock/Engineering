"""Wait for loopback llama-server /health HTTP 200 before systemd marks service active."""
import sys, time, urllib.error, urllib.request

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
timeout_s = float(sys.argv[2]) if len(sys.argv) > 2 else 45.0
deadline = time.monotonic() + timeout_s
url = f"http://127.0.0.1:{port}/health"

while time.monotonic() < deadline:
    try:
        with urllib.request.urlopen(url, timeout=1.5) as resp:
            if resp.status == 200:
                raise SystemExit(0)
    except (urllib.error.URLError, TimeoutError, OSError):
        pass
    time.sleep(0.25)

sys.stderr.write(f"[wait_ready] Timed out after {timeout_s:.0f}s waiting for {url}\n")
raise SystemExit(1)
