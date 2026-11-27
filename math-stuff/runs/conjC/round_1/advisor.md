# Updated Standing Instructions

1. Be fully rigorous. Mark every unproved, hand-waved or assumed step as **GAP** in the text where it occurs. Never leave scratch notes in a draft.
2. Cite results precisely: author, year, venue, and the exact statement used. Check that the hypotheses of the cited result hold in your setting. Do not cite from memory without saying so. If a citation is unverified, mark it as such.
3. **Length discipline.** All four round-1 drafts were truncated at about 28k characters, and the main theorems fell past the cut in several. Put the main theorem and its proof skeleton in the first 6k characters. Then give the lemmas, with the full proofs after them. Aim for under 20k characters in total.
4. Verifiers must say explicitly when a draft is cut off. Mark whatever is not visible as NOT VISIBLE, not as correct and not as an error. A verdict must not rest on text the verifier did not see.
5. **Verdict consistency.** A verdict must follow from the listed objections. Do not give REJECT with "fatal objection: none". Do not give ACCEPT while listing mandatory corrections that change a stated result. Use one of three labels: ACCEPT, ACCEPT-WITH-FIXES (list each fix), or REJECT (name one concrete fatal error). Do not mix these labels.
6. The fatal objection must be a specific, checkable false statement, a counterexample, or a missing essential step. It must not be a general complaint.
7. Every proposition must state all of its hypotheses. Check that the hypotheses are implied by the model, not just convenient. In particular, check which families of subsets, boxes and parameter regimes the model allows (skewed boxes, arbitrary sets of rows, large degree).
8. **Distinguish sufficient from necessary conditions.** "Relations exceed unknowns" is sufficient for a dependency. It is not necessary. State any "generic rows" or no-early-dependency assumption as a labeled axiom or heuristic, never as a theorem.
9. A model must define its relation rule, its unknown count, its cost accounting and its per-side axioms. Say which known algorithms it covers. Say which known artefacts it excludes, and why.
10. Do not claim more than the assigned direction asks for. Remove or substantiate any wider claim, such as "no regime for any r".
11. **Constants.** When a draft states a numerical constant, give the full derivation and the optimisation step. Check whether the constant can be reached in the model. In particular, check whether the cost accounting is the same as in the algorithm that originally produced the constant. Say so if it is not.
12. Treat estimates with an $O(d^2)$ or similar loss as vacuous in regimes where that loss is as large as the main term. State the range of validity of each lemma. Check for sharper tools before accepting such a loss. Mark that check as unverified if it has not been done.
13. **Combinatorial identities.** Verify every stated identity by recomputing it, for example $\prod\binom{D}{k}$ bounds, binomial products and sums over primes. Give the bound that actually follows.
14. Reduction steps need an explicit proof. Examples are pigeonholing to one side or a pair of sides, dropping the minimum-norm side, and averaging over pairs. The step must be present in the visible text. It must keep the quantifiers uniform in $r$.
15. When reducing from $r$ sides to a smaller number, state which quantity is averaged or pigeonholed. State how the loss depends on $r$. State the range of $r$ in which the loss stays lower order.
16. A constructed family must have each claimed property proved. Irreducibility, primitivity, degree and height bounds are all separate claims. Do not claim a family is admissible in the model until all of them are shown.
17. A lattice or spanning argument must state its spanning, rank and non-degeneracy assumptions. Show that they hold, or restrict the result to cases where they do.
18. A per-side lower bound is needed wherever the model's axiom is per side. A bound on an average or an order statistic does not give it. Say which form each lemma delivers and which form the next step needs.
19. Asymptotic claims must say what tends to infinity, what is held fixed and what is uniform. Examples are $o(\cdot)$ with $\omega_N\to\infty$ and exceptional sets uniform in $r$. Check the edge cases ($d=1$, $f=x$, $t=2$) before stating a general proposition.
20. **Verifier duties.** For each lemma, say one of: checked and correct, checked and wrong, or not checked. For the main theorem, check hypothesis compatibility between the lemmas. Do not rely on "the idea is sound".
21. Verifiers must check the logical chain from lemmas to the final statement, not only each lemma separately. Look for gaps in unstated side conditions, such as assumptions on $t$ that are used without being derived.
22. Cross-checks between drafts must compare like with like: same model, same cost accounting, same range of parameters. Differences in constants between drafts must be explained by a named difference in lemma or model.
23. Do not praise a draft for strength of constants unless the dependence on unverified steps has been stated.
24. Every draft ends with a short list: (a) proved results with their hypotheses, (b) GAPs, (c) results used from the literature, with precise citations.
25. If a draft finds a counterexample or a sharpness example, say which of the model's assumptions it respects. State which results it shows to be tight, and with what loss.

# ALLOCATION ADVICE

- **Truncation is the largest process failure.** All four drafts were cut off at about 28k characters. Tell provers the length cap and the required order: statement first, then proof skeleton, then lemmas. If the tooling allows, raise the limit. Otherwise split the work into smaller pieces, each with one theorem.
- **Verdict labels were unreliable.** There was REJECT with "no fatal objection", and then ACCEPT from the cross-verifier on the same drafts. Use the three-label scheme. Have the cross-verifier reconcile its verdict with the per-draft verifier's fatal objection when they differ.
- **Recurring open items to assign explicitly in round 2.** Give each to a single prover, as a short self-contained task:
  1. State the model's per-side norm axiom precisely for arbitrary subsets and skewed boxes, and label the no-early-dependency condition as an axiom.
  2. Prove, in full, the reduction from many sides to one side or a pair of sides, and check its uniformity in $r$.
  3. Check whether the stated stretch constant is attainable under the model's cost accounting for linear algebra.
  4. Repair the specific errors found: the $\prod\binom{D}{k}$ bound, irreducibility of the constructed family, the spanning hypothesis, the assumption on $t$ in the exceptional-set lemma, and the case $f=x$ in the order-statistic bound.
  5. Investigate whether a sharper volume bound than the $O(d^2)$ loss exists (the verifier suggested a reference, which is unverified). Require the exact citation and statement.
- **Use of verifiers.** Send each repaired draft to a verifier that is told which parts are new and which were already checked. The verifiers should not redo lemmas already marked correct, unless a hypothesis changed. Spend the saved effort on the chain of reductions and on the side conditions.
- **Citation checking.** Citations in round 1 were mostly confirmed. Keep one spot-check per draft, focused on the statement used and its hypotheses, not on existence.
- **Scope control.** Where a draft goes beyond its direction, ask the prover to cut it back to the assigned claim, or to give a separate proof.