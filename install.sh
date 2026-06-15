#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────────────────────
#  agy-statusline  —  One-click installer
#  Installs statusline.py into ~/.gemini/antigravity-cli/ and patches
#  settings.json automatically.
# ─────────────────────────────────────────────────────────────────────────────
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${HOME}/.gemini/antigravity-cli"
SETTINGS_FILE="${TARGET_DIR}/settings.json"
SCRIPT_FILE="${TARGET_DIR}/statusline.py"

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
RED='\033[0;31m'
RESET='\033[0m'

info()    { echo -e "${CYAN}[info]${RESET}  $*"; }
success() { echo -e "${GREEN}[ok]${RESET}    $*"; }
warn()    { echo -e "${YELLOW}[warn]${RESET}  $*"; }
error()   { echo -e "${RED}[error]${RESET} $*" >&2; exit 1; }

# ── 1. Check dependencies ─────────────────────────────────────────────────
command -v python3 &>/dev/null || error "python3 is required but not found."

# ── 2. Ensure target directory exists ────────────────────────────────────
if [[ ! -d "${TARGET_DIR}" ]]; then
    warn "Target directory not found: ${TARGET_DIR}"
    warn "Have you installed Antigravity CLI? Creating directory anyway..."
    mkdir -p "${TARGET_DIR}"
fi

# ── 3. Copy script ────────────────────────────────────────────────────────
info "Installing statusline.py → ${SCRIPT_FILE}"
cp "${REPO_DIR}/statusline.py" "${SCRIPT_FILE}"
success "statusline.py copied."

# ── 4. Patch settings.json ───────────────────────────────────────────────
if [[ ! -f "${SETTINGS_FILE}" ]]; then
    warn "settings.json not found; creating a new one."
    cat > "${SETTINGS_FILE}" <<EOF
{
  "statusLine": {
    "type": "command",
    "command": "python3 ${SCRIPT_FILE}",
    "enabled": true
  }
}
EOF
    success "Created ${SETTINGS_FILE}"
else
    # Check if statusLine key already exists
    if python3 - "${SETTINGS_FILE}" <<'PYEOF'
import json, sys
with open(sys.argv[1]) as f:
    d = json.load(f)
sys.exit(0 if 'statusLine' in d else 1)
PYEOF
    then
        warn "statusLine already exists in settings.json — skipping patch."
        warn "To update manually, set:"
        warn "  \"statusLine\": { \"type\": \"command\", \"command\": \"python3 ${SCRIPT_FILE}\", \"enabled\": true }"
    else
        info "Patching settings.json..."
        python3 - "${SETTINGS_FILE}" "${SCRIPT_FILE}" <<'PYEOF'
import json, sys
settings_path, script_path = sys.argv[1], sys.argv[2]
with open(settings_path, 'r', encoding='utf-8') as f:
    d = json.load(f)
d['statusLine'] = {
    "type": "command",
    "command": f"python3 {script_path}",
    "enabled": True
}
with open(settings_path, 'w', encoding='utf-8') as f:
    json.dump(d, f, indent=2, ensure_ascii=False)
    f.write('\n')
PYEOF
        success "settings.json patched."
    fi
fi

# ── 5. Done ───────────────────────────────────────────────────────────────
echo ""
echo -e "${GREEN}✦ Installation complete!${RESET}"
echo -e "  Script : ${CYAN}${SCRIPT_FILE}${RESET}"
echo -e "  Config : ${CYAN}${SETTINGS_FILE}${RESET}"
echo ""
echo -e "Restart Antigravity CLI to activate the statusline."
