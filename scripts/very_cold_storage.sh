#!/usr/bin/env bash
# very_cold_storage.sh — Manage Option B encrypted Btrfs RAID1 archive
# Architecture:
#   GPT PARTLABEL=VERY_COLD_A -> LUKS2 (/dev/mapper/verycold_a) --+
#                                                                 +-> Btrfs RAID1 (-m raid1 -d raid1)
#   GPT PARTLABEL=VERY_COLD_B -> LUKS2 (/dev/mapper/verycold_b) --+   mounted at /run/media/orin/Very_Cold_Storage
#
# Zero vendor/enclosure lock-in. Passphrases are never logged, persisted, or passed via CLI args.

set -euo pipefail

PART_A="/dev/disk/by-partlabel/VERY_COLD_A"
PART_B="/dev/disk/by-partlabel/VERY_COLD_B"
MAP_A="verycold_a"
MAP_B="verycold_b"
DEV_A="/dev/mapper/${MAP_A}"
DEV_B="/dev/mapper/${MAP_B}"
MOUNT_POINT="/run/media/${USER}/Very_Cold_Storage"
COLD_MOD_LIB="/run/media/${USER}/Cold_Storage/mod_lib"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODEL_DB="${SCRIPT_DIR}/model_db.py"

# Pinned hardware serial paths for one-time init-setup safety (2x 4TB Seagate IronWolf)
DISK_A_ID="/dev/disk/by-id/ata-ST4000VN008-2DR166_ZDHB54YK"
DISK_B_ID="/dev/disk/by-id/ata-ST4000VN008-2DR166_ZDHB5LW0"

usage() {
    cat <<EOF
Usage: $(basename "$0") <command> [options]

Commands:
  unlock [--degraded-ro]   Unlock LUKS2 mirror(s) (1 passphrase prompt) and mount Btrfs RAID1
  lock                     Sync, unmount ${MOUNT_POINT}, and close LUKS2 mappers
  status                   Show drive presence, LUKS mappers, mount state, usage & Btrfs error counters
  scrub                    Run blocking Btrfs scrub (verify & self-heal bit-rot across both mirrors)
  backup-headers <dir>     Save LUKS2 headers for both drives into <dir> (chmod 600)
  sync-from-cold           Additive rsync from Cold_Storage/mod_lib -> Very_Cold_Storage/mod_lib + rebuild-index
  gui-unlock               1-click KDE GUI unlock (kdialog passphrase + pkexec) and open in Dolphin
  gui-lock                 1-click KDE GUI unmount + close both LUKS2 containers (pkexec)
  smart                    Check SMART health & critical sector attributes on both IronWolf drives
  init-setup               One-time destructive setup: SMART check, stop md127, LUKS2x2 + Btrfs RAID1
  finish-setup             Resume setup from step [5/7] after LUKS2 format (backup headers, mkfs.btrfs RAID1, mount)
EOF
}

require_cmd() {
    for c in "$@"; do
        command -v "$c" >/dev/null 2>&1 || { echo "[ERROR] Missing required command: $c" >&2; exit 1; }
    done
}

cmd_smart() {
    require_cmd smartctl
    for id in "$DISK_A_ID" "$DISK_B_ID"; do
        if [[ ! -e "$id" ]]; then
            echo "[MISSING] $id not connected"
            continue
        fi
        local real
        real="$(readlink -f "$id")"
        echo "=== SMART: $(basename "$id") (${real}) ==="
        sudo smartctl -H -A "$real" | grep -E "SMART overall-health|Reallocated_Sector|Current_Pending|Offline_Uncorrectable|Power_On_Hours|Temperature_Celsius|UDMA_CRC_Error" || true
    done
}

