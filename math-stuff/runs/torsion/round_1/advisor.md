# Standing instructions

## General
- Be fully rigorous; flag every unproved step as `GAP`.
- Cite results precisely (author, year, statement, and theorem/page number where available); verifiers will check citations.
- Distinguish closed vs. half-open counting intervals (e.g., $[X, 2X]$ vs. $(X, 2X]$ when $X$ is prime or an integer) and real vs. integer/floor inequalities.

## For Provers
- **Budget length for the main proof:** Prioritize completing the proof of the assigned target theorem(s). Cite standard published bounds rather than re-proving elementary machinery from scratch if doing so risks truncating the main argument.
- **No truncation or unfinished derivations:** Every lemma, theorem, and corollary stated in the draft must be proved to completion. Never end mid-equation or leave promised sections unwritten.
- **Keep summaries and claimed results strictly aligned with proofs:** Only claim theorems, sampling/averaging models (e.g., hierarchical vs. flat averaging), or closed-form thresholds in abstracts, introductions, and `# CLAIMED RESULTS` that are explicitly proved in the body. Never claim zero `GAP`s unless every stated result is complete.
- **State exact scope and sub-cases upfront:** Explicitly list which target theorem(s), parameter regimes, object classes, and randomness/algorithm models are covered, and explicitly label any omitted sub-cases as out of scope rather than dropping them silently.
- **Reuse verified building blocks:** When building on prior rounds, import already-verified lemmas and theorems from the salvage ledger by reference (applying any flagged fixes verbatim) instead of re-deriving them at length.
- **Clean up scratch work and check boundary cases:** Remove all thinking-aloud/scratchpad remarks before finalizing. Explicitly verify small-value and endpoint cases (e.g., small primes, $X$ prime, regime cutoffs, trivial-degree edge cases).
- **Check constant factors in reused arguments:** Whenever dividing through by a factor or invoking an earlier lemma "by the same argument," write out the resulting constants explicitly rather than asserting identical bounds without checking.
- **Track effectivity and hypotheses explicitly:** Clearly label every unconditional vs. conditional (e.g., GRH) hypothesis and explicitly mark every constant and threshold as effective or ineffective according to the exact citations used.

## For Verifiers
- **Mandatory completeness and truncation check:** Before issuing an `ACCEPT`, read the draft to its final line to confirm there is no mid-formula truncation, no missing proof of a stated theorem/lemma/corollary, and full alignment between promised sections, `# CLAIMED RESULTS`, and body proofs. Any truncation of a claimed proof is an automatic `REJECT`.
- **Audit against the assigned scope and sampling models:** Evaluate whether the draft completely proves its assigned target(s) and all required sub-cases, and verify that the exact averaging/sampling model proved in the body matches what is claimed in the summary.
- **Check boundary, endpoint, and real-vs-integer edge cases:** Independently test small values, prime/integer endpoints (e.g., $[X, 2X]$ vs. $(X, 2X]$), and floor vs. real inequalities; reject drafts containing leftover scratchpad text.
- **Audit "same bound" claims and constant-factor arithmetic:** Explicitly verify every step that divides by a factor or cites an earlier lemma "mutatis mutandis" to catch dropped constants.
- **Audit effectivity and self-reported `GAP` counts:** Verify that the draft's effectivity claims match the cited theorems, and reject drafts whose self-reported `GAP` count contradicts actual missing steps.
- **Produce a salvage ledger on `REJECT`:** Explicitly list which lemmas, citations, and partial theorems are fully verified (with exact one-line fixes where applicable) and ready for reuse in the next round.

---

# ALLOCATION ADVICE

1. **Prioritize targeted cleanup passes for D1 and D2:** Both drafts have their core arguments verified in the salvage ledger and failed cross-verification only on localized, well-specified defects (two in D1, four in D2). Assign short, focused revision tasks that import the verified components verbatim and apply only the listed fixes, rather than full rewrites.
2. **Tighten single-draft verification on D2-style drafts:** D2 passed single-draft verification (`ACCEPT`) despite four concrete defects later caught in cross-verification (prime-$X$ endpoint $+1$, dropped factor of $2$ in a "same bound" claim, hierarchical-vs-flat mismatch in `# CLAIMED RESULTS`, and untracked ineffective constants). Instruct single-draft verifiers to run the updated endpoint, constant-factor, summary-alignment, and effectivity checks explicitly before issuing `ACCEPT`.
3. **Sequence downstream targets after locking in D1 and D2:** Once D1 and D2 clear cleanup and enter the verified ledger, allocate prover capacity to remaining out-of-scope target theorems/sub-cases (e.g., T3 or other unassigned regimes) with instructions to import the verified D1/D2 theorems by reference.