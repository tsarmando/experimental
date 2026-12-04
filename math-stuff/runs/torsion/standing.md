# Standing instructions

# Standing instructions

## General
- Be fully rigorous; flag every unproved step as `GAP`.
- Cite results precisely (author, year, statement, and theorem/page number where available); verifiers will check citations.
- Distinguish closed vs. half-open counting intervals (e.g., $[X, 2X]$ vs. $(X, 2X]$ when $X$ is prime or an integer) and real vs. integer/floor inequalities.
- State only formal mathematical claims; never include informal meta-claims (e.g., "no argument using only $X$ can improve $Y$") unless formalized as an explicit counter-model or barrier theorem.

## For Provers
- **Respect the assigned scope upfront:** Explicitly list which assigned target(s), parameter regimes, object classes, and sampling/algorithm models are proved. Do not silently narrow the target (e.g., to restricted parameter classes or conditional hypotheses) without flagging the shortfall; label any omitted sub-cases as out of scope.
- **Keep drafts within the verification window:** Budget length to stay well under ~20k characters so cross-verifiers can inspect the entire draft without truncation. Import verified ledger results by reference (applying flagged fixes verbatim) and cite standard published bounds rather than re-deriving machinery.
- **No truncation or unfinished derivations:** Every lemma, theorem, and corollary stated in the draft must be proved to completion. Never end mid-equation or leave promised sections unwritten.
- **Keep summaries strictly aligned with theorem statements:** Only claim results, sampling/averaging models (e.g., flat vs. hierarchical), and parameter specializations in abstracts, introductions, and `# CLAIMED RESULTS` that exactly match the proved theorems (including any fixed $\varepsilon$ or threshold choices). Never claim zero `GAP`s unless every stated result is complete.
- **Check constant factors and structural adjustments when adapting results:** Whenever dividing by a factor, adapting a counting lemma to a new family, or invoking an earlier result "by the same argument," write out all resulting constants, kernel/isogeny factors, twist/weighting adjustments, and algorithmic failure modes explicitly.
- **Distinguish method limits from intrinsic limits:** When a proof incurs a loss from a technical step (e.g., a divisor split), state it as a limitation of the method rather than presenting it as sharp or natural.
- **Clean up scratch work and check boundary cases:** Remove all thinking-aloud remarks before finalizing. Explicitly verify small-value, prime/integer endpoint, regime-cutoff, and trivial-degree edge cases.
- **Track effectivity and hypotheses explicitly:** Clearly label every unconditional vs. conditional (e.g., GRH) hypothesis and mark every constant and threshold as effective or ineffective according to the exact citations used.
- **Check ledger combinations first:** Before building new machinery, check whether the target (or a stronger baseline) follows directly by combining existing ledger results.

## For Verifiers
- **Mandatory completeness and truncation check:** Read the draft to its final line before issuing `ACCEPT` to confirm there is no mid-formula truncation, no missing proof of a stated result, and full alignment between summaries, `# CLAIMED RESULTS`, and body proofs. Any truncation of a claimed proof is an automatic `REJECT`. If the harness truncates a draft during cross-verification, explicitly mark the unseen tail as unverified and hand off specific audit items to the per-draft verifier.
- **Audit against the assigned scope and models:** Verify that the draft meets its assigned target(s) and required sub-cases, and that the exact averaging/sampling and algorithmic models proved in the body match what is claimed in the summary.
- **Flag non-mathematical meta-claims:** Reject or require removal/formalization of unformalized claims about what "any argument" can or cannot achieve.
- **Check boundary, endpoint, and real-vs-integer edge cases:** Independently test small values, prime/integer endpoints, and floor vs. real inequalities; reject drafts containing leftover scratchpad text.
- **Audit adapted arguments and constant-factor arithmetic:** Explicitly verify every step that divides by a factor, transfers a counting lemma to a different family (checking weights, twists, and kernel factors), or cites an earlier lemma "mutatis mutandis."
- **Audit effectivity and self-reported `GAP` counts:** Verify that effectivity claims match the cited theorems, and reject drafts whose self-reported `GAP` count contradicts actual missing steps.
- **Produce a salvage ledger on `REJECT`:** Explicitly list which lemmas, citations, and partial theorems are fully verified (with exact one-line fixes where applicable) and ready for reuse in the next round.

---

# 