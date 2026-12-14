# Adversarial review — tools/cogentic_lite/run_round.py @ 68fc1a9 (+ queue.sh)

Reviewed 2026-12-13. Line numbers are as of commit 68fc1a9. Nothing was changed.
Verdict up front: **the tool-enabled path is not safe to trust for the re-audit currently queued.**
Two findings (F1, F4) are live right now and one (F4) explains why every conjC round reports
`lemmas_extracted: 0`. Severities: silent-corruption = a wrong verdict/ledger entry with no visible
symptom; wasted-quota = burns the pool or stalls; cosmetic = untidy but harmless.

---

## F1. Staged files collide on basename — the D2 re-audit will read the wrong document [silent-corruption]

**Lines 140-149.** `dst = ind / Path(rel).name` flattens every staged path into `inputs/<basename>`.
`runs/conjC/directions_r5.json` D2 stages:

```
paths/sa-highdeg/REPORT.md   (42,099 B)
paths/sa-n4r/REPORT.md       (22,814 B)
```

Both land on `inputs/REPORT.md`; the second write wins, so **sa-highdeg/REPORT.md — the document D2 is
supposed to audit — is destroyed and replaced by sa-n4r/REPORT.md.** The workspace block then lists
`- inputs/REPORT.md` twice (lines 151-154), so the agent believes it has both and will quote sa-n4r while
labelling it sa-highdeg. This is worse than the 12-13 no-access bug: that one produced an honest
"NOT VISIBLE" disclaimer, this one produces a confident audit of the wrong paper.
D1 escapes only by luck (`REPORT.md` + `spotcheck-sa-specialq.md`).

**Minimal fix:** `dst = ind / rel.replace("/", "__")` (and stage the same mangled name into the prompt
list), or `ind / Path(rel).parent.name / Path(rel).name` with `parents=True`. Add an assertion that
`len(set(staged)) == len(files)`.

## F2. Only `prove()` passes `files=` — verifier, cross, auditor and advisor are still blind [silent-corruption]

**Confirmed, as suspected.** The only call site with `files=` is line 292 (`prove`). These do not:

| stage | line | gets files? |
|---|---|---|
| briefing (summarizer) | 276-280 | no |
| prover | 287-292 | **yes** |
| per-draft verdict | 303-305 | no |
| cross verdict | 314-317 | no |
| lemma audit | 320-325 | no |
| lemma re-verification | 331-334 | no |
| advisor | 370-375 | no |

**Why it matters, concretely.** For an audit-type direction the prover *is* the auditor. Under
`--stage-files` the auditor can open `paths/sa-specialq/REPORT.md`; the adversarial verifier that decides
whether the audit stands **cannot**. The verifier is instructed (lines 296-297) to "assume every citation
is wrong until checked" and is then handed a draft full of citations to a document it is forbidden to read
(it gets the `NOTOOLS` preamble, line 134). Two failure modes, both silent: it rejects the audit for
unverifiable quotations (same class as already-fixed bug 2), or it waves them through. Either way the
`VERDICT:` line that feeds `acc_drafts` (line 345) and `record.md` (line 364) is not evidence about the
audit's correctness. The 12-13 bug is half-fixed: the attacker can see the target, the referee cannot.

The audit stage (320-325), which is what actually mints ledger lemmas, is likewise blind, and so is the
cross verifier that is the second half of the `acc_drafts` conjunction.

