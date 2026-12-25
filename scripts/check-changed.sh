#!/usr/bin/env bash
# Audit every model changed since <base> (default origin/main), without slicing. Exit 1 if one fails, 2 if <base> is
# unusable. New models, and models that have probes, must be ready (--strict); an older model that is only touched must not FAIL.
set -euo pipefail
cd "$(dirname "$0")/.."
base="${1:-origin/main}"
# Outside the loop on purpose: a failing git inside `< <(...)` would read as "nothing changed".
if ! files="$(git diff --name-only --diff-filter=d "$base...HEAD" -- 'models/*/*/model.py')"; then
  echo "check-changed: cannot compare with '$base' (unknown ref or no common history)" >&2
  exit 2
fi
checked=0
failed=()
while IFS= read -r file; do
  [ -n "$file" ] || continue
  name="${file#models/}"
  name="${name%/model.py}"
  checked=$((checked + 1))
  strict=()
  if ! git cat-file -e "$(git merge-base "$base" HEAD):$file" 2>/dev/null || grep -q 'probes=\[[^]]' "$file"; then
    strict=(--strict)
  fi
  ./cad check "$name" --no-slice --no-preview ${strict[@]+"${strict[@]}"} </dev/null || failed+=("$name")
done <<<"$files"
echo "check-changed: $checked model(s) checked against $base, ${#failed[@]} not ready"
if [ "${#failed[@]}" -gt 0 ]; then
  printf '  %s\n' "${failed[@]}"
  exit 1
fi
