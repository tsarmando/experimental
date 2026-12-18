#!/usr/bin/env python3
"""Cogentic-style prove/verify round driven by Gemini via `agy -p` (text only).

Usage: run_round.py RUN_DIR ROUND directions.json [--provers-model M] [--verifier-model M] [--jobs J]
directions.json: [{"id": "D1", "claim": "..."}, ...]   (written by the orchestrator)

Pipeline per round (all outputs under RUN_DIR/round_K/, short summary printed):
  briefing (summarizer) -> draft (prover) -> per-draft verdict (verifier) -> cross verdict ->
  lemma audit (auditor) -> isolated re-verification -> ledger/record append -> advisor -> standing.md
agy guardrails: runs from a fresh job dir under ~/claude-scratch/gemini-work, --sandbox, no tools wanted.
"""
import argparse, json, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AGY = os.path.expanduser("~/.local/bin/agy")
CLAUDE = os.path.expanduser("~/.local/bin/claude")
# Tool-enabled mode: stage a job folder with the documents the agent needs, let it read/write there, and
# collect what it wrote. Cheaper than inlining (a 60 KB document is re-paid on every retry) and lets the agent
# fetch only what it opens. Per the agy skill: a fresh job dir under gemini-work, --sandbox, never
# --dangerously-skip-permissions, never pointed at the real repo.
TOOL_ALLOW = "Read,Write,Edit,Grep,Glob"
WORK = Path(os.path.expanduser("~/claude-scratch/gemini-work"))
MAXARG = 120_000
# When a model's quota pool is out for more than FALLBACK_AFTER_S, switch to the next model in this chain.
# The chain alternates pools (Gemini <-> Claude) and steps down in cost, so work continues on whichever
# pool has quota. Unknown names are skipped automatically (agy's model list changes: GPT-OSS was dropped
# 2026-12-04). Keep each entry's effort comparable to its predecessor's.
FALLBACK = {# every chain must CROSS pools, or it sleeps on an empty pool while the other is full (bug F14)
            "gemini-4-carbon-high": "claude-opus-5-5-high", "claude-opus-5-5-high": "gemini-4-neon-high",
            "gemini-4-neon-high": "claude-sonnet-5-5-high", "claude-sonnet-5-5-high": "gemini-3.8-flash-high",
            "gemini-3.8-flash-high": "claude-sonnet-5-5-medium",
            "gemini-4-carbon-medium": "claude-opus-5-5-medium", "claude-opus-5-5-medium": "gemini-4-neon-medium",
            "gemini-4-neon-medium": "claude-sonnet-5-5-medium",
            "claude-sonnet-5-5-medium": "gemini-3.8-flash-medium",
            "gemini-3.8-flash-medium": "claude-sonnet-5-5-low",
            "gemini-4-carbon-low": "claude-sonnet-5-5-low", "claude-sonnet-5-5-low": "gemini-4-neon-low",
            "gemini-4-neon-low": "gemini-3.8-flash-low", "gemini-3.8-flash-low": "claude-sonnet-5-5-low"}

_MODELS = None


def known_models():
    """Model ids agy currently offers; empty set if the listing fails (then no name is filtered)."""
    global _MODELS
    if _MODELS is None:
        try:
            r = subprocess.run([AGY, "models"], capture_output=True, text=True, timeout=120)
            _MODELS = {ln.split("\t")[0].strip() for ln in r.stdout.splitlines() if "\t" in ln}
        except Exception:
            _MODELS = set()
    return _MODELS


def next_model(model):
    """Next model in the chain that agy actually offers."""
    seen = set()
    nxt = FALLBACK.get(model)
    while nxt and nxt not in seen:
        seen.add(nxt)
        if not known_models() or nxt in known_models():
            return nxt
        nxt = FALLBACK.get(nxt)
    return None


