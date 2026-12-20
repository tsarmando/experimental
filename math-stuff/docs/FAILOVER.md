# Leader failover plan: Claude → Gemini when Claude's quota runs out

Status: **plan only. Nothing here is installed yet.** Section 9 lists what needs your approval.

## 1. Goal and model

The research loop has one **leader** (orchestrator). The leader chooses directions, starts
`run_round.py`, reviews results, updates `STATUS.md` and `PLAN.md`, and commits. Normally the leader is
Claude. If Claude can't run for a long stretch (weekly quota spent), Gemini takes over the whole loop
through `agy`. When Claude's quota resets, leadership returns to Claude, and Claude reviews everything
Gemini did.

This follows database leader election:
- a **lease** with a time-to-live (TTL);
- a **heartbeat** that renews the lease;
- a **watchdog** that notices when the lease has expired;
- a monotonically increasing **epoch** used as a fencing token;
- **one writer at a time**, with Gemini writing to its own branch.

What makes this easier than a database: everything durable is already in git as plain files (`PLAN.md`,
`STATUS.md`, `runs/*/{problem,ledger,record,standing}.md`, `notes/`). Gemini can rebuild full context
from the repo, so no conversation memory has to move.

## 2. Components

| Component | File | Role |
|---|---|---|
| Lease | `.leader/lease.json` | `{leader, epoch, renewed_at, ttl_h, reason}`. Updated only by atomic write-then-rename under `flock(.leader/lock)`. |
| Lease tool | `tools/leader/lease.py` | `status`, `renew <who>`, `acquire <who> --if-expired`, `takeover <who>` (epoch+1), `pause`, `resume`. |
| Heartbeat | Claude Code `Stop` hook | Runs `lease.py renew claude` at the end of every Claude turn in this project. No discipline needed from me. |
| Work queue | `ORCHESTRATOR_STATE.md` | Kept current by the leader: active runs, the next planned action per run, open questions, budget used. This is what tells the watchdog there is pending work. |
| Watchdog | `tools/leader/watchdog.py`, run by a systemd user timer every 30 min on this machine | Decides whether to fail over (§3). |
| Claude probe | inside the watchdog | `claude -p "reply OK" --max-turns 1` with a 60 s timeout. It costs a few tokens, and only runs once the lease has expired. |
| Gemini leader | `tools/leader/gemini_leader.py` | A deterministic driver loop (§4). Gemini makes decisions as text; our code carries them out. |
| Gemini branch | `leader/gemini-e<epoch>` | Every Gemini-led commit goes here, never to `master`. |

## 3. Failover decision (watchdog)

```
every 30 min:
  if lease.paused: exit                       # you can freeze everything
  if not lease.expired(now): exit             # Claude heartbeat is fresh (TTL 6 h)
  if no pending work in ORCHESTRATOR_STATE.md: exit
  probe = run claude -p (60 s timeout)
  if probe OK: exit                           # Claude works; it is just idle — don't fail over
  if probe = rate-limit with reset time T:
      if T - now < 6 h: exit                  # 5-hour window; wait it out
      acquire lease: leader=gemini, epoch+1, reason="claude quota until T", until=T
      start gemini_leader.py --epoch E --until T (detached, logs to .leader/gemini-e<E>.log)
  else (unknown error): log, exit             # never fail over on unclear signals
```

- **Why TTL 6 h plus a probe:** the 5-hour limit resets by itself, so failing over for it would flap.
  The probe also separates "Claude is out of quota" from "you just haven't opened a session", which a
  timer alone can't do.
- **Manual override:** `lease.py takeover gemini --until <time>` forces a handoff;
  `lease.py takeover claude` takes leadership back.

## 4. The Gemini leader loop

Gemini never runs shell commands and never writes to the repo. Our driver does both, and only within
fixed limits.

```
checkout/create branch leader/gemini-e<E>
loop until (now >= until) or budget exhausted or STOP decided:
  fence: re-read lease; if lease.epoch != E or leader != gemini: finish current step, commit, exit
  context = STATUS.md + ORCHESTRATOR_STATE.md + PLAN.md(decisions) + for each active run:
            problem.md, ledger.md, tail of record.md, latest round summary JSON, advisor.md
  decision = agy(model=gemini-4-carbon-high, prompt=ORCHESTRATOR_PROMPT + context)   # text → JSON
  validate decision against schema (below); if invalid: ask once to repair; else log + sleep 1 h
  execute:
     run_round   -> python3 -I tools/cogentic_lite/run_round.py runs/<run> <k> <directions.json>
     spot_check  -> independent agy verifier (carbon-high, fresh prompt) on each newly accepted draft/lemma
     review      -> write notes/gemini-review-<run>-r<k>.md (text from Gemini)
     state       -> rewrite ORCHESTRATOR_STATE.md / append STATUS.md section "Gemini epoch E"
     close_run   -> mark run finished in ORCHESTRATOR_STATE.md
     wait        -> sleep N h (quota pacing)
  git commit -m "<summary>\n\nLeader: gemini (epoch E)"
```

Decision schema (JSON, validated by the driver):
```json
{"action": "run_round|spot_check|review|state|close_run|wait|stop",
 "run": "conjC|torsion|detexp|factP|<existing dir>",
 "round": 2,
 "directions": [{"id": "D1", "claim": "..."}],
 "text": "review / state markdown (for review|state)",
 "wait_hours": 3,
 "rationale": "<= 80 words"}
```

