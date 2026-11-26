#!/usr/bin/env python3
"""Leader lease for the research loop (see docs/FAILOVER.md).

lease.py status | renew <who> | acquire <who> [--until ISO] [--reason R] | takeover <who> [--until ISO]
         | release | pause | resume
Exit codes: 0 ok, 1 refused (lease held by another / paused), 3 lease unreadable.
"""
import fcntl, json, os, sys, time
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = Path(os.environ.get("LEADER_DIR", ROOT / ".leader"))
LEASE, LOCK, EVENTS = D / "lease.json", D / "lock", D / "events.log"
TTL_H = float(os.environ.get("LEASE_TTL_H", "6"))


def now():
    return datetime.now(timezone.utc)


def event(msg):
    D.mkdir(exist_ok=True)
    with open(EVENTS, "a") as f:
        f.write(f"{now().isoformat(timespec='seconds')} {msg}\n")


class Locked:
    def __enter__(self):
        D.mkdir(exist_ok=True)
        self.f = open(LOCK, "w"); fcntl.flock(self.f, fcntl.LOCK_EX); return self
    def __exit__(self, *a):
        fcntl.flock(self.f, fcntl.LOCK_UN); self.f.close()


def read():
    if not LEASE.exists():
        return {"leader": "claude", "epoch": 0, "renewed_at": "1970-01-01T00:00:00+00:00",
                "ttl_h": TTL_H, "until": None, "paused": False, "reason": "init"}
    try:
        return json.loads(LEASE.read_text())
    except Exception:
        return None


def write(l):
    tmp = LEASE.with_suffix(".tmp"); tmp.write_text(json.dumps(l, indent=1)); os.replace(tmp, LEASE)


def expired(l):
    return now() > datetime.fromisoformat(l["renewed_at"]) + timedelta(hours=l.get("ttl_h", TTL_H))


def main(argv):
    if not argv:
        print(__doc__); return 0
    cmd, args = argv[0], argv[1:]
    opt = lambda k: (args[args.index(k) + 1] if k in args else None)
    with Locked():
        l = read()
        if l is None:
            event("lease unreadable"); print("lease unreadable"); return 3
        if cmd == "status":
            l["expired"] = expired(l); print(json.dumps(l)); return 0
        if cmd in ("pause", "resume"):
            l["paused"] = cmd == "pause"; write(l); event(cmd); return 0
        who = args[0] if args and not args[0].startswith("--") else None
        if cmd == "renew":
            if l["leader"] != who:
                return 1
            l["renewed_at"] = now().isoformat(); write(l); return 0
        if cmd == "acquire":
            if l.get("paused") or (l["leader"] != who and not expired(l)):
                return 1
            l.update(leader=who, epoch=l["epoch"] + 1, renewed_at=now().isoformat(),
                     until=opt("--until"), reason=opt("--reason") or "acquire")
            write(l); event(f"acquire {who} epoch={l['epoch']} until={l['until']} reason={l['reason']}")
            print(l["epoch"]); return 0
        if cmd == "takeover":
            prev = l["leader"]
            l.update(leader=who, epoch=l["epoch"] + 1, renewed_at=now().isoformat(),
                     until=opt("--until"), reason=f"takeover from {prev}")
            write(l); event(f"takeover {who} from {prev} epoch={l['epoch']}"); print(l["epoch"]); return 0
        if cmd == "release":
            # leader gives up: mark expired so the watchdog re-evaluates
            l["renewed_at"] = "1970-01-01T00:00:00+00:00"; write(l)
            event(f"release by {l['leader']} epoch={l['epoch']}"); return 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