unlock_pair() {
    local has_a="$1"
    local has_b="$2"
    local pass=""
    trap 'pass=""; unset pass' RETURN
    if [[ ($has_a -eq 1 && ! -b "$DEV_A") || ($has_b -eq 1 && ! -b "$DEV_B") ]]; then
        read -r -s -p "LUKS2 passphrase for Very_Cold_Storage: " pass
        echo ""
    fi

    if [[ $has_a -eq 1 && ! -b "$DEV_A" ]]; then
        if ! printf '%s' "$pass" | sudo cryptsetup open --key-file=- "$PART_A" "$MAP_A" 2>/dev/null; then
            echo "[RETRY] Passphrase did not unlock Drive A (${PART_A}); prompting interactively..."
            sudo cryptsetup open "$PART_A" "$MAP_A"
        fi
        echo "[OK] Unlocked ${DEV_A}"
    fi
    if [[ $has_b -eq 1 && ! -b "$DEV_B" ]]; then
        if ! printf '%s' "$pass" | sudo cryptsetup open --key-file=- "$PART_B" "$MAP_B" 2>/dev/null; then
            echo "[RETRY] Passphrase did not unlock Drive B (${PART_B}); prompting interactively..."
            sudo cryptsetup open "$PART_B" "$MAP_B"
        fi
        echo "[OK] Unlocked ${DEV_B}"
    fi
    pass=""
    unset pass
}

cmd_unlock() {
    require_cmd cryptsetup mount btrfs
    local degraded_ro=0
    if [[ "${1:-}" == "--degraded-ro" ]]; then
        degraded_ro=1
    fi

    local has_a=0 has_b=0
    [[ -b "$PART_A" ]] && has_a=1
    [[ -b "$PART_B" ]] && has_b=1

    if [[ $has_a -eq 0 && $has_b -eq 0 ]]; then
        echo "[ERROR] Neither VERY_COLD_A nor VERY_COLD_B partition found. Is the enclosure powered on?" >&2
        exit 1
    fi

    if [[ ($has_a -eq 0 || $has_b -eq 0) && $degraded_ro -eq 0 ]]; then
        echo "[WARN] Only ONE mirror drive detected (A=${has_a}, B=${has_b})!" >&2
        echo "       To inspect/rescue data safely from the surviving mirror, run:" >&2
        echo "         $(basename "$0") unlock --degraded-ro" >&2
        exit 2
    fi

    # Refresh sudo timestamp before silent passphrase prompt
    sudo -v

    unlock_pair "$has_a" "$has_b"

    # Notify kernel Btrfs device scanner of both unlocked mappers
    sudo btrfs device scan >/dev/null

    sudo mkdir -p "$MOUNT_POINT"
    if mountpoint -q "$MOUNT_POINT"; then
        echo "[INFO] Already mounted at ${MOUNT_POINT}"
        return 0
    fi

    local target_dev=""
    [[ -b "$DEV_A" ]] && target_dev="$DEV_A" || target_dev="$DEV_B"

    if [[ $degraded_ro -eq 1 ]]; then
        echo "[WARN] Mounting DEGRADED READ-ONLY at ${MOUNT_POINT}"
        sudo mount -t btrfs -o degraded,ro,noatime "$target_dev" "$MOUNT_POINT"
    else
        sudo mount -t btrfs -o noatime,space_cache=v2 "$target_dev" "$MOUNT_POINT"
    fi
    echo "[MOUNTED] ${MOUNT_POINT}"
    sudo btrfs device stats "$MOUNT_POINT"
}

