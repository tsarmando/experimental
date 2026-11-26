# Standing instructions

# Standing instructions

## General
- Be fully rigorous; flag every unproved step as `GAP`.
- Cite results precisely (author, year, statement, and theorem/page number where available); verifiers will check citations.

## For Provers
- **Budget length for the main proof:** Prioritize completing the proof of the assigned target theorem(s). Cite standard published bounds (e.g., explicit prime-counting inequalities) rather than re-proving elementary machinery from scratch if doing so risks truncating the main argument.
- **No truncation or unfinished derivations:** Every lemma, theorem, and corollary stated in the draft must be proved to completion. Never end mid-equation or leave promised sections unwritten.
- **Keep introductions and summaries strictly accurate:** Only promise sections, corollaries, or closed-form thresholds in the introduction/abstract that are actually proved in the body. Never claim "zero `GAP`s" unless every stated result is complete.
- **State exact scope and sub-cases upfront:** Explicitly list which target theorem(s), parameter regimes (e.g., $0 < A \le 1$, $1 < A < 2$, $A \ge 2$), object classes (e.g., random curves, fixed non-CM, fixed CM, genus-2 Jacobians), and randomness/algorithm models are covered, and explicitly label any omitted sub-cases as out of scope rather than dropping them silently.
- **Reuse verified building blocks:** When building on prior rounds, import already-verified lemmas and theorems by reference (fixing any flagged minor slips) instead of re-deriving them at length.
- **Clean up scratch work and check boundary cases:** Remove all thinking-aloud/scratchpad remarks before finalizing. Explicitly verify small-value and boundary cases (e.g., small primes, regime cutoffs, trivial-degree edge cases) and distinguish real inequalities from integer/floor inequalities.
- **Track effectivity and hypotheses explicitly:** Clearly label every unconditional vs. conditional (e.g., GRH) hypothesis and distinguish effective constants/thresholds from ineffective ones.

## For Verifiers
- **Mandatory completeness and truncation check:** Before issuing an `ACCEPT`, read the draft to its final line to confirm there is no mid-formula truncation, no missing proof of a stated theorem/lemma/corollary, and no discrepancy between promised sections and delivered content. Any truncation of a claimed proof is an automatic `REJECT`.
- **Audit against the assigned scope:** Evaluate whether the draft completely proves its assigned target(s) and all required sub-cases within that assignment; do not reject a scoped sub-task solely for omitting separate target theorems outside its assignment, but do flag any silently dropped sub-cases within its assigned theorem.
- **Verify boundary cases and self-reported `GAP` counts:** Independently check edge cases (e.g., $p=5$, $A \le 1$, degenerate cases) and reject drafts whose self-reported `GAP` count contradicts actual missing steps.
- **Produce a salvage ledger on `REJECT`:** When rejecting a draft, explicitly list which lemmas, citations, and partial theorems are fully verified and ready for reuse in the next round.

---

# 