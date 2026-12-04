# Orchestrator state

Leader protocol: docs/FAILOVER.md. Unchecked items = pending work (the watchdog uses this).

## Queue
- [ ] conjC: r1 Thm C1 (c=(8/9)^{1/3}) + r2 D2 (in-model upper bound 1.85954) both spot-checked; r3 queued — add linear-algebra cost to M_r, raise the lower constant, check r2 Thm 2
- [x] torsion: T1 CLOSED AND SHARP (r3 Thm 4.1/4.2 spot-checked; exponent 1/max(A,1), sharp for A<=1). Remaining open targets T2 (fixed curve, unconditional) and genus 2 moved to a new run if pursued
- [ ] detexp: r1 still incomplete (quota); re-queued
- [ ] factP: r1 still incomplete (quota); re-queued
- [x] R3-forced-splitting: merged; confirms Wall II (notes/review-R3-forced-splitting.md)

- [ ] grh: NEW — what Dirichlet GRH buys for factoring (G1 constant, G2 deterministic exponent, G3 α<1/3?, G4 Cogentic dependency audit); r1 directions written, queue after r4

## Closed
- [x] Rounds 1–2 survey paths (P1–P5, R2-A/B/C): see SURVEY.md

## Budget notes
- Gemini harness: carbon-high provers/verifiers, neon-medium summarizer/advisor.
- Gemini quota is shared across all models and small (~4–5 long carbon-high calls per 5 h window).
  Round 1 trimmed: conjC D1–D4 (D2 done), torsion D1–D2 (both drafts done), detexp D1–D2 (D2 done),
  factP D3–D4. Provers/verifiers carbon-high, cross/audit carbon-medium, summarizer/advisor neon-low,
  jobs=1, timeout 90 min. Expect ~1 run-round per day.

- 2026-11-27: Gemini WEEKLY quota exhausted until ~2026-12-03 ~10:30 UTC. Queue factoring-queue-r2 waits
  through it (max_quota_wait_h=170). Gemini failover leader cannot do useful work before then.

- 2026-12-04: Gemini pool reset; queue factoring-queue-r4 running on carbon-high. GPT-OSS removed from agy's
  model list; fallback chain now validated against `agy models` and alternates pools.

- 2026-12-04: Lean pilot done — Opus (via agy) proved torsion_core, statement-audited, 3 standard axioms
  (notes/leanverify-pilot.md). Local 8B prover insufficient for research lemmas.

- 2026-12-04 (late): BOTH agy weekly pools exhausted — Gemini resets 2026-12-10 22:01 UTC, Claude/GPT
  2026-12-11 06:32 UTC. The earlier 5h-bucket resets were consumed within hours. factoring-queue-r5 will
  sleep through it (30-min re-checks) and resume automatically; grh r1 and conjC r3 are mid-round with
  cached partial results, so no completed work is lost.
- Lean: 2/2 research-adjacent lemmas machine-checked by Opus via agy (torsion_core, simplex_card_le), both
  statement-audited by me. Local 8B prover: 0/1.
