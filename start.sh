#!/usr/bin/env bash
# Easy mode for non-tech users — no Cursor needed.
# Usage:  ./start.sh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"

bold() { printf '\033[1m%s\033[0m\n' "$*"; }
ok()   { printf '\033[32m✓\033[0m %s\n' "$*"; }
err()  { printf '\033[31m✗\033[0m %s\n' "$*" >&2; }

bold "LinkedIn Apply — setup"
echo ""

# Python
if ! command -v python3 >/dev/null 2>&1; then
  err "Python 3 is required. Install it from https://www.python.org/downloads/"
  exit 1
fi

# Virtual env + Playwright (first run only)
if [[ ! -x "$ROOT/.venv/bin/python" ]]; then
  echo "First time setup (2–5 minutes, one time only)..."
  python3 -m venv "$ROOT/.venv"
  "$ROOT/.venv/bin/pip" install -q --upgrade pip
  "$ROOT/.venv/bin/pip" install -q -r "$ROOT/requirements.txt"
  "$ROOT/.venv/bin/playwright" install chromium
  ok "Setup done"
  echo ""
fi

# APPLY-DATA
if [[ ! -f "$ROOT/APPLY-DATA.md" ]]; then
  if [[ -f "$ROOT/APPLY-DATA.example.md" ]]; then
    cp "$ROOT/APPLY-DATA.example.md" "$ROOT/APPLY-DATA.md"
    warn_msg="Created APPLY-DATA.md from example — edit it with your phone / years BEFORE applying."
    printf '\033[33m!\033[0m %s\n' "$warn_msg"
    echo "  Open APPLY-DATA.md, fill your info, save, then run ./start.sh again."
    exit 1
  fi
  err "Missing APPLY-DATA.md"
  exit 1
fi

# CV folder
mkdir -p "$ROOT/cv"
PDF_COUNT=$(find "$ROOT/cv" -maxdepth 1 -type f -name '*.pdf' 2>/dev/null | wc -l | tr -d ' ')
if [[ "$PDF_COUNT" -eq 0 ]]; then
  err "No CV PDF in the cv/ folder."
  echo "  1. Copy your resume PDF into: $ROOT/cv/"
  echo "  2. Run ./start.sh again"
  exit 1
fi

exec "$ROOT/.venv/bin/python" "$ROOT/offline_apply.py"
