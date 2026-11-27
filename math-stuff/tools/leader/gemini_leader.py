#!/usr/bin/env python3
"""Gemini leader driver (docs/FAILOVER.md §4). Gemini decides (text -> JSON); this code executes.

gemini_leader.py --epoch E --until ISO [--dry-run] [--max-cycles K]
Works in its own git worktree on branch leader/gemini-e<E>; never touches master; never pushes.
"""
import argparse, json, re, subprocess, sys, time
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "cogentic_lite"))
import lease as L
from run_round import agy

ROOT = L.ROOT
MODEL = "gemini-4-carbon-high"  # falls back to claude-opus-5-5-high, then gpt-oss, via run_round.agy
ROUNDS_PER_DAY, CALLS_PER_DAY, BACKOFF_H, MAX_FAILS = 4, 150, 3, 3
ACTIONS = {"run_round", "spot_check", "review", "state", "close_run", "wait", "stop"}


def sh(*cmd, cwd=None):
    return subprocess.run(list(cmd), cwd=cwd, capture_output=True, text=True)


def log(msg):
    L.event(f"gemini-leader: {msg}")
    print(datetime.now(timezone.utc).isoformat(timespec="seconds"), msg, flush=True)


def fenced(epoch):
    l = L.read()
    return l is None or l["leader"] != "gemini" or l["epoch"] != epoch


def worktree(epoch):
    wt = ROOT.parent / f"factoring-in-p-gemini-e{epoch}"
    if not wt.exists():
        r = sh("git", "worktree", "add", "-b", f"leader/gemini-e{epoch}", str(wt), "master", cwd=ROOT)
        if r.returncode:
            sh("git", "worktree", "add", str(wt), f"leader/gemini-e{epoch}", cwd=ROOT)
    return wt


def runs(wt):
    return sorted(p.name for p in (wt / "runs").iterdir() if (p / "problem.md").exists())


def tail(p, n):
    p = Path(p)
    return p.read_text()[-n:] if p.exists() else ""


def context(wt):
    parts = [f"# STATUS.md\n{tail(wt/'STATUS.md', 6000)}",
             f"# ORCHESTRATOR_STATE.md\n{tail(wt/'ORCHESTRATOR_STATE.md', 6000)}"]
    for r in runs(wt):
        d = wt / "runs" / r
        rounds = sorted(int(m.group(1)) for x in d.glob("round_*") if (m := re.match(r"round_(\d+)$", x.name)))
        last = rounds[-1] if rounds else 0
        parts.append(f"## RUN {r} (last completed round dir: {last})\n### problem (head)\n"
                     f"{(d/'problem.md').read_text()[:2500]}\n### ledger (tail)\n{tail(d/'ledger.md', 4000)}\n"
                     f"### record (tail)\n{tail(d/'record.md', 4000)}\n### last round log\n"
                     f"{tail(d/f'round{last}.log', 800)}\n### advisor allocation advice\n"
                     f"{tail(d/f'round_{last}/advisor.md', 1500)}")
    return "\n\n".join(parts)


def validate(dec, wt):
    if not isinstance(dec, dict) or dec.get("action") not in ACTIONS:
        return "bad action"
    a = dec["action"]
    if a in ("run_round", "spot_check", "close_run", "review") and dec.get("run") not in runs(wt):
        return "unknown run"
    if a == "run_round":
        ds = dec.get("directions")
        if not (isinstance(ds, list) and 1 <= len(ds) <= 4 and
                all(isinstance(x, dict) and re.fullmatch(r"D\d{1,2}", str(x.get("id", ""))) and
                    isinstance(x.get("claim"), str) and 20 < len(x["claim"]) < 1500 for x in ds)):
            return "bad directions"
        if not isinstance(dec.get("round"), int) or (wt/"runs"/dec["run"]/f"round_{dec['round']}").exists():
            return "bad or existing round number"
    if a in ("review", "state") and not (isinstance(dec.get("text"), str) and len(dec["text"]) > 20):
        return "missing text"
    return None


def decide(wt, prompt_tmpl, epoch, logdir, k):
    out = agy(prompt_tmpl + "\n\n" + context(wt), MODEL, logdir / f"decision{k}.txt")
    for attempt in range(2):
        m = re.search(r"\{.*\}", out, re.S)
        try:
            dec = json.loads(m.group(0)) if m else None
        except json.JSONDecodeError:
            dec = None
        err = validate(dec, wt) if dec is not None else "no JSON"
        if not err:
            return dec
        out = agy(f"Your previous decision was invalid ({err}). Previous output:\n{out[:6000]}\n\n"
                  "Return ONLY one corrected JSON object matching the schema.", MODEL,
                  logdir / f"decision{k}.repair{attempt}.txt")
    log(f"invalid decision after repair: {err}")
    return None


