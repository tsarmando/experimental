# Orchestrator state

Leader protocol: docs/FAILOVER.md. Unchecked items = pending work (the watchdog uses this).

## Queue
- [ ] conjC: r1 done (Thm C1 spot-checked, c=(8/9)^{1/3}); r2 re-queued after quota failure
- [ ] torsion: r2 done — T1 ACCEPTED and Claude-spot-checked (unconditional ECM torsion barrier, all A); r3 queued (T2 without GRH, genus 2, sharpness)
- [ ] detexp: r1 mostly failed on Gemini weekly quota; re-queued
- [ ] factP: r1 failed on Gemini weekly quota; re-queued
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
