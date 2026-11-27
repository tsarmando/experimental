# Orchestrator state

Leader protocol: docs/FAILOVER.md. Unchecked items = pending work (the watchdog uses this).

## Queue
- [ ] conjC: r1 done (D3 Theorem C1 spot-checked correct, c=(8/9)^{1/3}); r1 cross/audit + r2 queued
- [ ] torsion: r1 done (D2 Thm 1 spot-checked correct); r2 queued
- [ ] detexp: r1 mostly failed on Gemini weekly quota; re-queued
- [ ] factP: r1 failed on Gemini weekly quota; re-queued
- [x] R3-forced-splitting: merged; confirms Wall II (notes/review-R3-forced-splitting.md)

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
