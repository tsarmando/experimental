# Record of attempts

(empty)

## [round 1] D1: Make model M_r precise (relation rule, unknown count, cost accounting, (N1)/(N2) per side) so that it covers Coppersmith's MNFS and excludes the known L[1/4]-shaped artefacts, then prove Theorem C for
verdict: REJECT; cross: REJECT
fatal objection: n/a
draft: round_1/D1.draft.md

## [round 1] D2: Prove the r-ring generalisation of Lemmas 1-2: a lattice-point / height lower bound for r distinct irreducible polynomials of degrees d_i sharing a root m mod N (polynomials of degree <= d with root m
verdict: REJECT; cross: REJECT
fatal objection: None. (All core mathematical ideas in the draft are sound and repairable in a few lines, and every citation is genuine and accurate.)
draft: round_1/D2.draft.md

## [round 1] D3: Prove Theorem C for arbitrary r = r(N) (r may grow), charging sum of pi(B_i) unknowns and k tests for an element tested on k sides, with an explicit c > 0.
verdict: REJECT; cross: REJECT
fatal objection: - None. All core proofs in Sections 1–3 (Proposition 1, Lemmas 1–5, and Theorems C1–C2 within the model as written) and all five bibliographic citations (Hadamard 1893; Mahler 1962; Rosser & Schoenfeld 1962, Corollary 1; Mahler 1964, Theorem 1; Coppersmith 1993) are mathematically correct and verified.
draft: round_1/D3.draft.md

## [round 1] D4: Search for a counterexample: a parameter regime genuinely allowed by an honest M_r (respecting the lattice/height constraints on r polynomials sharing a root mod N) that reaches ln cost = o(n^{1/3}(ln
verdict: REJECT; cross: REJECT
fatal objection: 1. **Proposition 2 is false as stated, contains unedited scratch notes, and leaves an unclosed extreme-skew gap between the geometric box model and axiom (N1$_r$).**
   - *Counterexamples to the stated Proposition 2:* Proposition 2 assumes only that $\mathcal{B}$ is a non-degenerate box as in §1 ($\min(X_0, X_{t-1}) \ge 1$, where $X_j = A s^{j-(t-1)/2}$) with $A/d \to \infty$ and $\omega_N \to \infty$, $\omega_N = o(\ln A)$, and claims all but $O(E/\omega_N) = o(E)$ elements satisfy $N(a) \ne 0$ and $\ln|N(a)| \ge d\ln A + (t-1)h - \omega_N d$.
     - For $d = 1$, $f(x) = x$, $t = 2$, $A = M \
draft: round_1/D4.draft.md

## [round 2] D1: Repair round-1 draft D3 (runs/conjC/round_1/D3.draft.md, Theorems C1/C2): delete the unused hypothesis c0(2A)^t <= E, prove or remove Remark 4.2, and improve the all-N constant beyond (8/9)^{1/3} by u
verdict: ?; cross: REJECT
fatal objection: n/a
draft: round_2/D1.draft.md

## [round 2] D2: Close the gap between the lower bound and Coppersmith's MNFS constant 1.9019 inside M_r: either prove a lower bound c >= 1.9019 - eps for non-exceptional N, or exhibit an explicit algorithm in M_r (pa
verdict: ?; cross: REJECT
fatal objection: n/a
draft: round_2/D2.draft.md

## [round 2] D3: Robustness: extend Theorem C1 to sieved sets that are not boxes (arbitrary sets of small-height polynomials), replacing the box assumption in (N1_r) by a lattice-point / Mahler-measure counting argume
verdict: ?; cross: REJECT
fatal objection: n/a
draft: round_2/D3.draft.md
