#!/usr/bin/env sh
# Runs every ctf check. The test files don't depend on each other, so they run in parallel.
set -u
cd "$(dirname -- "$0")" || exit 1
py=${PYTHON:-python3}
s=skills/common/scripts
out=$(mktemp -d)
trap 'rm -rf "$out"' 0
run() { name=$1; shift; { "$@" > "$out/$name.log" 2>&1; echo $? > "$out/$name.code"; } & }
run tests-installer "$py" -m pytest -q -p no:cacheprovider tests/test_installer.py
run tests-integrity "$py" -m pytest -q -p no:cacheprovider tests/test_integrity.py
run tests-rest "$py" -m pytest -q -p no:cacheprovider tests --ignore=tests/test_installer.py --ignore=tests/test_integrity.py
run preservation "$py" $s/verify_append_only.py
run skills "$py" $s/validate_skills.py
run indexes "$py" $s/rebuild_indexes.py --check
run tokens "$py" $s/token_audit.py --check
run safety "$py" $s/check_repository_safety.py --root ..
run snippets "$py" $s/audit_snippets.py
run tool-plan "$py" $s/install_tools.py all --dry-run
run lint "$py" -m ruff check $s tests --select F
wait
bad=0
for code in "$out"/*.code; do
    name=$(basename "$code" .code)
    if [ "$(cat "$code")" = 0 ]; then echo "ok   $name  $(tail -1 "$out/$name.log" | cut -c1-90)"; else bad=1; echo "FAIL $name"; tail -25 "$out/$name.log"; fi
done
exit $bad
