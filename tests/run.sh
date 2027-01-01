#!/bin/bash
# Runs the browser test suites against a local static server.  Usage: tests/run.sh   (from anywhere)
# One-time setup:  python3 -m venv .venv && .venv/bin/pip install playwright && .venv/bin/playwright install chromium
cd "$(dirname "$0")/.." || exit 1
PY=${PY:-.venv/bin/python}
if ! curl -s -o /dev/null http://127.0.0.1:8765/; then
  python3 -m http.server 8765 --bind 127.0.0.1 >/dev/null 2>&1 & SRV=$!
  trap 'kill $SRV 2>/dev/null' EXIT; sleep 1
fi
rc=0
for t in links freelance smoke tooltest dash inline rebuilt mon a11y resume calc reportcard idcard games teacher gaming minigames minigames2 minigames3 hubs1 hubs2 hubs3 hubs4 hubs5 hubs_all apps chess chess_online; do
  echo "== $t"; out=$($PY tests/$t.py 2>&1); echo "$out" | grep -E "FAIL|findings|done|Error" | head -15
  echo "$out" | grep -qE "^FAIL |FAILS:? \[.+\]" && rc=1
done
exit $rc
