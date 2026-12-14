#!/usr/bin/env bash
# Run rounds one after another (Gemini quota is shared). Usage: queue.sh RUN:ROUND [RUN:ROUND ...]
cd "$(dirname "$0")/../.."
for item in "$@"; do r=${item%%:*}; k=${item##*:}
  python3 -I tools/cogentic_lite/run_round.py runs/$r $k runs/$r/directions_r$k.json --jobs 1 --stage-files > runs/$r/round$k.log 2>&1
  echo "$r r$k: $(tail -1 runs/$r/round$k.log | cut -c1-300)"
done
