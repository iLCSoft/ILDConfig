#!/usr/bin/env bash
#
# Fetch all files listed in checksums.txt unless they are already present with
# correct name and checksum
set -euo pipefail

REMOTE_URL="https://key4hep.web.cern.ch/recoConfig/ILD/CPID/CPID_singleP_18bins_2026/weights"
TARGET_DIR="${1:-HighLevelReco/PIDFiles/CPID/weightfiles/CPID_singleP_18bins_2026}"

md5_ok() {
    [[ -f "$2" && "$(md5sum < "$2" | awk '{print $1}')" == "$1" ]]
}

mkdir -p ${TARGET_DIR}
curl -fsS -o "${TARGET_DIR}/checksums.txt" "${REMOTE_URL}/checksums.txt"

while read -r sum name; do
    file="${TARGET_DIR}/${name}"
    if md5_ok "$sum" "$file"; then
        echo "OK   $name"
        continue
    fi
    echo "GET  $name"
    curl -fsS -o "$file" "${REMOTE_URL}/${name// /%20}"
    md5_ok "$sum" "$file" || echo "FAIL $name (checksum mismatch)" >&2
done < "${TARGET_DIR}/checksums.txt"
