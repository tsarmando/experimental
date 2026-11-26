# Orchestrator state

Leader protocol: docs/FAILOVER.md. Unchecked items = pending work (the watchdog uses this).

## Queue
- [ ] conjC: round 1 queued (sequential, quota-aware) (many-ring sieve barrier); next — review round 1, set round-2 directions
- [ ] torsion: round 1 queued (sequential, quota-aware) (ECM torsion barrier); next — review, round 2
- [ ] detexp: round 1 queued (sequential, quota-aware) (deterministic exponent < 1/5 or 2/11 floor); next — review, round 2
- [ ] factP: round 1 queued (sequential, quota-aware) (factoring in P / new barrier); next — review, round 2
- [x] R3-forced-splitting: merged; confirms Wall II (notes/review-R3-forced-splitting.md)

## Closed
- [x] Rounds 1–2 survey paths (P1–P5, R2-A/B/C): see SURVEY.md

## Budget notes
- Gemini harness: carbon-high provers/verifiers, neon-medium summarizer/advisor.
- Gemini quota is shared across all models and small (~4–5 long carbon-high calls per 5 h window).
  Round 1 trimmed: conjC D1–D4 (D2 done), torsion D1–D2 (both drafts done), detexp D1–D2 (D2 done),
  factP D3–D4. Provers/verifiers carbon-high, cross/audit carbon-medium, summarizer/advisor neon-low,
  jobs=1, timeout 90 min. Expect ~1 run-round per day.