FALLBACK_AFTER_S = 3600
# NOTE: prompts are text-only with tools disabled, so agents CANNOT read repo files. Any direction that
# asks an agent to audit or build on a document MUST inline that document's text (see notes/review-conjC-r4-audit.md).
TOOLSOK = ("Answer with plain text (Markdown + LaTeX ok) as your FINAL message. You DO have file tools "
           "(Read/Write/Edit/Grep/Glob) scoped to your job folder — use them to read the staged documents. "
           "Do not create plans or artifacts; your answer must be the text you return, not a file.\n\n")
NOTOOLS = ("Answer directly in plain text (Markdown + LaTeX ok). Do not use any tools, do not read or "
           "write files, do not create plans or artifacts.\n\n")


_USAGE = {"t": 0, "data": {}}


def pool_of(model):
    return "Gemini Models" if model.startswith("gemini") else "Claude and GPT models"


def agy_usage(max_age_s=600):
    """Remaining quota per pool via `agy -p /usage` (0 tokens; see the agy-quota skill). Cached for max_age_s.
    Returns {pool: (min remaining fraction over its live buckets, earliest reset epoch or None)}; {} on failure."""
    if time.time() - _USAGE["t"] < max_age_s:
        return _USAGE["data"]
    from datetime import datetime
    data = {}
    try:
        job = tempfile.mkdtemp(prefix="agyjob_", dir=WORK)
        r = subprocess.run([AGY, "-p", "/usage", "--output-format", "json"], cwd=job, capture_output=True,
                           text=True, timeout=120, env={**os.environ, "AGY_CLI_DISABLE_AUTO_UPDATE": "1"})
        d = json.loads(r.stdout[r.stdout.index("{"):])
        for g in d["command"]["data"]["groups"]:
            fr, rs = [], []
            for b in g["buckets"]:
                if isinstance(b.get("remaining_fraction"), (int, float)):
                    fr.append(b["remaining_fraction"])
                    if b.get("reset_time"):
                        rs.append(datetime.fromisoformat(b["reset_time"].replace("Z", "+00:00")).timestamp())
            if fr:
                data[g["name"]] = (min(fr), min(rs) if rs else None)
    except Exception as e:
        print(f"[agy] /usage check failed: {e}", file=sys.stderr, flush=True)
    _USAGE.update(t=time.time(), data=data)
    return data


def pick_model(model, min_fraction=0.02):
    """Walk the FALLBACK chain past models whose pool is (nearly) empty and won't reset within FALLBACK_AFTER_S."""
    seen = set()
    while model not in seen:
        seen.add(model)
        u = agy_usage().get(pool_of(model))
        if u is None or u[0] > min_fraction:
            return model
        if u[1] is not None and u[1] - time.time() < FALLBACK_AFTER_S:
            return model                      # resets soon: let agy()'s quota wait handle it
        nxt = next_model(model)
        if nxt is None:
            return model
        print(f"[agy] {pool_of(model)} quota at {u[0]:.0%}; preflight switch {model} -> {nxt}",
              file=sys.stderr, flush=True)
        model = nxt
    return model


