#!/usr/bin/env bash
# Failover drill on a scratch lease dir. Never calls claude or gemini.
set -u; cd "$(dirname "$0")/../../.."
export LEADER_DIR=$(mktemp -d) FAILOVER_NO_START=1 FAILOVER_PROBE_OK_TTL_H=0
L="python3 -I tools/leader/lease.py"; W="python3 -I tools/leader/watchdog.py"
ok(){ echo "PASS $1"; }; bad(){ echo "FAIL $1"; FAILS=1; }; FAILS=0
leader(){ $L status | python3 -c 'import json,sys;d=json.load(sys.stdin);print(d["leader"],d["epoch"])'; }
python3 - <<'PY' && ok parse || bad parse
import sys; sys.path.insert(0,'tools/leader'); import watchdog as w
from datetime import datetime, timezone
now=datetime(2026,11,25,18,0,tzinfo=timezone.utc)   # 10:00 PT
a=w.parse_reset("You've hit your 5-hour limit · resets 12:20pm (America/Los_Angeles)",now)
b=w.parse_reset("You've hit your weekly limit · resets Dec 2, 9am (America/Los_Angeles)",now)
assert a and (a-now).total_seconds()/3600 < 3, a
assert b and (b-now).days >= 6, b
assert w.parse_reset("no time here",now) is None
PY
$L renew claude; LEASE_TTL_H=0 $L status >/dev/null
# fresh lease -> no action
$W; [ "$(leader)" = "claude 0" ] && ok fresh-lease || bad fresh-lease
# expire lease (ttl 0) for the rest
python3 - <<PY
import json,os;p=os.environ['LEADER_DIR']+'/lease.json';d=json.load(open(p));d['ttl_h']=0;json.dump(d,open(p,'w'))
PY
FAILOVER_PROBE_STUB="OK" $W; [ "$(leader)" = "claude 0" ] && ok idle-user || bad idle-user
FAILOVER_PROBE_STUB="You've hit your 5-hour limit · resets $(TZ=America/Los_Angeles date -d '+2 hours' +%-I:%M%P) (America/Los_Angeles)" $W
[ "$(leader)" = "claude 0" ] && ok flap-5h || bad flap-5h
FAILOVER_PROBE_STUB="weird error" $W; [ "$(leader)" = "claude 0" ] && ok unclear || bad unclear
FAILOVER_PROBE_STUB="You've hit your weekly limit · resets $(TZ=America/Los_Angeles date -d '+3 days' '+%b %-d, %-I%P') (America/Los_Angeles)" $W
[ "$(leader)" = "gemini 1" ] && ok failover || bad failover
# heartbeat hook takes back leadership and exits 2
LEADER_DIR=$LEADER_DIR tools/leader/claude_heartbeat.sh 2>/dev/null; rc=$?
[ $rc = 2 ] && [ "$(leader)" = "claude 2" ] && ok handback || bad "handback rc=$rc $(leader)"
# fence: gemini epoch 1 is now stale
python3 - <<'PY' && ok fence || bad fence
import sys; sys.path.insert(0,'tools/leader'); sys.path.insert(0,'tools/cogentic_lite'); import gemini_leader as g
assert g.fenced(1)
PY
$L pause; FAILOVER_PROBE_STUB="weekly limit · resets Dec 30, 9am (America/Los_Angeles)" $W
[ "$(leader)" = "claude 2" ] && ok paused || bad paused
cat $LEADER_DIR/events.log | sed 's/^/  log: /'
rm -rf "$LEADER_DIR"; exit $FAILS
