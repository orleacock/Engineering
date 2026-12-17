#!/usr/bin/env bash
# Idempotent installer & checker for A1 (journal retention + SMART snapshot),
# A2 (smartd + monthly btrfs-scrub + USB RAID udev hook), and B2 (paccache.timer).
#
# Usage:
#   ./install_workstation_automation.sh --check          # Read-only audit (no sudo)
#   sudo ./install_workstation_automation.sh --apply     # Install & enable all system pieces
#   sudo ./install_workstation_automation.sh --apply --prune-pacman  # Also run paccache -rk2 now
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SYS_SRC="${SCRIPT_DIR}/systemd/system"

MODE="check"
PRUNE_PACMAN=0

for arg in "$@"; do
    case "$arg" in
        --check) MODE="check" ;;
        --apply) MODE="apply" ;;
        --prune-pacman) PRUNE_PACMAN=1 ;;
        -h|--help)
            echo "Usage: $(basename "$0") [--check | --apply [--prune-pacman]]"
            exit 0
            ;;
        *)
            echo "Unknown option: $arg" >&2
            exit 2
            ;;
    esac
done

check_file() {
    local src="$1" dst="$2"
    if [[ -f "$dst" ]] && cmp -s "$src" "$dst"; then
        echo "[OK]   $dst (in sync)"
        return 0
    elif [[ -f "$dst" ]]; then
        echo "[DIFF] $dst differs from $src"
        return 1
    else
        echo "[MISS] $dst missing"
        return 1
    fi
}

check_unit() {
    local unit="$1"
    if systemctl is-enabled "$unit" >/dev/null 2>&1 && systemctl is-active "$unit" >/dev/null 2>&1; then
        echo "[OK]   $unit (enabled & active)"
        return 0
    else
        local en act
        en="$(systemctl is-enabled "$unit" 2>/dev/null || true)"
        act="$(systemctl is-active "$unit" 2>/dev/null || true)"
        echo "[WARN] $unit (enabled=${en:-unknown}, active=${act:-unknown})"
        return 1
    fi
}

if [[ "$MODE" == "check" ]]; then
    rc=0
    check_file "${SYS_SRC}/10-orin-journal-retention.conf" "/etc/systemd/journald.conf.d/10-orin-journal-retention.conf" || rc=1
    check_file "${SYS_SRC}/orin-smart-snapshot.service" "/etc/systemd/system/orin-smart-snapshot.service" || rc=1
    check_file "${SYS_SRC}/orin-smart-snapshot.timer" "/etc/systemd/system/orin-smart-snapshot.timer" || rc=1
    check_file "${SYS_SRC}/99-orin-very-cold-smart.rules" "/etc/udev/rules.d/99-orin-very-cold-smart.rules" || rc=1
    check_file "${SYS_SRC}/smartd.conf" "/etc/smartd.conf" || rc=1
    check_file "${SYS_SRC}/pacman-contrib.conf" "/etc/conf.d/pacman-contrib" || rc=1

    check_unit "smartd.service" || rc=1
    check_unit "btrfs-scrub@-.timer" || rc=1
    check_unit "paccache.timer" || rc=1
    check_unit "orin-smart-snapshot.timer" || rc=1

    if [[ -f "/var/lib/orin-hw-health/storage_health.json" ]]; then
        echo "[OK]   /var/lib/orin-hw-health/storage_health.json present"
    else
        echo "[MISS] /var/lib/orin-hw-health/storage_health.json missing"
        rc=1
    fi
    exit "$rc"
fi

if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
    echo "[ERROR] --apply requires root privileges (run via sudo)." >&2
    exit 2
fi

echo "==> Installing A1: Journald retention & SMART snapshot timer"
install -d -m 0755 /etc/systemd/journald.conf.d /var/lib/orin-hw-health
install -m 0644 "${SYS_SRC}/10-orin-journal-retention.conf" /etc/systemd/journald.conf.d/10-orin-journal-retention.conf
install -m 0644 "${SYS_SRC}/orin-smart-snapshot.service" /etc/systemd/system/orin-smart-snapshot.service
install -m 0644 "${SYS_SRC}/orin-smart-snapshot.timer" /etc/systemd/system/orin-smart-snapshot.timer

echo "==> Installing A2: smartd.conf & Very_Cold_Storage USB udev rule"
if [[ -f /etc/smartd.conf ]] && [[ ! -f /etc/smartd.conf.pre-orin.bak ]]; then
    cp -a /etc/smartd.conf /etc/smartd.conf.pre-orin.bak
fi
install -m 0644 "${SYS_SRC}/smartd.conf" /etc/smartd.conf
install -m 0644 "${SYS_SRC}/99-orin-very-cold-smart.rules" /etc/udev/rules.d/99-orin-very-cold-smart.rules

echo "==> Installing B2: paccache (-k2) config"
install -d -m 0755 /etc/conf.d
install -m 0644 "${SYS_SRC}/pacman-contrib.conf" /etc/conf.d/pacman-contrib

echo "==> Reloading journald, udev, and systemd"
systemctl daemon-reload
systemctl restart systemd-journald.service
udevadm control --reload-rules

echo "==> Enabling & starting services/timers"
systemctl enable --now smartd.service
systemctl enable --now btrfs-scrub@-.timer
systemctl enable --now paccache.timer
systemctl enable --now orin-smart-snapshot.timer

echo "==> Running initial read-only SMART + Btrfs scrub snapshot"
systemctl start orin-smart-snapshot.service

if [[ "$PRUNE_PACMAN" -eq 1 ]]; then
    echo "==> Pruning pacman package cache (keeping 2 versions: paccache -rk2)"
    paccache -rk2
fi

echo "==> Done. Verifying state:"
systemctl is-active smartd.service btrfs-scrub@-.timer paccache.timer orin-smart-snapshot.timer
ls -la /var/lib/orin-hw-health/storage_health.json
