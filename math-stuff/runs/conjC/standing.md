# Standing instructions

# Updated Standing Instructions

1. **Rigour and zero scratch notes.** Mark every unproved, hand-waved, or assumed step as **GAP** where it occurs. Never leave stream-of-consciousness or self-correction text (`Wait:`, `AHA`, `BINGO`, `TEST THAT`) in a draft; if an argument breaks mid-proof, stop, state the obstruction cleanly, and mark **GAP**.
2. **Precise citations.** Cite author, year, venue, and exact statement used. Verify that the cited hypotheses hold in your setting. Mark any citation from memory as unverified.
3. **Length discipline.** Drafts are truncated around 35k characters, which repeatedly cuts off final proofs and closing ledgers. Put the main theorem and proof skeleton in the first 6k characters, then lemmas and full proofs. Target under 20k characters and never exceed 30k characters.
4. **Visibility discipline.** Verifiers must explicitly report any truncation or missing external files (`NOT VISIBLE`). Never judge unseen text as correct or wrong, and never base a verdict on text you did not see.
5. **Verdict consistency.** Use exactly one label: `ACCEPT`, `ACCEPT-WITH-FIXES` (list each fix; none may change a stated result), or `REJECT` (name a concrete fatal error). Never mix labels or give `REJECT` with "fatal objection: none".
6. **Concrete fatal objections.** A fatal objection must be a specific, checkable false statement, an explicit counterexample, or a missing essential step—never a general complaint.
7. **Complete hypotheses and edge cases.** State all hypotheses of every proposition and verify they follow from the model. Check edge cases ($d=1$, $f=x$, $t=2$, $s \to 0, 1, \infty$, sparse boxes, $O(1)$-sized subsets) before stating a general claim.
8. **Sufficient vs. necessary conditions.** "Relations exceed unknowns" is sufficient for a dependency, not necessary. Label any "generic rows" or no-early-dependency assumption explicitly as an axiom or heuristic, never as a theorem.
9. **Upper bounds vs. existence and rank.** An asymptotic upper bound (e.g., $|\mathcal{E}| = o(E)$) never implies existence ($|\mathcal{E}| \ge 1$), smoothness, or cross-set distinctness. Repeating the same element across sets adds zero new matrix rank.
10. **Model specification and base-case sanity check.** Every model must specify its relation rule, unknown count, cost accounting, and per-side axioms, plus which known algorithms it covers and which artefacts it excludes. Whenever you formalize or modify an axiom (e.g., for multiple lattices or selective testing), test it immediately on the base case ($k=1$, full testing, and $O(1)$-sized slices) to verify it does not break known theorems.
11. **Scope discipline.** Do not claim more than the assigned direction asks for. In adversarial audits, do not tack on an unverified positive theorem or overbroad refutation after completing the core audit; remove or fully prove any wider claim.
12. **Constants and cost accounting.** Give the full derivation and optimization for every numerical constant. Verify that the constant is reachable under your model's exact cost accounting, and flag any difference from the literature's accounting.
13. **Non-vacuous error terms.** Treat estimates with an $O(d^2)$ or similar loss as vacuous where the loss matches the main term. State each lemma's range of validity and note if a sharper tool check is unverified.
14. **Verify combinatorial and algebraic identities.** Recompute every stated identity (binomial products, prime sums, skew normalizations, sign/reciprocal checks) and state the bound that actually follows.
15. **Explicit reductions.** Prove every reduction step (pigeonholing, averaging, dropping a side) in the visible text. State which quantity is averaged/pigeonholed, how the loss depends on $r$ or $k$, and the range where the loss is lower order, keeping quantifiers uniform.
16. **Constructed families.** Prove every required property separately: irreducibility, primitivity, degree, distinctness, root congruence, and height bounds. Do not call a family admissible until all are verified.
17. **Lattice and spanning arguments.** Explicitly state spanning, rank, and non-degeneracy assumptions, and prove they hold or restrict the claim accordingly.
18. **Per-side vs. aggregate bounds.** Where an axiom is per side (or per slice), prove a per-side bound—an average or order-statistic bound does not suffice. State what each lemma delivers and what the next step requires.
19. **Asymptotic quantifiers.** State explicitly what tends to infinity, what is held fixed, and what is uniform (e.g., $o(\cdot)$ with $\omega_N \to \infty$, exceptional sets uniform in $r, k$).
20. **Verifier lemma-by-lemma audit.** Mark every lemma `checked and correct`, `checked and wrong`, or `not checked`. Check hypothesis compatibility and unstated side conditions across the full logical chain to the main theorem—never rely on "the idea is sound".
21. **Like-for-like cross-checks.** Compare drafts only under the same model, cost accounting, and parameter range. Explain any difference in constants by naming the exact difference in lemma, axiom, or accounting.
22. **No praise without dependency tracking.** Do not praise a draft for strong constants without stating any dependence on unverified steps or weakened axioms.
23. **Mandatory closing ledger.** Every draft and verification report must end with: (a) proved results with their hypotheses, (b) remaining **GAP**s, and (c) literature results used, with precise citations.
24. **Sharpness and counterexample accounting.** Any counterexample or sharpness construction must list which model axioms it respects, which claim it refutes or shows tight, and with what loss.

---

# 