**Minimal fix:** thread `files=` through from the direction to `verify`, `cross`, `aud` (union of all
directions' `inline` lists) — the staging cost is a file copy, not quota. Keep `brief`/advisor text-only.

## F3. The cache key is the log path and nothing else [silent-corruption]

**Lines 128-131.** `agy()` returns the existing log if it is non-empty and not exactly `AGY_FAILED`.
The key encodes neither the prompt, the model, nor whether tools/staging were enabled. Consequences:

1. **Re-running a round with `--stage-files` reuses the answers produced without file access.** Any round
   whose `*.md` logs already exist (conjC rounds 1-4, torsion 1-3, grh 1) will replay the paraphrase-era
   drafts and verdicts verbatim, including the "NOT VISIBLE" ones, while the run summary reports a
   successful staged round. `runs/conjC/round_5/` currently holds only `D1.briefing.md.err0`, so r5 itself
   is not yet poisoned — but it will be as soon as any stage succeeds and is retried (see F7).
2. **Editing `directions_r*.json` and re-running is a no-op for every stage whose log exists.** The new
   claim is silently ignored and the old draft is re-verified, re-audited and re-recorded under the new
   claim text (`record.md` line 364 writes `d['claim']`, not the claim the draft was produced from). That
   is a ledger entry attributing a draft to a direction it never saw.
3. `*.model` sidecars (line 188) are written but never read, so provenance is not checked either.

**Minimal fix:** write a sibling `<log>.key` containing
`sha256(prompt + model + str(bool(files or tools)) + repr(sorted(files or [])))` and treat the cache as a
miss when it is absent or differs; mention the mismatch on stderr so the re-run is visible.

## F4. `MAXARG` truncation cuts the END of the prompt — i.e. the role instructions [silent-corruption] — CONFIRMED FIRING

**Lines 135-136.** `prompt = prompt[:MAXARG] + "\n\n[TRUNCATED]"`. Every prompt in this file is built as
`context … THEN the instructions`, so the clipped region is always the task specification, never the
filler. Measured on `runs/conjC/round_4` (len(common)=9,486; per=35,504; drafts 44,875 / 58,405 / 10;
verdicts 19,618 / 20,234 / 1,907):

```
audit prompt length = 122,983  >  MAXARG 120,000   (over by 2,983)
```

The last 2,983 characters are D3's draft, D3's verdict **and the entire auditor instruction block**
("Separate lemmas with a line '=== LEMMA ==='…", lines 322-324). The auditor therefore never learned it
was an auditor. `runs/conjC/round_4/audit.md` is a 51 KB *new proof* containing zero `=== LEMMA ===`
separators — and its own header says "Drafts D1 and D2 are excerpted at 35,577 characters, Verdict D2 is
truncated inside Confirmed Lemma 5", exactly where the arithmetic predicts the cut. This is why
`lemmas_extracted: 0, lemmas_accepted: 0` on conjC r1, r2 and r4 in `runs/queue.log`. **The lemma pipeline
has never produced a ledger entry for conjC, and it looked like "no lemmas were confirmed".**

**Minimal fix:** split the prompt into `(head_context, tail_instructions)` and truncate only the head:
`if len(h)+len(t) > MAXARG: h = h[:MAXARG-len(t)-120] + "\n\n[CONTEXT TRUNCATED BY HARNESS]"`. Then
`print(..., file=sys.stderr)` whenever truncation happens — it must never be silent.

## F5. The excerpt budget ignores the verdicts and the preamble [silent-corruption]

**Lines 309-313 and 320-321.** `per` is computed from `MAXARG - len(common) - 4000` divided by the number
of drafts, but the audit prompt also carries the **full, un-excerpted verdicts** (41,759 B on conjC r4) plus
the `TOOLSOK`/`NOTOOLS` preamble (lines 66-70) and the staging block (151-154), none of which are in the
budget. Overflow is therefore structural, not accidental, for any round with ≥2 real drafts. The 4,000-byte
slack is also smaller than one verdict.

**Minimal fix:** compute the audit budget separately —
`per_audit = (MAXARG - len(common) - len(PREAMBLE) - len(instr) - 2000) // (2*len(drafts))` — and run both
drafts *and* verdicts through `excerpt()` at that budget.

## F6. `=== LEMMA ===` is matched literally [silent-corruption]

**Line 326.** `aud.split("=== LEMMA ===")` requires the separator character-for-character. The harness
itself writes the *numbered* variant `=== LEMMA {k} ===` at line 330, which is the obvious thing for a
model to imitate; `=== LEMMA 1 ===`, `===LEMMA===` or `**=== LEMMA ===**` all yield zero lemmas, reported
as `lemmas_extracted: 0` — indistinguishable from "the auditor confirmed nothing".

**Minimal fix:** `lemmas = [s.strip() for s in re.split(r"(?m)^\s*\**=+\s*LEMMA[^=\n]*=+\**\s*$", aud)[1:] …]`
and `print` a warning when the audit is non-trivial but the split returned nothing.

## F7. The briefing log is both cache and derived artefact — re-runs duplicate the inlined documents [silent-corruption]

**Lines 270-282.** In the history branch: `b = agy(...) + inline_for(d)` (line 280), then line 281 writes
`b` over the very file `agy()` just used as its log. On the next run `agy()` reads that file, finds a
non-empty non-`AGY_FAILED` string, returns summary+documents, and `inline_for(d)` is appended **again**.
Each re-run adds another full copy of the inlined documents (52-65 KB for the r5 directions). Two copies
plus `common` exceeds `MAXARG`, so the second re-run of any round ≥2 silently decapitates the prover prompt
via F4 — the prover loses "You are a research mathematician… End with CLAIMED RESULTS" and free-associates
from the problem statement instead.

Second defect in the same lines: if the summarizer fails, `b = "AGY_FAILED" + <60 KB of documents>`, which
is written to the log and is **not** equal to `"AGY_FAILED"`, so (a) it is cached forever as a valid
briefing, (b) `agy()` will never retry it, and (c) the `fails` counter at line 379 (exact string compare)
does not see it. A failed briefing is reported as a clean round.

Third, cosmetic: lines 281-282 are dead for the no-history branch, which returns at 274.

**Minimal fix:** keep the agy log pristine and write the composed briefing to a different path
(`{id}.briefing.full.md`); guard with `if b.startswith("AGY_FAILED"): return b`.

## F8. `--stage-files` only suppresses inlining in round 1 [wasted-quota + contradiction]

**Line 272 vs line 280.** Round 1 honours `a.stage_files` (`"" if a.stage_files else inline_for(d)`);
rounds ≥2 call `inline_for(d)` unconditionally. For conjC r5 (record non-empty, `inline` present) the
documents are therefore **both inlined into the briefing and staged into the job folder** — the staging
path's whole purpose (not re-paying 60 KB on each of 3 retries) is defeated, and the prover gets two
descriptions of the same files.

It also resurrects bug 6a: the r5 claims open with "The documents you must audit are INLINED BELOW in your
briefing — read them there; **you have no file access**", while `TOOLSOK` (lines 66-68) tells the same agent
it *does* have file tools over staged copies. A careful agent gets contradictory instructions about the
same documents; a careless one trusts the claim text and ignores the staged (correct, F1 aside) files.

**Minimal fix:** `("" if a.stage_files else inline_for(d))` at line 280 too, and drop the "you have no file
access" sentence from `directions_r5.json` (behaviour change — flagged, not applied).

## F9. `strip_round()` deletes before it knows there is a replacement [silent-corruption]

**Lines 347-358.** The regexes themselves are sound; I replayed them against `runs/torsion/ledger.md`
(41,203 B, 19 round-headers, 3 EXCLUDED lines): stripping round 1 leaves 14,003 B with all 9 round-2
entries intact, stripping round 2 leaves 27,231 B with all 10 round-1 entries intact, stripping round 3 is
a no-op. `\[round {k}\]` cannot prefix-match (`round 1]` ≠ `round 10]`), and the `\n- \[round ` alternative
in the lookahead correctly leaves a round's own EXCLUDED lines to the second regex. No neighbour corruption.

The danger is elsewhere: **the delete is unconditional and runs before the replacement content is known to
exist.** `accepted` (line 341) is empty whenever the audit failed (F4/F6/AGY_FAILED), so re-running a round
whose audit degrades wipes that round's previously accepted lemmas out of `ledger.md` and writes nothing
back. The lemmas are gone from every subsequent prompt and from the ledger, while the summary line prints a
plausible `lemmas_accepted: 0`. Same for `excluded`.

Two smaller ones in the same area:
* **Line 241** reads `ledger`/`record` *before* `strip_round` runs at 353, so a re-run briefs its summarizer
  on round k's own previous attempt as if it were prior history, and presents as VERIFIED LEDGER lemmas it
  is about to delete.
* The lookahead terminates on any `\n- [round `, so a model-authored line beginning `- [round ` inside a
  lemma body or a `fatal objection` block (both are verbatim model text, lines 356 and 366) ends the
  deletion early and orphans the tail of that entry as unattributed free text in the ledger.

**Minimal fix:** build the new text in memory and only write when the round produced something —
`if accepted or excluded or not previously_had_entries: strip+append else: print("[ledger] round k produced
nothing; keeping existing entries", file=sys.stderr)`. Re-read `ledger`/`record` after stripping, or strip
first thing in `main()`. Indent appended bodies (or prefix with `> `) so model text cannot start a line
with `- [round ` or `## [round `.

## F10. Batched lemma verdicts: misnumbering silently moves an ACCEPT onto the wrong lemma [silent-corruption]

**Lines 327-341.** Three problems with `re.search(rf"LEMMA {k}:\s*VERDICT:\s*\**ACCEPT", txt)` (line 335):

1. **The indices are global, the model's are usually local.** Batch 1 asks about lemmas 7-13; a model that
   renumbers its answers 1-7 produces no match and all seven are dropped. Batch 0 asks about 0-6; a model
   that renumbers 1-7 produces *six accidental matches that are off by one* — the harness reads lemma 1's
   label for lemma 1 when the model meant lemma 0's content, so **a rejected lemma can be entered in the
   ledger as accepted, under a different lemma's text.** 0-based indexing makes this specific corruption
   much more likely; nothing in the prompt (331-333) pins the numbering, and nothing checks that every `k`
   in the batch appears in the reply.
2. **Markdown bolding breaks the pattern.** `**LEMMA 3: VERDICT: ACCEPT**` matches, but the equally common
   `**LEMMA 3:** VERDICT: ACCEPT` and `LEMMA 3: **VERDICT: ACCEPT**` do not (`\**` sits *after* `VERDICT:`
   only). The current per-lemma logs show models do bold these labels (`runs/torsion/round_2/D2.verdict.md`
   line 1 is `**VERDICT: ACCEPT**`).
3. **Missing/malformed ⇒ dropped as rejected**, and `AGY_FAILED` on one batch silently rejects all 7.

**Which direction is dangerous:** 2 and 3 fail *safe* for the ledger (a good lemma is lost — costly, and it
corrupts the headline statistic "only 9 of 21 lemmas survived isolation", which is exactly the number a
director reads as evidence against a path, but it does not put a false lemma in the ledger). **1 fails
unsafe**: it transplants verdicts between lemmas. That is the one to fix first.

4. **Cache key** (line 334) is `lemmabatch{ks[0]}.verdict.md` — a function of the batch's *start index*,
   not of the lemmas in it. Re-running a round after the audit changes (very likely, given F4/F6) applies
   the old batch's verdicts to a completely different set of lemmas, with no mismatch detectable anywhere.
   The historical per-lemma logs (`lemma{k}.verdict.md`) use a different name, so there is no cross-scheme
   collision — only a full re-pay, which is acceptable.

**Minimal fix:** label batch items `L{k}` with explicit 1-based display and echo the exact required lines in
the prompt; parse with
`re.search(rf"(?mi)^\W*LEMMA\W*{k}\W*:?\W*VERDICT\W*:?\W*(ACCEPT|REJECT)", txt)`; treat a missing or
duplicate verdict as `None` and **print the list of unparsed indices** rather than folding them into REJECT;
include a hash of `body` in the log filename.

## F11. Draft-acceptance regexes are unanchored and asterisk-fragile; a failed cross call reads as REJECT [silent-corruption]

**Lines 345-346 and 362.**
* `re.search(r"VERDICT:\s*\**ACCEPT", verdicts[i])` scans the whole verdict, so a `VERDICT: ACCEPT` anywhere
  — in an echoed output template (the template is handed to the model verbatim at line 297), in the
  `CONFIRMED LEMMAS` section, in a quoted draft — accepts a rejected draft.
* It disagrees with line 362, which takes the **first** `VERDICT:\s*\**(\w+)`. `record.md` can therefore say
  `verdict: REJECT` while the same draft appears in `accepted_drafts` in the round summary.
* `**VERDICT:** ACCEPT` matches neither (the `\**` is positioned only after the colon), producing
  `verdict: ?` plus `cross: REJECT` — a silently downgraded accept.
* **If `cross == "AGY_FAILED"`, `re.search(rf"DRAFT {i}: …ACCEPT")` fails for every draft and line 365 writes
  `cross: REJECT` for all of them, with no marker that the cross verifier never ran.**

**Minimal fix:** one helper `verdict_of(txt)` that strips `*`/`_`, takes the **last** line-anchored
`^\W*VERDICT\W*:?\W*(ACCEPT|REJECT)`, returns `None` otherwise; use it for both sites; and write
`cross: n/a (cross verifier failed)` when `cross == "AGY_FAILED"`.

## F12. `AGY_FAILED` drafts are verified, audited and recorded as if they were drafts [silent-corruption]

**Lines 293, 302-306, 320-321, 359-367.** `prove()` returning `"AGY_FAILED"` puts that 10-byte string into
`drafts`, and nothing downstream filters it. Live example: `runs/conjC/round_4/D3.draft.md` is exactly 10
bytes, and `D3.verdict.md` is a 1,907-byte adversarial verdict on the literal string `AGY_FAILED`, which
produced `record.md:75` — a round-4 entry for D3 reading `verdict: REJECT; cross: REJECT` that is
indistinguishable from a genuine mathematical rejection. The direction looks explored and refuted when it
was never attempted. (`agy_failures: 1` is printed, but it does not say *which* stage, and it is not in
`record.md` where the decision is later read from.)

**Minimal fix:** `drafts = {i: t for i, t in … if t != "AGY_FAILED"}` before stage 3, and write
`verdict: NOT ATTEMPTED (prover failed)` into `record.md` for the dropped ids.

## F13. `led_trim` presents truncated mathematical statements as VERIFIED [silent-corruption]

**Lines 243-246.** Above 12 KB the ledger is reduced to lines starting with `#`, `**Statement` or
`- [round`. Lemma *names* survive, but a `**Statement.**` paragraph is kept only up to its first newline.
Replayed on `runs/torsion/ledger.md` the agents currently see entries like

```
### Lemma D1.5 (Explicit Smooth-Number Bound via Rankin's Method)
**Statement.** For real numbers Z >= 1 and y >= 2, let Psi(Z,y) := … Then for every alpha in (0,1),
setting B_alpha := (1-2^{-alpha})^{-1}, one has
```

— the inequality itself is on the next line and is dropped. A prover can then cite "Lemma D1.5" with a
*different* bound and no verifier has anything to contradict it, because the ledger it is checked against
genuinely says nothing. The appended note ("ask for a full proof by lemma name if you need it", line 246)
describes a capability no agent in this harness has. This is live on `runs/torsion` (41 KB ledger).

**Minimal fix:** keep whole statement *paragraphs* (accumulate until a blank line) and cap per lemma, e.g.
`blocks = re.split(r"(?m)^## ", ledger); keep ("## "+b)[:1200] for each`, up to the 12 KB budget; drop
oldest-first rather than mid-sentence, and say how many lemmas were omitted.

## F14. The `-low` fallback chain never crosses to the Claude pool — conjC r5 is asleep for 139 hours [wasted-quota]

**Lines 29-35, 199-214.** The `-high` and `-medium` chains alternate pools; the `-low` chain does not:
`gemini-4-carbon-low → claude-sonnet-5-5-low → gemini-4-neon-low → gemini-3.8-flash-low → (end)`. The
default `--light-model` is **`gemini-4-neon-low`**, which enters that chain *after* its only Claude entry,
so from `neon-low` the chain stays inside the exhausted Gemini pool and then terminates. `agy models`
evidently does not offer `gemini-3.8-flash-low`, so `next_model` returns `None` and `agy()` falls through
to the sleep branch. Observed right now:

```
runs/conjC/round_5/D1.briefing.md.err0 : "Individual quota reached … Resets in 139h22m53s"
runs/conjC/round5.log                  : "[agy] quota exhausted for gemini-4-neon-low; sleeping 8364 min"
```

With `max_quota_wait_h=170` (line 126) that is a legal ~6-day sleep, re-entered every 30 minutes
(lines 210-213), on the *cheapest* stage of the round, while the Claude pool may well be full — and
`queue.sh` is serial, so **the entire queue is blocked behind a summarizer**. The 12-03 fix (re-walking
from `orig_model`) does not help, because the chain from `orig_model` is the dead one.

**Minimal fix:** add `"gemini-4-neon-low": "claude-sonnet-5-5-low"` ordering (i.e. put the Claude entry
*after* neon: `carbon-low → neon-low → claude-sonnet-5-5-low → flash-low`), and cap `max_quota_wait_h` for
non-prover roles at, say, 6. Both are behaviour changes — flagged, not applied.

## F15. Fallback decision at line 199 ignores the usage data it already has [wasted-quota]

**Line 199.** `nxt = next_model(model) if wait > FALLBACK_AFTER_S else None` keys off the *error string's*
reset time only. `pick_model` (107-123) has the real per-pool fractions and could pick the best pool
directly; as written a model whose pool is at 1% but resets in 59 minutes is slept on rather than switched.
Minor next to F14 but the same root cause.

## F16. Smaller items [cosmetic]

* **Lines 170-180:** the usage-renaming block is duplicated and the second copy (175-180) is unreachable —
  after 170-173 the dict always has `input_tokens`. Harmless; delete one.
* **Line 190:** `WORK.parent / "factoring-in-p" / "runs" / "usage.jsonl"` hardcodes the repo name and
  location; use `Path(__file__).resolve().parents[2] / "runs" / "usage.jsonl"` (the same `src_root` line 140
  computes correctly).
* **Lines 158-160:** the `local-claude:` test backend always passes `--allowedTools` regardless of
  `tools`/`files`, and never passes `--mode auto --add-dir`. The agy-quota skill advertises it as the way to
  "test the path before trusting it", but it does not exercise the agy flags that F1/F2 live in — the canary
  self-test in 68fc1a9 therefore proves less than it appears to.
* **Line 137:** job dirs are `mkdtemp`'d and never removed, including one per `/usage` poll (line 88). The
  agent's `out/` scratch is never collected either, despite the module docstring (lines 18-21) saying it is —
  if a tool-enabled agent writes its answer to `out/proof.md` and returns "written to out/proof.md", that
  stub becomes the draft and the real work is only recoverable from an un-GC'd temp dir.
* **Line 342:** `re.findall(r"EXCLUDED:\s*(.*)", aud)` matches `EXCLUDED:` anywhere in 50 KB of prose
  (including an echo of the instruction at line 324) and captures only the first line of a multi-line item.
  Junk and half-sentences enter `ledger.md` as `- [round k] EXCLUDED: …` and are presented to all later
  rounds as settled dead ends. Anchor it: `(?m)^\s*[-*]?\s*EXCLUDED:\s*(.+)$`.
* **Line 239:** `out.mkdir(exist_ok=True)` without `parents=True`; **line 240** gives a bare traceback for a
  missing `directions_r*.json` (the grh r2 failure in `runs/queue.log`). Both visible, so low priority.
* **queue.sh line 5:** `> runs/$r/round$k.log` truncates the previous attempt's log, destroying the
  diagnostics for the run being re-run (the fallback/sleep history among them). Use `>>` or `.log.$(date +%s)`.
  Also unquoted `runs/$r` and no `set -u`.

---

## Priority order for fixing

1. **F4** (prompt truncation eats the instructions) — already silently broke every conjC lemma audit.
2. **F1** (basename collision) — will silently mis-audit D2 on the queued r5.
3. **F3** (cache ignores the prompt) — makes every re-run untrustworthy, including the fixes above.
4. **F2** (verifier has no file access) — the re-audit's referee cannot check what it is refereeing.
5. **F10.1/F10.4**, **F9**, **F12**, **F11**, **F13** — each puts a wrong entry in a ledger or record.
6. **F14** — unblocks the queue.

A general observation: five of the six already-fixed bugs and at least seven findings here share one
shape — **the harness silently substitutes a degraded input (a truncated prompt, a stale cache entry, a
missing file, a failed call, a trimmed statement) for the real one, and the stage downstream cannot tell.**
Consider making degradation loud by construction: a single `Degraded` exception/marker that every
truncation, cache hit, missing file and `AGY_FAILED` raises or records, surfaced in the round summary and
written into `record.md`, so no verdict can ever be produced from a silently degraded input again.
