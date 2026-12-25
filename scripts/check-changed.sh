#!/usr/bin/env bash
# Audit every model changed since <base> (default origin/main), without slicing. Exit 1 if one fails, 2 if <base> is
# unusable. New models, and models that have probes, must be ready (--strict); an older model that is only touched must not FAIL.
# CI (.github/workflows/test.yml) passes the pull request's base branch, and on a push to the default branch the commit it
# pointed to before (an all-zero one, as GitHub sends for a new branch, means HEAD~1). Not covered: a push to any other
# branch without a pull request, and a force push that drops the old tip (exit 2: nothing to compare with).
set -euo pipefail
cd "$(dirname "$0")/.."
base="${1:-origin/main}"
case "$base" in *[!0]*) ;; *) base="HEAD~1" ;; esac
# Outside the loop on purpose: a failing git inside `< <(...)` would read as "nothing changed".
if ! files="$(git diff --name-only --diff-filter=d "$base...HEAD" -- 'models/*/*/model.py')"; then
  echo "check-changed: cannot compare with '$base' (unknown ref or no common history)" >&2
  exit 2
fi

# Exit 0: the model declares probes, 1: it does not. Read from the syntax tree, because `probes=[` is followed by a line
# break in most models and META may also be a {...} or get its probes later (META["probes"] = ...). An empty list is none.
has_probes() {
  "${PYTHON:-python3}" - "$1" <<'PY'
import ast
import sys

try:
    tree = ast.parse(open(sys.argv[1], encoding="utf-8").read())
except SyntaxError:
    sys.exit(2)


def named(node) -> bool:
    return isinstance(node, ast.Constant) and node.value == "probes"


def filled(value) -> bool:
    empty = isinstance(value, (ast.List, ast.Tuple)) and not value.elts
    return not empty and not (isinstance(value, ast.Constant) and value.value is None)


def declares(node) -> bool:
    if isinstance(node, ast.keyword):  # dict(probes=[...])
        return node.arg == "probes" and filled(node.value)
    if isinstance(node, ast.Dict):  # {"probes": [...]}
        return any(named(key) and filled(value) for key, value in zip(node.keys, node.values))
    if isinstance(node, (ast.Assign, ast.AugAssign, ast.AnnAssign)):  # META["probes"] = [...], += [...]
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        return any(isinstance(t, ast.Subscript) and named(t.slice) for t in targets) and node.value is not None and filled(node.value)
    return False


sys.exit(0 if any(declares(node) for node in ast.walk(tree)) else 1)
PY
}

checked=0
failed=()
while IFS= read -r file; do
  [ -n "$file" ] || continue
  name="${file#models/}"
  name="${name%/model.py}"
  checked=$((checked + 1))
  probes=0
  has_probes "$file" || probes=$?  # anything but a clear "none" (no python, a file that does not parse) is checked strictly
  strict=()
  if ! git cat-file -e "$(git merge-base "$base" HEAD):$file" 2>/dev/null || [ "$probes" -ne 1 ]; then
    strict=(--strict)
  fi
  ./cad check "$name" --no-slice --no-preview ${strict[@]+"${strict[@]}"} </dev/null || failed+=("$name")
done <<<"$files"
echo "check-changed: $checked model(s) checked against $base, ${#failed[@]} not ready"
if [ "${#failed[@]}" -gt 0 ]; then
  printf '  %s\n' "${failed[@]}"
  exit 1
fi
