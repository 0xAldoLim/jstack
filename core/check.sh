#!/usr/bin/env sh
# Runs every check for core/. The TypeScript tests need bun and node 22.18+, and are skipped without them.
set -u
cd "$(dirname -- "$0")" || exit 1
py=${PYTHON:-python3}
command -v "$py" >/dev/null 2>&1 || py=python
out=$(mktemp -d)
trap 'rm -rf "$out"' 0
run() { name=$1; shift; { "$@" > "$out/$name.log" 2>&1; echo $? > "$out/$name.code"; } & }
run skills "$py" check.py
run evals "$py" -m unittest discover -s skills/braindead/scripts/evals/tests
if command -v bun >/dev/null 2>&1; then
    run watch-pr sh -c 'cd skills/braindead/scripts && bun install --frozen-lockfile && bun test ./watch-pr'
else
    echo "skip watch-pr tests: bun is not installed"
fi
if node -e 'const [a, b] = process.versions.node.split(".").map(Number); process.exit(a > 23 || (a === 23 && b >= 6) || (a === 22 && b >= 18) ? 0 : 1)' 2>/dev/null; then
    run statechart sh -c 'cd skills/statechart/scripts && npm install --no-package-lock --no-audit --no-fund && npm test'
else
    echo "skip statechart tests: they need node 22.18 or newer"
fi
wait
bad=0
for code in "$out"/*.code; do
    name=$(basename "$code" .code)
    if [ "$(cat "$code")" = 0 ]; then echo "ok   $name  $(tail -1 "$out/$name.log" | cut -c1-90)"; else bad=1; echo "FAIL $name"; tail -25 "$out/$name.log"; fi
done
exit $bad
