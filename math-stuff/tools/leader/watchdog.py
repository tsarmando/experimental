#!/usr/bin/env python3
"""Watchdog: fail over to the Gemini leader when Claude is out of quota (docs/FAILOVER.md §3).

Run every 30 min (systemd user timer). Env for testing:
  FAILOVER_PROBE_STUB="<text>"   use this text instead of calling the claude CLI
  FAILOVER_NO_START=1            decide + acquire, but don't start the driver
"""
import os, re, subprocess, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).parent))
import lease as L

ROOT = L.ROOT
STATE = ROOT / "ORCHESTRATOR_STATE.md"
MIN_RESET_H = float(os.environ.get("FAILOVER_MIN_RESET_H", "6"))
UNPARSED_H = 12
PROBE_OK_TTL_H = float(os.environ.get("FAILOVER_PROBE_OK_TTL_H", "3"))  # rate-limited but reset time unparseable: lead this long, then re-probe


def pending_work():
    return STATE.exists() and re.search(r"^- \[ \]", STATE.read_text(), re.M) is not None


def probe():
    stub = os.environ.get("FAILOVER_PROBE_STUB")
    if stub is not None:
        return stub
    try:
        r = subprocess.run(["claude", "-p", "Reply with exactly: OK"], capture_output=True, text=True,
                           timeout=120, cwd="/tmp")
        return (r.stdout + "\n" + r.stderr).strip()
    except Exception as e:
        return f"PROBE_ERROR {e}"


def parse_reset(text, now):
    """'... limit · resets 12:20pm (America/Los_Angeles)' or 'resets Dec 2, 9am (...)'."""
    m = re.search(r"resets\s+([^()\n]+?)\s*\(([A-Za-z_]+/[A-Za-z_]+)\)", text)
    if not m:
        return None
    s, tz = m.group(1).strip().rstrip("·").strip(), ZoneInfo(m.group(2))
    loc = now.astimezone(tz)
    for fmt in ("%I:%M%p", "%I%p", "%b %d, %I:%M%p", "%b %d, %I%p", "%b %d at %I:%M%p", "%b %d at %I%p",
                "%b %d"):
        try:
            t = (datetime.strptime(f"{loc.year} {s.upper()}", "%Y " + fmt) if "%b" in fmt
                 else datetime.strptime(s.upper(), fmt))  # %b/%p match case-insensitively
        except ValueError:
            continue
        if "%b" in fmt:
            t = t.replace(tzinfo=tz)
            if t < loc - timedelta(days=1):
                t = t.replace(year=loc.year + 1)
        else:
            t = loc.replace(hour=t.hour, minute=t.minute, second=0, microsecond=0)
            if t <= loc:
                t += timedelta(days=1)
        return t.astimezone(timezone.utc)
    return None


def main():
    now = datetime.now(timezone.utc)
    with L.Locked():
        l = L.read()
    if l is None:
        L.event("watchdog: lease unreadable, no action"); return
    if l.get("paused"):
        return
    if l["leader"] == "gemini" and not L.expired(l):
        return  # Gemini driver is running and renewing
    if not L.expired(l):
        return
    if not pending_work():
        return
    pf = L.D / "last_probe_ok"
    if pf.exists() and (now.timestamp() - pf.stat().st_mtime) < PROBE_OK_TTL_H * 3600:
        return  # Claude answered recently; don't spend tokens re-probing every 30 min
    out = probe()
    if re.search(r"^\s*OK\s*$", out, re.M) and "limit" not in out.lower():
        L.event("watchdog: lease expired but Claude probe OK (user idle) — no failover")
        (L.D / "last_probe_ok").touch(); return
    if re.search(r"limit|rate.?limit|429", out, re.I):
        reset = parse_reset(out, now)
        if reset is not None and reset - now < timedelta(hours=MIN_RESET_H):
            L.event(f"watchdog: Claude limited, resets {reset.isoformat()} (<{MIN_RESET_H}h) — wait"); return
        until = reset or now + timedelta(hours=UNPARSED_H)
        rc = L.main(["acquire", "gemini", "--until", until.isoformat(),
                     "--reason", f"claude quota until {until.isoformat()}"])
        if rc != 0:
            return
        epoch = L.read()["epoch"]
        L.event(f"watchdog: FAILOVER to gemini epoch={epoch} until={until.isoformat()}")
        if os.environ.get("FAILOVER_NO_START"):
            return
        log = open(L.D / f"gemini-e{epoch}.log", "a")
        subprocess.Popen([sys.executable, "-I", str(ROOT / "tools/leader/gemini_leader.py"),
                          "--epoch", str(epoch), "--until", until.isoformat()],
                         stdout=log, stderr=log, start_new_session=True, cwd=str(ROOT))
        return
    L.event(f"watchdog: unclear probe result, no failover: {out[:200]!r}")


if __name__ == "__main__":
    main()
