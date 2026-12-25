#!/usr/bin/env bash
# Audit every model changed since <base> (default origin/main), without slicing. Exit 1 if one fails.
set -euo pipefail
cd "$(dirname "$0")/.."
base="${1:-origin/main}"
failed=0
while IFS= read -r file; do
  name="$(basename "$(dirname "$file")")"
  ./cad check "$name" --no-slice --no-preview --strict </dev/null || { failed=1; echo "^^ $name: not ready to merge"; }
done < <(git diff --name-only --diff-filter=d "$base...HEAD" -- 'models/*/*/model.py')
exit "$failed"