Orchestrator prompt essentials (stored in `tools/leader/ORCHESTRATOR_PROMPT.md`):
- **Role:** you are the orchestrator of a Cogentic-style loop. You choose directions and decide when a
  run is finished. You do not derive mathematics yourself, and you never mark a result verified; only the
  verifier pipeline plus a spot-check can do that.
- **Directions:** each direction must be a specific claim, construction or counterexample search. Don't
  repeat anything the ledger lists as EXCLUDED.
- **Stop rules:**
  - Close a run after 3 rounds with no new accepted lemma.
  - Close a run on an accepted main result, which goes to `spot_check`.
  - Stop the whole loop when every run is closed.
- **Allowed runs:** only the existing run directories. Gemini may not open new problems without you.

## 5. Guardrails while Gemini leads

These follow the `agy` skill and the project rules:
- Every `agy` call runs from a fresh job folder under `~/claude-scratch/gemini-work/` with `--sandbox`,
  as text-only calls. Gemini output is never executed as code. It is parsed as JSON or written as
  Markdown into allow-listed paths only: `runs/*/round_*`, `runs/*/{ledger,record,standing}.md`,
  `runs/*/directions_r*.json`, `notes/gemini-*`, `ORCHESTRATOR_STATE.md`, and the STATUS.md section.
- No pushes, no installs, no new dependencies, no changes outside the repo, and no edits to `tools/`.
  The leader can't change its own code.
- **Budget:** at most N rounds per day (default 4) and M `agy` calls per day (default 150). On Gemini
  quota errors, back off 3 h. After 3 consecutive failed cycles, pause and log.
- **Labels:** everything Gemini accepts is marked `[gemini-epoch E, not Claude-reviewed]` in the ledger
  and the notes.
- **Notifications:** the driver appends one line per cycle to `.leader/events.log`. The watchdog can
  optionally send you a phone notification on failover and on handback (needs a notifier — §9).

## 6. Handback to Claude

1. When you open a Claude session (or the probe at time T succeeds and the driver's `--until` passes),
   Claude runs `lease.py takeover claude`. That makes epoch E+1, leader=claude.
2. The Gemini driver notices the epoch change at its next fence check. It finishes and commits its
   current step on its branch, then exits. Nothing it does afterwards can reach `master`.
3. Claude reviews `git log master..leader/gemini-e<E>`:
   - the decisions taken;
   - every accepted lemma and draft, with a Claude spot-check of the main ones;
   - the state changes.
4. Claude merges the branch (or cherry-picks from it), removes `not Claude-reviewed` labels only on items
   it has checked, and records the takeover in `notes/handback-e<E>.md`.

**Split-brain safety:**
- Only the lease holder may start rounds.
- The epoch fences stale leaders.
- Gemini writes only to its own branch.
- If both ever run, the worst case is duplicated rounds on a side branch, never conflicting writes to
  `master`.

## 7. Failure modes

| Failure | Handling |
|---|---|
| Watchdog fails over while you're simply away | The probe prevents this. If Claude answers, there's no failover. |
| Claude's quota resets mid-epoch | Next Claude turn → takeover → fence → handback |
| Gemini quota runs out too | Back off; after 3 failures pause, log, and (optionally) notify |
| Gemini makes bad direction choices | Bounded by stop rules and budget, isolated on its branch, reviewed at handback |
| Gemini "accepts" a wrong proof | Separate spot-check verifier; labelled not Claude-reviewed; Claude re-checks main results |
| Machine reboots | systemd timer restarts the watchdog; the driver resumes from the lease and the repo state |
| Lease file corrupted | `lease.py` treats an unreadable lease as "unknown": no failover, log, and wait for you |

## 8. Testing before relying on it

1. **Dry run:** `gemini_leader.py --dry-run`. Gemini makes decisions; the driver logs and validates them
   but executes nothing. Check the JSON quality on the current repo state.
2. **Drill:** stub the probe to return "rate limit, reset in 3 days". Force the lease to expire. Watch
   the watchdog acquire the lease and run one real round on a scratch run. Then do `takeover claude` and
   confirm the fence stops the driver and the branch contains a clean commit.
3. **Flap test:** a probe that returns "reset in 2 h" must not cause a failover.

## 9. What needs your approval to implement

1. Writing `tools/leader/{lease.py,watchdog.py,gemini_leader.py,ORCHESTRATOR_PROMPT.md}` and
   `ORCHESTRATOR_STATE.md`. These are repo files only.
2. A **Claude Code `Stop` hook** in this project's `.claude/settings.json` that runs
   `lease.py renew claude`.
3. A **systemd user timer** (`factoring-watchdog.timer`, every 30 min) on the-workstation. This is a
   persistent system change.
4. The watchdog calling the `claude` CLI headlessly for the probe (a few tokens, only after the lease
   expires).
5. Optional: a notifier for failover and handback (e.g., a phone push service you choose). Without one,
   events only go to `.leader/events.log`.
6. Budget defaults: 4 rounds per day, 150 `agy` calls per day, TTL 6 h, a 6 h reset threshold.