def execute(dec, wt, epoch, logdir, k, dry):
    a, label = dec["action"], f"[gemini-epoch {epoch}, not Claude-reviewed]"
    if dry:
        log(f"DRY-RUN decision: {json.dumps(dec)[:600]}"); return "dry"
    if a == "run_round":
        d = wt / "runs" / dec["run"]; dj = d / f"directions_r{dec['round']}.json"
        dj.write_text(json.dumps(dec["directions"], indent=1))
        r = sh(sys.executable, "-I", str(wt / "tools/cogentic_lite/run_round.py"), str(d), str(dec["round"]),
               str(dj), "--jobs", "2", cwd=wt)
        (d / f"round{dec['round']}.log").write_text(r.stdout + r.stderr)
        # label anything this round added to the ledger
        lp = d / "ledger.md"
        lp.write_text(lp.read_text().replace(f"## [round {dec['round']}] lemma", f"## [round {dec['round']}] lemma {label}"))
        return f"run_round {dec['run']} r{dec['round']}: {r.stdout.strip()[-300:]}"
    if a == "spot_check":
        d = wt / "runs" / dec["run"]
        rounds = sorted(int(x.name.split("_")[1]) for x in d.glob("round_*") if x.name.split("_")[1].isdigit())
        if not rounds:
            return "nothing to spot-check"
        rd = d / f"round_{rounds[-1]}"
        text = "\n\n".join(p.read_text()[:30000] for p in sorted(rd.glob("*.draft.md")))
        v = agy("You are an independent adversarial spot-check verifier. Assume every step is wrong until "
                "justified and every citation wrong until checked. For each draft below give VERDICT: "
                f"ACCEPT|REJECT with the decisive reason.\n\n# PROBLEM\n{(d/'problem.md').read_text()}\n\n{text}",
                MODEL, rd / f"spotcheck-e{epoch}.md")
        return f"spot_check {dec['run']} r{rounds[-1]}: {v[:200]}"
    if a == "review":
        p = wt / "notes" / f"gemini-review-{dec['run']}-e{epoch}-{k}.md"
        p.write_text(f"# Gemini review {label}\n\n{dec['text']}\n"); return f"review -> {p.name}"
    if a == "state":
        (wt / "ORCHESTRATOR_STATE.md").write_text(dec["text"] + f"\n\n_Last written by Gemini leader, epoch {epoch}._\n")
        return "state updated"
    if a == "close_run":
        sp = wt / "ORCHESTRATOR_STATE.md"
        s = sp.read_text() if sp.exists() else ""
        s = re.sub(rf"^- \[ \] (.*\b{re.escape(dec['run'])}\b.*)$", r"- [x] \1 (closed by Gemini epoch %d)" % epoch, s, flags=re.M)
        sp.write_text(s); return f"closed {dec['run']}"
    return a


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--epoch", type=int, required=True); ap.add_argument("--until", required=True)
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--max-cycles", type=int, default=10**6)
    a = ap.parse_args()
    until = datetime.fromisoformat(a.until)
    if fenced(a.epoch):
        log(f"not leader for epoch {a.epoch}; exit"); return
    wt = worktree(a.epoch); logdir = L.D / f"gemini-e{a.epoch}"; logdir.mkdir(exist_ok=True)
    prompt = (HERE / "ORCHESTRATOR_PROMPT.md").read_text()
    day, rounds_today, fails = datetime.now(timezone.utc).date(), 0, 0
    log(f"start epoch={a.epoch} until={a.until} worktree={wt} dry={a.dry_run}")
    for k in range(a.max_cycles):
        if datetime.now(timezone.utc) >= until:
            log("until reached; releasing lease for re-probe"); L.main(["release"]); break
        if fenced(a.epoch):
            log("fenced by newer epoch; exit"); break
        L.main(["renew", "gemini"])
        if datetime.now(timezone.utc).date() != day:
            day, rounds_today = datetime.now(timezone.utc).date(), 0
        dec = decide(wt, prompt, a.epoch, logdir, k)
        if dec is None:
            fails += 1
            if fails >= MAX_FAILS:
                log("too many failed cycles; pausing"); L.main(["pause"]); break
            time.sleep(BACKOFF_H * 3600); continue
        if dec["action"] == "stop":
            log(f"stop: {dec.get('rationale','')}"); L.main(["release"]); break
        if dec["action"] == "wait":
            time.sleep(min(float(dec.get("wait_hours", 3)), 12) * 3600); continue
        if dec["action"] == "run_round" and rounds_today >= ROUNDS_PER_DAY:
            log("round budget for today used; waiting"); time.sleep(6 * 3600); continue
        res = execute(dec, wt, a.epoch, logdir, k, a.dry_run)
        if a.dry_run:
            break
        if "AGY_FAILED" in res or '"agy_failures": ' in res and re.search(r'"agy_failures": [1-9]', res):
            fails += 1
        else:
            fails = 0
        rounds_today += dec["action"] == "run_round"
        sh("git", "add", "-A", cwd=wt)
        sh("git", "commit", "-qm", f"{res[:70]}\n\nRationale: {dec.get('rationale','')[:400]}\n\n"
           f"Leader: gemini (epoch {a.epoch})", cwd=wt)
        log(f"cycle {k}: {res[:200]}")
        if fails >= MAX_FAILS:
            log("repeated agy failures; pausing"); L.main(["pause"]); break
        if fenced(a.epoch):
            log("fenced after step; exit"); break


if __name__ == "__main__":
    main()
