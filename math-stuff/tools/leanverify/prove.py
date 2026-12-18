#!/usr/bin/env python3
"""Local Lean prover loop: a formal statement (with `sorry`) -> Goedel-Prover-V2 on the GPU -> Lean check.

prove.py STATEMENT.lean OUTDIR [--samples 8] [--rounds 2] [--url http://127.0.0.1:8000/v1]
Requires a running vLLM OpenAI-compatible server (tools/leanverify/serve.sh).
Writes OUTDIR/result.json and, on success, OUTDIR/proof.lean. Prints one JSON summary line.
A proof counts only if `lake env lean` exits 0 with no errors and no `sorry` in the file.
"""
import argparse, json, os, re, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PROJ = Path(os.environ.get("LEANVERIFY_PROJ",
                           os.path.expanduser("~/claude-scratch/factoring-in-p/lean/TorsionLean")))
# Default: our own Lean 4.37 project. The Lean 4.9 project existed only for local open-weight prover models
# (trained on that version); that stack was removed 2026-12-18 after going 0/1 on research lemmas.
# The working path is --model agy:claude-opus-5-5-high, which targets current Lean.
LAKE = os.path.expanduser("~/.elan/bin/lake")
PROMPT = ("Complete the following Lean 4 code:\n\n```lean4\n{}```\n\n"
          "Before producing the Lean 4 code to formally prove the given theorem, provide a detailed proof plan "
          "outlining the main proof steps and strategies.\nThe plan should highlight key ideas, intermediate "
          "lemmas, and proof structures that will guide the construction of the final formal proof.")
FIX = ("The proof above failed to compile. Lean reported:\n\n```\n{}\n```\n\n"
       "Revise the proof so that it compiles. Output the complete corrected Lean 4 code in one ```lean4 block.")


def chat_agy(model, messages):
    """Backend for frontier models via agy (text only, sandboxed job dir). model = 'agy:<id>'.
    Waits out an empty quota pool instead of returning empty replies (see the agy-quota skill)."""
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cogentic_lite"))
    try:
        from run_round import agy_usage, pool_of
        for _ in range(48):
            u = agy_usage(max_age_s=300).get(pool_of(model[4:]))
            if u is None or u[0] > 0.02:
                break
            wait = min(max((u[1] or 0) - time.time() + 120, 60), 1800)
            print(f"[leanverify] {pool_of(model[4:])} empty; sleeping {int(wait)//60} min",
                  file=sys.stderr, flush=True)
            time.sleep(wait)
    except Exception as e:
        print(f"[leanverify] quota preflight unavailable: {e}", file=sys.stderr, flush=True)
    job = tempfile.mkdtemp(prefix="agyjob_", dir=os.path.expanduser("~/claude-scratch/gemini-work"))
    convo = "\n\n".join(f"[{m['role'].upper()}]\n{m['content']}" for m in messages)
    prompt = ("Answer in plain text only; do not use tools or files. You are writing Lean 4 + Mathlib "
              "(current version, Lean 4.37). Continue this conversation as the ASSISTANT.\n\n" + convo)
    r = subprocess.run([os.path.expanduser("~/.local/bin/agy"), "-p", prompt, "--model", model[4:], "--sandbox"],
                       cwd=job, capture_output=True, text=True, timeout=5400)
    return r.stdout


def chat(url, model, messages, max_tokens=20000, temperature=0.8):
    if model.startswith("agy:"):
        return chat_agy(model, messages)
    body = json.dumps({"model": model, "messages": messages, "max_tokens": max_tokens,
                       "temperature": temperature, "top_p": 0.95}).encode()
    req = urllib.request.Request(url + "/chat/completions", data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=3600) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def extract(text, preamble=""):
    blocks = re.findall(r"```lean4?\n(.*?)```", text, re.S)
    if not blocks:
        return None
    code = blocks[-1]
    if "import " not in code:          # model often omits the header; reuse the statement's preamble
        code = preamble + "\n" + code
    return code


def check(code, tag, workdir):
    f = workdir / f"{tag}.lean"; f.write_text(code)
    try:
        r = subprocess.run([LAKE, "env", "lean", str(f)], cwd=PROJ, capture_output=True, text=True, timeout=600)
        out = (r.stdout + r.stderr).strip()
    except subprocess.TimeoutExpired:
        return False, "lean timeout (600 s)"
    ok = r.returncode == 0 and "error" not in out and "sorry" not in code and "declaration uses 'sorry'" not in out
    return ok, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("statement"); ap.add_argument("outdir")
    ap.add_argument("--samples", type=int, default=8); ap.add_argument("--rounds", type=int, default=2)
    ap.add_argument("--url", default="http://127.0.0.1:8000/v1")
    ap.add_argument("--model", default="Goedel-LM/Goedel-Prover-V2-8B")
    ap.add_argument("--lean-jobs", type=int, default=4)
    a = ap.parse_args()
    stmt = Path(a.statement).read_text(); out = Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    m = re.search(r"^(theorem|lemma|example)\b", stmt, re.M)
    preamble = stmt[:m.start()] if m else "import Mathlib\n"
    ok0, msg0 = check(stmt, "statement", out)
    if "error" in msg0:
        res = {"status": "bad_statement", "lean": msg0[:2000]}
        (out / "result.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res)[:400]); return
    convs = [[{"role": "user", "content": PROMPT.format(stmt)}] for _ in range(a.samples)]
    gen = ThreadPoolExecutor(a.samples); lean = ThreadPoolExecutor(a.lean_jobs)
    history = []
    for rnd in range(a.rounds + 1):
        replies = list(gen.map(lambda c: chat(a.url, a.model, c), convs))
        for i, r in enumerate(replies):
            (out / f"r{rnd}_s{i}.reply.txt").write_text(r)
        codes = [extract(r, preamble) for r in replies]
        checks = list(lean.map(lambda ic: (check(ic[1], f"r{rnd}_s{ic[0]}", out) if ic[1] else (False, "no lean4 block")),
                               enumerate(codes)))
        for i, ((ok, msg), code) in enumerate(zip(checks, codes)):
            history.append({"round": rnd, "sample": i, "ok": ok, "lean": msg[:1500]})
            if ok:
                (out / "proof.lean").write_text(code)
                res = {"status": "proved", "round": rnd, "sample": i, "seconds": round(time.time() - t0),
                       "attempts": len(history)}
                (out / "result.json").write_text(json.dumps({**res, "history": history}, indent=1))
                print(json.dumps(res)); return
        # self-correction: continue each conversation with its compiler errors
        # keep context small: only the attempted code (not the long plan) goes back to the model
        convs = [c[:1] + [{"role": "assistant", "content": f"```lean4\n{code or ''}```"},
                          {"role": "user", "content": FIX.format(m[:6000])}]
                 for c, code, (_, m) in zip(convs, codes, checks)]
    res = {"status": "failed", "seconds": round(time.time() - t0), "attempts": len(history)}
    (out / "result.json").write_text(json.dumps({**res, "history": history}, indent=1)); print(json.dumps(res))


if __name__ == "__main__":
    main()
