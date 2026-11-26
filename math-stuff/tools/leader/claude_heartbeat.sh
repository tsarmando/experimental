#!/usr/bin/env bash
# Claude Code Stop hook: renew Claude's lease; if Gemini holds it, take it back and ask Claude to review.
L="$(dirname "$0")/lease.py"
st=$(python3 -I "$L" status 2>/dev/null) || exit 0
leader=$(python3 -c 'import json,sys;print(json.loads(sys.argv[1])["leader"])' "$st" 2>/dev/null)
if [ "$leader" = "gemini" ]; then
  ep=$(python3 -I "$L" takeover claude)
  echo "Leadership returned to Claude (epoch $ep). Gemini led the previous epoch: do the handback review in docs/FAILOVER.md §6 (git log master..leader/gemini-e$((ep-1)))." >&2
  exit 2
fi
python3 -I "$L" renew claude >/dev/null 2>&1
exit 0