def agy(prompt, model, log, timeout=5400, tries=3, max_quota_wait_h=170, files=None, tools=False):
    """Cached (re-runs reuse finished calls) and quota-aware (sleeps until 'Resets in XhYm')."""
    import hashlib
    key = hashlib.sha256((prompt + "|" + model + "|" + repr(sorted(files or []))).encode()).hexdigest()[:16]
    kf = Path(str(log) + ".key")
    if Path(log).exists():
        prev = Path(log).read_text()
        if prev.strip() and prev.strip() != "AGY_FAILED" and kf.exists() and kf.read_text().strip() == key:
            return prev
    orig_model = model
    model = pick_model(model)
    prompt = (TOOLSOK if (files or tools) else NOTOOLS) + prompt
    if len(prompt) > MAXARG:
        # Keep the head (problem/ledger) AND the tail (the actual instructions). Cutting the tail silently
        # removed task instructions and broke lemma extraction in 10/13 rounds; see paths/harness-review.
        tail = max(8000, MAXARG // 4)
        head = MAXARG - tail - 200
        prompt = (prompt[:head] + f"\n\n[HARNESS CUT {len(prompt) - MAXARG + 200} CHARS FROM THE MIDDLE — "
                  "the task instructions below are intact]\n\n" + prompt[-tail:])
    job = tempfile.mkdtemp(prefix="agyjob_", dir=WORK)
    staged = []
    if files:
        src_root = Path(__file__).resolve().parents[2]
        ind = Path(job) / "inputs"; ind.mkdir(exist_ok=True)
        for rel in files:
            fp = src_root / rel
            if fp.exists():
                dst = ind / rel.replace("/", "__")   # keep the path: basenames collide (REPORT.md)
                dst.write_text(fp.read_text(errors="ignore"))
                staged.append(f"inputs/{dst.name}")
            else:
                staged.append(f"[MISSING: {rel}]")
        (Path(job) / "out").mkdir(exist_ok=True)
        prompt = (prompt + "\n\n# YOUR WORKSPACE\nYou have file tools scoped to this folder. The documents you "
                  "need are staged here:\n" + "\n".join(f"- {x}" for x in staged) +
                  "\nRead them with your file tools. Write any scratch work under out/. Your FINAL ANSWER must "
                  "still be the text you return, not a file.")
    t = waited = 0
    while t < tries:
        try:
            if model.startswith("local-claude:"):
                cmd = [CLAUDE, "-p", prompt, "--model", model.split(":", 1)[1], "--add-dir", job,
                       "--allowedTools", TOOL_ALLOW, "--output-format", "json"]
            else:
                cmd = [AGY, "-p", prompt, "--model", model, "--sandbox", "--output-format", "json"]
                if tools or files:
                    cmd += ["--mode", "auto", "--add-dir", job]
            r = subprocess.run(cmd, cwd=job, capture_output=True, text=True, timeout=timeout)
            out, usage = r.stdout.strip(), None
            try:  # json mode: pull the real token counts, then unwrap the text
                j = json.loads(out[out.index("{"):])
                usage = j.get("usage")
                if usage and "input_tokens" not in usage:   # claude CLI naming differs
                    usage = {"input_tokens": usage.get("inputTokens", 0),
                             "output_tokens": usage.get("outputTokens", 0), "thinking_tokens": 0,
                             "cache_read_tokens": usage.get("cache_read_input_tokens", 0), "total_tokens": 0}
                txt = (j.get("response") or j.get("result") or j.get("text") or "").strip()
                if usage and "input_tokens" not in usage:   # claude CLI naming
                    usage = {"input_tokens": usage.get("input_tokens", usage.get("inputTokens", 0)),
                             "output_tokens": usage.get("output_tokens", usage.get("outputTokens", 0)),
                             "thinking_tokens": 0,
                             "cache_read_tokens": usage.get("cache_read_input_tokens", 0),
                             "total_tokens": 0}
                if txt:            # only unwrap when we actually found the text field
                    out = txt
            except Exception:
                pass
            both = r.stdout + "\n" + r.stderr
            if r.returncode == 0 and out and "RESOURCE_EXHAUSTED" not in both:
                Path(log).write_text(out)
                Path(str(log) + ".model").write_text(model)
                kf.write_text(key)
                if usage:  # append one JSON line per successful call: the real quota draw
                    with open(WORK.parent / "factoring-in-p" / "runs" / "usage.jsonl", "a") as uf:
                        uf.write(json.dumps({"t": int(time.time()), "model": model,
                                             "log": str(log), **usage}) + "\n")
                return out
            Path(str(log) + f".err{t}").write_text(both)
            _USAGE["t"] = 0
            m = re.search(r"Resets in (?:(\d+)h)?(?:(\d+)m)?", both)
            if ("RESOURCE_EXHAUSTED" in both or "quota" in both.lower()) and m:
                wait = int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + 120
                nxt = next_model(model) if wait > FALLBACK_AFTER_S else None
                if nxt is not None:
                    print(f"[agy] quota out for {model} ({wait//3600} h); falling back to {nxt}",
                          file=sys.stderr, flush=True)
                    model = nxt
                    continue
                if waited + wait <= max_quota_wait_h * 3600:
                    print(f"[agy] quota exhausted for {model}; sleeping {wait//60} min",
                          file=sys.stderr, flush=True)
                    # sleep in short steps and re-walk the chain from the original model, so a pool
                    # higher in the chain that resets earlier is picked up (bug seen 2026-11-29..12-03)
                    step = min(wait, 1800)
                    time.sleep(step); waited += step
                    _USAGE["t"] = 0
                    model = pick_model(orig_model)
                    continue  # quota waits don't consume a try
        except subprocess.TimeoutExpired:
            Path(str(log) + f".err{t}").write_text("timeout")
        t += 1
        time.sleep(30 * t)
    Path(log).write_text("AGY_FAILED")
    return "AGY_FAILED"


def rd(p):
    p = Path(p)
    return p.read_text() if p.exists() else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run"); ap.add_argument("round", type=int); ap.add_argument("directions")
    ap.add_argument("--prover-model", default="gemini-4-carbon-high")
    ap.add_argument("--verifier-model", default="gemini-4-carbon-medium")
    ap.add_argument("--light-model", default="gemini-4-neon-low")
    ap.add_argument("--mid-model", default="gemini-4-carbon-medium")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--stage-files", action="store_true",
                    help="give agents file tools over a staged job folder instead of inlining documents")
    a = ap.parse_args()
    run = Path(a.run); out = run / f"round_{a.round}"; out.mkdir(exist_ok=True)
    dirs = json.loads(Path(a.directions).read_text())
    problem, ledger, record, standing = (rd(run / f) for f in
                                         ("problem.md", "ledger.md", "record.md", "standing.md"))
    led_trim = ledger if len(ledger) <= 12000 else (
        "\n".join(l for l in ledger.splitlines()
                  if l.startswith(("#", "**Statement", "- [round")) or "EXCLUDED" in l)[:12000]
        + "\n[LEDGER TRIMMED to statements; ask for a full proof by lemma name if you need it]")
    common = f"# PROBLEM\n{problem}\n\n# STANDING INSTRUCTIONS\n{standing}\n\n# VERIFIED LEDGER\n{led_trim}\n"
    pool = ThreadPoolExecutor(a.jobs)

    # 1. briefings (skip summarizer when there is no history)
    def inline_for(d):
        """Inline referenced documents: prompts are text-only, so agents cannot open repo files."""
        out_parts, budget = [], 60000
        for rel in d.get("inline", []):
            fp = run.parent.parent / rel if not Path(rel).is_absolute() else Path(rel)
            if not fp.exists():
                fp = Path(rel)
            if not fp.exists():
                out_parts.append(f"\n# [MISSING DOCUMENT: {rel} — not found; treat as NOT VISIBLE]\n")
                continue
            txt = fp.read_text(errors="ignore")
            if len(txt) > budget:
                txt = txt[:budget] + f"\n\n[EXCERPT ENDS: harness cut {rel} at {budget} of {len(txt)} chars]"
            budget -= min(len(txt), budget)
            out_parts.append(f"\n# INLINED DOCUMENT: {rel}\n{txt}\n")
            if budget <= 0:
                break
        return "".join(out_parts)

    def brief(d):
        if "## [round" not in record:
            b = f"Your direction: {d['claim']}" + ("" if a.stage_files else inline_for(d))
            (out / f"{d['id']}.briefing.md").write_text(b)
            return b
        else:
            b = agy(f"{common}\n# RECORD OF ATTEMPTS\n{record}\n\nYou are a summarizer. Write a briefing "
                    f"(<= 900 words) for a prover assigned this direction: {d['claim']}\nSelect the most "
                    "informative prior attempts and verifier objections, list what is excluded, and suggest "
                    "possible next steps. Do not give your own opinion on the final answer.",
                    a.light_model, out / f"{d['id']}.briefing.md") + inline_for(d)
        (out / f"{d['id']}.briefing.md").write_text(b)
        return b
    briefs = dict(zip([d["id"] for d in dirs], pool.map(brief, dirs)))

    # 2. provers
    def prove(d):
        return agy(f"{common}\n# BRIEFING\n{briefs[d['id']]}\n\nYou are a research mathematician (prover). "
                   "Produce a complete, rigorous proof (or disproof/counterexample) of the claim in your "
                   "direction, or the strongest partial result you can prove. State every lemma precisely. "
                   "Mark any unproved step 'GAP:'. End with a section 'CLAIMED RESULTS' listing exactly what "
                   "you claim to have proved.", a.prover_model, out / f"{d['id']}.draft.md",
                   files=(d.get("inline") if a.stage_files else None))
    drafts = dict(zip([d["id"] for d in dirs], pool.map(prove, dirs)))

    # 3. per-draft adversarial verification
    VPROMPT = ("You are an adversarial verifier. Assume every step is wrong until justified and every "
               "citation is wrong until checked. Check the draft line by line against the problem. Output:\n"
               "VERDICT: ACCEPT | REJECT\nFATAL: ...\nSERIOUS: ...\nMINOR: ...\n"
               "CONFIRMED LEMMAS: (lemmas inside the draft that are correct even if the draft fails, stated "
               "self-contained)\n")
    claim = {d["id"]: d["claim"] for d in dirs}
    stage_all = sorted({f for d in dirs for f in d.get("inline", [])}) or None
    def verify(i):
        return agy(f"{common}\n# THIS DRAFT'S ASSIGNED DIRECTION (judge scope against this, not the whole "
                   f"problem)\n{claim[i]}\n\n# DRAFT {i}\n{drafts[i]}\n\n{VPROMPT}", a.verifier_model,
                   out / f"{i}.verdict.md", files=(stage_all if a.stage_files else None))
    verdicts = dict(zip(drafts, pool.map(verify, drafts)))

    # 4. cross-draft verification
    per = max(8000, (MAXARG - len(common) - 4000) // max(1, len(drafts)))
    def excerpt(t):
        return t if len(t) <= per else (t[:per] + f"\n\n[EXCERPT ENDS: harness cut the draft at {per} of "
                                        f"{len(t)} chars; the cut is NOT a defect of the draft]")
    alld = "\n\n".join(f"# DRAFT {i} (assigned direction: {claim[i]})\n{excerpt(t)}" for i, t in drafts.items())
    cross = agy(f"{common}\n{alld}\n\nYou are a cross-draft verifier. Read all drafts side by side. Find "
                "shared blind spots, contradictions between drafts, and compare their strength. Judge each draft against "
                "its own assigned direction; per-draft verdicts are given separately. For each "
                "draft output 'DRAFT <id>: ACCEPT|REJECT — reason'.", a.mid_model, out / "cross.md",
                files=(stage_all if a.stage_files else None))

    # 5. auditor: extract confirmed lemmas, re-verify each in isolation
    aud = agy(f"{common}\n" + "\n\n".join(f"# DRAFT {i}\n{excerpt(drafts[i])}\n# VERDICT {i}\n{verdicts[i]}"
                                         for i in drafts) +
              "\n\nYou are an auditor. Extract lemmas that verifiers confirmed (even inside rejected drafts). "
              "Rewrite each as a fully self-contained statement with its proof. Separate lemmas with a line "
              "'=== LEMMA ==='. Also list EXCLUDED: claims shown false or approaches shown dead, one per line.",
              a.mid_model, out / "audit.md", files=(stage_all if a.stage_files else None))
    lemmas = [s.strip() for s in aud.split("=== LEMMA ===")[1:] if len(s.strip()) > 50]
    def reverify_batch(batch):
        ks, body = batch, ""
        for k in batch:
            body += f"\n=== LEMMA {k} ===\n{lemmas[k]}\n"
        txt = agy("You are an adversarial verifier. Check each lemma below IN ISOLATION; assume each is wrong "
                  "until justified. For each, output a line exactly 'LEMMA <k>: VERDICT: ACCEPT' or "
                  "'LEMMA <k>: VERDICT: REJECT', then a short reason.\n" + body,
                  a.mid_model, out / f"lemmabatch{ks[0]}.verdict.md")
        res = []
        for k in ks:
            m = re.search(rf"LEMMA {k}\s*:\s*VERDICT:\s*\**(ACCEPT|REJECT)", txt)
            res.append((k, (m.group(1) == "ACCEPT") if m else None))   # None = unparsed, not accepted
        return res
    BATCH = 7
    batches = [list(range(i, min(i + BATCH, len(lemmas)))) for i in range(0, len(lemmas), BATCH)]
    lv = {}
    for res in pool.map(reverify_batch, batches):
        lv.update(dict(res))
    accepted = [lemmas[k] for k in range(len(lemmas)) if lv.get(k) is True]
    unparsed = sum(1 for k in range(len(lemmas)) if lv.get(k) is None)
    excluded = re.findall(r"EXCLUDED:\s*(.*)", aud)

    # 6. record + ledger
    acc_drafts = [i for i in drafts if re.search(r"VERDICT:\s*\**ACCEPT", verdicts[i])
                  and re.search(rf"DRAFT {i}:\s*\**ACCEPT", cross)]
    def strip_round(path, k):
        """Make re-runs idempotent: drop entries previously written for round k."""
        txt = rd(path)
        txt = re.sub(rf"\n## \[round {k}\][^\n]*\n.*?(?=\n## \[round |\n- \[round |\Z)", "", txt, flags=re.S)
        txt = re.sub(rf"\n- \[round {k}\] EXCLUDED:[^\n]*", "", txt)
        Path(path).write_text(txt)
    strip_round(run / "ledger.md", a.round); strip_round(run / "record.md", a.round)
    with open(run / "ledger.md", "a") as f:
        for L in accepted:
            f.write(f"\n## [round {a.round}] lemma\n{L}\n")
        for e in excluded:
            f.write(f"\n- [round {a.round}] EXCLUDED: {e}\n")
    with open(run / "record.md", "a") as f:
        for d in dirs:
            v = verdicts[d["id"]]
            failed = v.strip() == "AGY_FAILED" or not v.strip()
            m = None if failed else re.search(r"VERDICT:\s*\**(\w+)", v)
            obj = re.search(r"FATAL:(.*?)(SERIOUS:|$)", v, re.S)
            f.write(f"\n## [round {a.round}] {d['id']}: {d['claim'][:200]}\nverdict: "
                    f"{'CALL_FAILED' if failed else (m.group(1) if m else 'UNPARSED')}; cross: {'ACCEPT' if d['id'] in acc_drafts else 'REJECT'}\n"
                    f"fatal objection: {(obj.group(1).strip()[:600] if obj else 'n/a')}\n"
                    f"draft: round_{a.round}/{d['id']}.draft.md\n")

    # 7. advisor
    adv = agy(f"# STANDING INSTRUCTIONS\n{standing}\n\n# RECORD\n{rd(run / 'record.md')}\n\n# CROSS VERDICT\n"
              f"{cross}\n\nYou are a process advisor. Review the verification logs for recurring mistakes, "
              "gaps and verifier blind spots. Output an updated full 'Standing instructions' list (<= 25 "
              "bullets) for provers and verifiers, then a section 'ALLOCATION ADVICE' for the orchestrator. "
              "Do not give mathematical opinions on what the answer is or which direction is promising.",
              a.light_model, out / "advisor.md")
    if adv != "AGY_FAILED":
        (run / "standing.md").write_text("# Standing instructions\n\n" + adv.split("ALLOCATION ADVICE")[0])

    fails = sum(1 for p in out.glob("*.md") if p.read_text().strip() == "AGY_FAILED")
    print(json.dumps({"round": a.round, "drafts": len(drafts), "accepted_drafts": acc_drafts,
                      "verdicts": {i: ("CALL_FAILED" if (v.strip() == "AGY_FAILED" or not v.strip())
                                        else (re.search(r"VERDICT:\s*\**(\w+)", v) or [None, "UNPARSED"])[1])
                                   for i, v in verdicts.items()},
                      "lemmas_extracted": len(lemmas), "lemmas_accepted": len(accepted),
                      "lemmas_unparsed": unparsed,
                      "excluded": len(excluded), "agy_failures": fails}))


if __name__ == "__main__":
    main()