unmount_all_targets() {
    local target_user="$1"
    local use_sudo="${2:-0}"
    local -a targets=()
    local -a devs=()
    local d real t

    for d in "$DEV_A" "$DEV_B"; do
        if [[ -b "$d" ]]; then
            devs+=("$d")
            real="$(readlink -f "$d" 2>/dev/null || true)"
            [[ -n "$real" ]] && devs+=("$real")
        fi
    done

    for d in "${devs[@]}"; do
        while IFS= read -r t; do
            [[ -n "$t" ]] && targets+=("$t")
        done < <(findmnt -rn -o TARGET --source "$d" 2>/dev/null || true)
    done

    # Also catch any /run/media/<user>/Very_Cold_Storage* mountpoint
    while IFS= read -r t; do
        [[ -n "$t" ]] && targets+=("$t")
    done < <(findmnt -rn -o TARGET 2>/dev/null | grep -E "^/run/media/${target_user}/Very_Cold_Storage[0-9]*$" || true)

    if [[ ${#targets[@]} -gt 0 ]]; then
        sync
        # Deduplicate targets
        local -A seen=()
        for t in "${targets[@]}"; do
            [[ -n "${seen[$t]:-}" ]] && continue
            seen[$t]=1
            if [[ "$use_sudo" == "1" ]]; then
                sudo umount "$t"
            else
                umount "$t"
            fi
            echo "[OK] Unmounted ${t}"
        done
    fi

    # Clean up empty leftover mount dirs (e.g. Very_Cold_Storage1..3)
    local dir
    for dir in /run/media/"${target_user}"/Very_Cold_Storage*; do
        [[ -d "$dir" ]] || continue
        if ! mountpoint -q "$dir" && [[ -z "$(ls -A "$dir" 2>/dev/null)" ]]; then
            if [[ "$use_sudo" == "1" ]]; then
                sudo rmdir "$dir" 2>/dev/null || true
            else
                rmdir "$dir" 2>/dev/null || true
            fi
        fi
    done
}

find_existing_mount() {
    local target_user="$1"
    local d real t
    for d in "$DEV_A" "$DEV_B"; do
        if [[ -b "$d" ]]; then
            for real in "$d" "$(readlink -f "$d" 2>/dev/null || true)"; do
                [[ -z "$real" ]] && continue
                t="$(findmnt -rn -o TARGET --source "$real" 2>/dev/null | head -n 1 || true)"
                if [[ -n "$t" ]]; then
                    printf '%s\n' "$t"
                    return 0
                fi
            done
        fi
    done
    t="$(findmnt -rn -o TARGET 2>/dev/null | grep -E "^/run/media/${target_user}/Very_Cold_Storage[0-9]*$" | head -n 1 || true)"
    if [[ -n "$t" ]]; then
        printf '%s\n' "$t"
        return 0
    fi
    return 1
}

cmd_lock() {
    require_cmd cryptsetup umount findmnt
    sudo -v
    echo "[SYNC] Flushing buffers & unmounting all Very_Cold_Storage mountpoints..."
    unmount_all_targets "$USER" 1
    for m in "$MAP_A" "$MAP_B"; do
        if [[ -b "/dev/mapper/${m}" ]]; then
            sudo cryptsetup close "$m"
            echo "[OK] Closed /dev/mapper/${m}"
        fi
    done
    echo "[LOCKED] Safe to power down or disconnect enclosure."
}

cmd_status() {
    echo "=== Partitions ==="
    for p in "$PART_A" "$PART_B"; do
        if [[ -b "$p" ]]; then
            echo "  [PRESENT] $(basename "$p") -> $(readlink -f "$p")"
        else
            echo "  [ABSENT]  $(basename "$p")"
        fi
    done
    echo "=== LUKS2 Mappers ==="
    for m in "$MAP_A" "$MAP_B"; do
        if [[ -b "/dev/mapper/${m}" ]]; then
            echo "  [OPEN]    /dev/mapper/${m}"
        else
            echo "  [CLOSED]  /dev/mapper/${m}"
        fi
    done
    echo "=== Mount & Btrfs Health ==="
    if mountpoint -q "$MOUNT_POINT"; then
        findmnt "$MOUNT_POINT"
        sudo btrfs filesystem usage -T "$MOUNT_POINT"
        sudo btrfs device stats "$MOUNT_POINT"
    else
        echo "  Not mounted (${MOUNT_POINT})"
    fi
}

cmd_scrub() {
    require_cmd btrfs
    if ! mountpoint -q "$MOUNT_POINT"; then
        echo "[ERROR] ${MOUNT_POINT} is not mounted. Run '$(basename "$0") unlock' first." >&2
        exit 1
    fi
    echo "[SCRUB] Starting full Btrfs RAID1 scrub (verifies checksums & self-heals from mirror)..."
    sudo btrfs scrub start -Bd "$MOUNT_POINT"
    sudo btrfs device stats "$MOUNT_POINT"
}

cmd_backup_headers() {
    require_cmd cryptsetup
    local dest="${1:-}"
    if [[ -z "$dest" ]]; then
        echo "Usage: $(basename "$0") backup-headers <dest_dir>" >&2
        exit 1
    fi
    mkdir -p "$dest"
    local ts
    ts="$(date +%Y%m%d_%H%M%S)"
    for pair in "${PART_A}:verycold_a" "${PART_B}:verycold_b"; do
        local part="${pair%%:*}"
        local name="${pair##*:}"
        if [[ ! -b "$part" ]]; then
            echo "[ERROR] Missing partition $part" >&2
            exit 1
        fi
        local out="${dest}/${name}_${ts}.luks2.hdr"
        sudo cryptsetup luksHeaderBackup "$part" --header-backup-file "$out"
        sudo chown "${USER}:${USER}" "$out"
        chmod 600 "$out"
        echo "[OK] Saved header backup: ${out}"
    done
}

cmd_sync_from_cold() {
    require_cmd rsync python3
    if ! mountpoint -q "${COLD_MOD_LIB%/mod_lib}"; then
        echo "[ERROR] Cold_Storage is not mounted at ${COLD_MOD_LIB%/mod_lib}" >&2
        exit 1
    fi
    if ! mountpoint -q "$MOUNT_POINT"; then
        echo "[ERROR] Very_Cold_Storage is not mounted at ${MOUNT_POINT}" >&2
        exit 1
    fi
    local dst="${MOUNT_POINT}/mod_lib"
    mkdir -p "$dst"
    echo "[SYNC] Additive mirror: ${COLD_MOD_LIB}/ -> ${dst}/"
    rsync -aH --info=progress2 "${COLD_MOD_LIB}/" "${dst}/"
    echo "[INDEX] Rebuilding index on Very_Cold_Storage..."
    python3 "$MODEL_DB" --root "$dst" rebuild-index
    echo "[DONE] Run 'python3 ${MODEL_DB} --root ${dst} verify' to verify all SHA256SUMS."
}

cmd_init_setup() {
    require_cmd smartctl mdadm wipefs parted cryptsetup mkfs.btrfs btrfs
    if [[ ! -b "$DISK_A_ID" || ! -b "$DISK_B_ID" ]]; then
        echo "[ERROR] Expected pinned IronWolf disks not found:" >&2
        echo "  A: ${DISK_A_ID}" >&2
        echo "  B: ${DISK_B_ID}" >&2
        exit 1
    fi

    local dev_a dev_b
    dev_a="$(readlink -f "$DISK_A_ID")"
    dev_b="$(readlink -f "$DISK_B_ID")"

    echo "=================================================================="
    echo "  ONE-TIME ENCRYPTED BTRFS RAID1 SETUP (Option B)"
    echo "=================================================================="
    echo "  Drive A: ${dev_a} (${DISK_A_ID})"
    echo "  Drive B: ${dev_b} (${DISK_B_ID})"
    echo "  Layout:  GPT (VERY_COLD_A/B) -> LUKS2x2 -> Btrfs RAID1 (3.6 TiB)"
    echo "=================================================================="
    echo ""
    echo "[1/7] Running SMART health pre-check on both drives..."
    sudo -v
    for d in "$dev_a" "$dev_b"; do
        echo "--- $d ---"
        if ! sudo smartctl -H "$d"; then
            echo "[ABORT] SMART health check failed on $d! Do not build archive on a failing drive." >&2
            exit 1
        fi
        sudo smartctl -A "$d" | grep -E "Reallocated_Sector|Current_Pending|Offline_Uncorrectable|Power_On_Hours|Temperature_Celsius" || true
    done

    echo ""
    echo "WARNING: This will PERMANENTLY DESTROY all data currently on:"
    echo "  - ${dev_a} ($(basename "$DISK_A_ID"))"
    echo "  - ${dev_b} ($(basename "$DISK_B_ID"))"
    echo "  - Legacy RAID 0 array /dev/md127 (/run/media/${USER}/Raid)"
    echo ""
    read -r -p "Type exactly 'YES-WIPE-BOTH-4TB-DRIVES' to proceed: " confirm
    if [[ "$confirm" != "YES-WIPE-BOTH-4TB-DRIVES" ]]; then
        echo "[ABORTED] Confirmation did not match."
        exit 1
    fi

    echo "[2/7] Unmounting legacy /run/media/${USER}/Raid and stopping md127..."
    if mountpoint -q "/run/media/${USER}/Raid"; then
        sudo umount "/run/media/${USER}/Raid"
    fi
    if [[ -e /dev/md127 ]]; then
        sudo mdadm --stop /dev/md127
    fi

    echo "[3/7] Wiping old RAID0 / filesystem signatures and creating GPT partitions..."
    for pair in "${dev_a}:VERY_COLD_A" "${dev_b}:VERY_COLD_B"; do
        local d="${pair%%:*}"
        local lbl="${pair##*:}"
        sudo mdadm --zero-superblock "$d" 2>/dev/null || true
        sudo wipefs -a "$d"
        sudo parted -s "$d" mklabel gpt
        sudo parted -s -a optimal "$d" mkpart "$lbl" 1MiB 100%
    done
    sudo partprobe "$dev_a" "$dev_b"
    sudo udevadm settle --timeout=10

    if [[ ! -b "$PART_A" || ! -b "$PART_B" ]]; then
        echo "[ERROR] Partition labels VERY_COLD_A / VERY_COLD_B did not appear under /dev/disk/by-partlabel/" >&2
        exit 1
    fi

    echo "[4/7] Formatting LUKS2 on Drive A (${PART_A}) and Drive B (${PART_B})..."
    echo "      Recommendation: use the SAME strong passphrase on both drives so 'unlock' needs only 1 prompt."
    echo ""
    echo "--- Drive A (${PART_A}) ---"
    sudo cryptsetup luksFormat --type luks2 --cipher aes-xts-plain64 --key-size 512 --hash sha256 --pbkdf argon2id --label VERY_COLD_A_LUKS "$PART_A"
    echo ""
    echo "--- Drive B (${PART_B}) ---"
    sudo cryptsetup luksFormat --type luks2 --cipher aes-xts-plain64 --key-size 512 --hash sha256 --pbkdf argon2id --label VERY_COLD_B_LUKS "$PART_B"

    echo "[5/7] Backing up LUKS2 headers..."
    cmd_backup_headers "${HOME}/Documents/Recovery/luks_headers"
    if mountpoint -q "/run/media/${USER}/Cold_Storage"; then
        cmd_backup_headers "/run/media/${USER}/Cold_Storage/luks_headers"
    fi

    echo "[6/7] Re-entering your LUKS2 passphrase from step [4/7] to unlock both drives and create Btrfs RAID1..."
    unlock_pair 1 1

    sudo mkfs.btrfs -f -L Very_Cold_Storage -m raid1 -d raid1 "$DEV_A" "$DEV_B"

    echo "[7/7] Mounting ${MOUNT_POINT} and setting ownership to ${USER}:${USER}..."
    sudo mkdir -p "$MOUNT_POINT"
    sudo mount -t btrfs -o noatime,space_cache=v2 "$DEV_A" "$MOUNT_POINT"
    sudo chown "${USER}:${USER}" "$MOUNT_POINT"

    echo ""
    echo "=================================================================="
    echo "  SUCCESS! Encrypted Btrfs RAID1 mounted at ${MOUNT_POINT}"
    echo "=================================================================="
    sudo btrfs filesystem usage -T "$MOUNT_POINT"
}

cmd_finish_setup() {
    require_cmd cryptsetup mkfs.btrfs btrfs mount
    if [[ ! -b "$PART_A" || ! -b "$PART_B" ]]; then
        echo "[ERROR] Expected partitions VERY_COLD_A / VERY_COLD_B not found." >&2
        exit 1
    fi
    sudo -v

    echo "[5/7] Backing up live LUKS2 headers..."
    cmd_backup_headers "${HOME}/Documents/Recovery/luks_headers"
    if mountpoint -q "/run/media/${USER}/Cold_Storage"; then
        cmd_backup_headers "/run/media/${USER}/Cold_Storage/luks_headers"
    fi

    echo "[6/7] Re-entering your LUKS2 passphrase from step [4/7] to unlock both drives and create Btrfs RAID1..."
    unlock_pair 1 1

    sudo mkfs.btrfs -f -L Very_Cold_Storage -m raid1 -d raid1 "$DEV_A" "$DEV_B"

    echo "[7/7] Mounting ${MOUNT_POINT} and setting ownership to ${USER}:${USER}..."
    sudo mkdir -p "$MOUNT_POINT"
    sudo mount -t btrfs -o noatime,space_cache=v2 "$DEV_A" "$MOUNT_POINT"
    sudo chown "${USER}:${USER}" "$MOUNT_POINT"

    echo ""
    echo "=================================================================="
    echo "  SUCCESS! Encrypted Btrfs RAID1 mounted at ${MOUNT_POINT}"
    echo "=================================================================="
    sudo btrfs filesystem usage -T "$MOUNT_POINT"
}

cmd_priv_unlock() {
    # Internal root helper invoked via pkexec from gui-unlock.
    # Reads raw passphrase bytes from stdin (never CLI args or temp files).
    local target_user="${1:-}"
    local degraded_ro="${2:-0}"
    if [[ ! "$target_user" =~ ^[a-z_][a-z0-9_-]*$ ]]; then
        echo "[ERROR] Invalid username." >&2
        exit 1
    fi
    local mp="/run/media/${target_user}/Very_Cold_Storage"
    local has_a=0 has_b=0
    [[ -b "$PART_A" ]] && has_a=1
    [[ -b "$PART_B" ]] && has_b=1

    local pass=""
    trap 'pass=""; unset pass' EXIT INT TERM
    IFS= read -r -d '' pass || true

    if [[ $has_a -eq 1 && ! -b "$DEV_A" ]]; then
        if ! printf '%s' "$pass" | cryptsetup open --key-file=- "$PART_A" "$MAP_A"; then
            echo "Passphrase rejected for Drive A (VERY_COLD_A)." >&2
            exit 3
        fi
    fi
    if [[ $has_b -eq 1 && ! -b "$DEV_B" ]]; then
        if ! printf '%s' "$pass" | cryptsetup open --key-file=- "$PART_B" "$MAP_B"; then
            echo "Passphrase rejected for Drive B (VERY_COLD_B)." >&2
            exit 3
        fi
    fi
    pass=""
    unset pass

    btrfs device scan >/dev/null
    mkdir -p "$mp"
    if ! mountpoint -q "$mp"; then
        local target_dev=""
        [[ -b "$DEV_A" ]] && target_dev="$DEV_A" || target_dev="$DEV_B"
        if [[ "$degraded_ro" == "1" ]]; then
            mount -t btrfs -o degraded,ro,noatime "$target_dev" "$mp"
        else
            mount -t btrfs -o noatime,space_cache=v2 "$target_dev" "$mp"
        fi
    fi
}

cmd_priv_lock() {
    # Internal root helper invoked via pkexec from gui-lock.
    local target_user="${1:-}"
    if [[ ! "$target_user" =~ ^[a-z_][a-z0-9_-]*$ ]]; then
        echo "[ERROR] Invalid username." >&2
        exit 1
    fi
    unmount_all_targets "$target_user" 0
    for m in "$MAP_A" "$MAP_B"; do
        if [[ -b "/dev/mapper/${m}" ]]; then
            cryptsetup close "$m"
        fi
    done
}

cmd_gui_unlock() {
    require_cmd kdialog pkexec findmnt
    local title="Very Cold Storage"

    local existing_mp=""
    if existing_mp="$(find_existing_mount "$USER")"; then
        dolphin "$existing_mp" >/dev/null 2>&1 &
        exit 0
    fi

    local has_a=0 has_b=0 degraded_ro=0
    [[ -b "$PART_A" ]] && has_a=1
    [[ -b "$PART_B" ]] && has_b=1

    if [[ $has_a -eq 0 && $has_b -eq 0 ]]; then
        kdialog --title "$title" --error "Enclosure not detected (neither VERY_COLD_A nor VERY_COLD_B found).\n\nPower on or plug in the drive bay and try again."
        exit 1
    fi

    if [[ $has_a -eq 0 || $has_b -eq 0 ]]; then
        if kdialog --title "$title" --warningyesno "WARNING: Only ONE RAID1 mirror drive was detected (Drive A=${has_a}, Drive B=${has_b}).\n\nMount the surviving drive DEGRADED READ-ONLY to inspect/rescue files?"; then
            degraded_ro=1
        else
            exit 0
        fi
    fi

    local need_pass=0
    if [[ ($has_a -eq 1 && ! -b "$DEV_A") || ($has_b -eq 1 && ! -b "$DEV_B") ]]; then
        need_pass=1
    fi

    local pass=""
    trap 'pass=""; unset pass' EXIT INT TERM
    if [[ $need_pass -eq 1 ]]; then
        if ! pass="$(kdialog --title "$title" --password "Enter the Very_Cold_Storage ENCRYPTION passphrase\n(unlocks both RAID1 drives — NOT your Linux login password):")"; then
            exit 0
        fi
    fi

    local err_msg=""
    if ! err_msg="$(printf '%s' "$pass" | pkexec "${SCRIPT_DIR}/very_cold_storage.sh" _priv-unlock "$USER" "$degraded_ro" 2>&1)"; then
        pass=""
        unset pass
        kdialog --title "$title" --error "Failed to unlock/mount Very Cold Storage:\n\n${err_msg}"
        exit 1
    fi
    pass=""
    unset pass

    if command -v notify-send >/dev/null 2>&1; then
        if [[ $degraded_ro -eq 1 ]]; then
            notify-send -i drive-harddisk "Very Cold Storage (DEGRADED RO)" "Mounted single surviving mirror read-only at ${MOUNT_POINT}."
        else
            notify-send -i drive-harddisk "Very Cold Storage Unlocked" "Encrypted Btrfs RAID1 mounted at ${MOUNT_POINT}."
        fi
    fi
    dolphin "$MOUNT_POINT" >/dev/null 2>&1 &
}

cmd_gui_lock() {
    require_cmd kdialog pkexec findmnt
    local title="Very Cold Storage"

    if ! find_existing_mount "$USER" >/dev/null 2>&1 && [[ ! -b "$DEV_A" ]] && [[ ! -b "$DEV_B" ]]; then
        if command -v notify-send >/dev/null 2>&1; then
            notify-send -i object-locked "Very Cold Storage" "Already locked and unmounted — safe to unplug."
        fi
        exit 0
    fi

    local err_msg=""
    if ! err_msg="$(pkexec "${SCRIPT_DIR}/very_cold_storage.sh" _priv-lock "$USER" 2>&1)"; then
        kdialog --title "$title" --error "Could not lock Very Cold Storage (close any open files or Dolphin tabs using the drive first):\n\n${err_msg}"
        exit 1
    fi

    if command -v notify-send >/dev/null 2>&1; then
        notify-send -i object-locked "Very Cold Storage Locked" "Synced, unmounted, and both LUKS2 mirrors closed — safe to unplug."
    fi
}

case "${1:-}" in
    unlock|mount)   shift; cmd_unlock "$@" ;;
    lock|unmount)   shift; cmd_lock "$@" ;;
    status)         shift; cmd_status "$@" ;;
    scrub)          shift; cmd_scrub "$@" ;;
    backup-headers) shift; cmd_backup_headers "$@" ;;
    sync-from-cold) shift; cmd_sync_from_cold "$@" ;;
    gui-unlock)     shift; cmd_gui_unlock "$@" ;;
    gui-lock)       shift; cmd_gui_lock "$@" ;;
    _priv-unlock)   shift; cmd_priv_unlock "$@" ;;
    _priv-lock)     shift; cmd_priv_lock "$@" ;;
    smart)          shift; cmd_smart "$@" ;;
    init-setup)     shift; cmd_init_setup "$@" ;;
    finish-setup)   shift; cmd_finish_setup "$@" ;;
    -h|--help|"")   usage ;;
    *)              echo "[ERROR] Unknown command: $1" >&2; usage; exit 1 ;;
esac
