#!/usr/bin/env bash
# SessionStart hook (and manual setup). Its stdout lands in Claude's context, so it prints one line.
set -euo pipefail
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH"

if ! command -v uv >/dev/null; then
  { python3 -m pip install -q --user uv 2>/dev/null || python3 -m pip install -q --break-system-packages uv; } >/dev/null 2>&1 \
    || curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null 2>&1
fi
uv sync --frozen -q >/dev/null 2>&1 || uv sync --frozen

slicer="ready"
if [[ "$(uname -s)" == "Linux" && ! -x "${CAD_CACHE_DIR:-$HOME/.cache/cad-studio}/bambu-studio/squashfs-root/AppRun" ]]; then
  # ~250 MB download: start it now so it is done by the time the first model is ready to slice.
  nohup bash scripts/install-slicer.sh >/tmp/cad-install-slicer.log 2>&1 &
  slicer="installing in background"
fi

# A stale branch redesigns parts that already exist. At most 3 s for a quiet fetch; offline, the last fetch counts.
behind=""
if upstream="$(git rev-parse --abbrev-ref '@{upstream}' 2>/dev/null)"; then
  if command -v timeout >/dev/null; then
    GIT_TERMINAL_PROMPT=0 GIT_SSH_COMMAND="ssh -oBatchMode=yes" timeout -k 1 3 git fetch -q </dev/null >/dev/null 2>&1 || true
  fi
  count="$(git rev-list --count 'HEAD..@{upstream}' 2>/dev/null || echo 0)"
  if [[ "$count" -gt 0 ]]; then behind=" WARNING: $count commit(s) behind $upstream, run git pull --ff-only first."; fi
fi
echo "cad-studio ready: use ./cad (slicer $slicer). Follow CLAUDE.md.$behind"
