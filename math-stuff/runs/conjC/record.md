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
verdict: REJECT; cross: REJECT
fatal objection: **

In the proof of Lemma 3(a), the draft says: "if $\tilde\ell_E=t\tilde A\ge n^{1/2}$, then $\ell_E\ge\tfrac12\tilde\ell_E$". Lemma 3(b) likewise asserts "Note $\tilde\ell_E<4L$" and uses it in its fourth bullet. Both statements are false in the model as now defined. They held only under the hypothesis $c_0(2A)^t\le E$, which this draft was told to delete.

- **Counterexample:** take $t=2$, $A=e^{n}$, $s=1$, and let $\mathcal S$ be a single element of the box. Then $E=1$ is allowed, (N1$_r$) holds trivially, $\ell_E=0$, and $\tilde\ell_E\approx2n$.
- **Consequence:** Lemma 3(a) and 3(b), as 
draft: round_2/D1.draft.md

## [round 2] D2: Close the gap between the lower bound and Coppersmith's MNFS constant 1.9019 inside M_r: either prove a lower bound c >= 1.9019 - eps for non-exceptional N, or exhibit an explicit algorithm in M_r (pa
verdict: ACCEPT; cross: ACCEPT
fatal objection: ** none. I looked specifically for a false step on the path to Theorem 1 and found none:

- **Optimisation.** I recomputed it.
  - The binding constraint is $\tfrac92 z^2(c-z)^3\ge c^2$, maximised at $z=\tfrac25c$, which gives $c^3\ge 3125/486$ and $c_*\approx1.85954$.
  - The parameter values check numerically: $\delta_*=(12/5)^{1/3}=\tfrac{18}{25}c_*\approx1.3389$, $\beta_0=\tfrac35c_*\approx1.1157$, $\tfrac1{3\delta_*\beta_0}=\tfrac3{25}c_*\approx0.2231$, $\mu_1\approx1.9917$, $\beta_1=\mu_1/(3z)=\tfrac{12}{25}c_*\approx0.8926$.
  - Under the $\lambda$-scaling, $1/(3\delta\beta_0)=\lambda^{
draft: round_2/D2.draft.md

## [round 2] D3: Robustness: extend Theorem C1 to sieved sets that are not boxes (arbitrary sets of small-height polynomials), replacing the box assumption in (N1_r) by a lattice-point / Mahler-measure counting argume
verdict: ACCEPT; cross: ACCEPT
fatal objection: none

I checked these steps line by line and found no false statement in the chain to Theorem C1-set:

- Lemma 1 → Lemmas 2–5 → Lemma 6 → small/large split → (ND) → optimisation.

## SERIOUS

**1. The comparison with Theorem A is explained wrongly.** The draft says its constant is below (32/9)^{1/3} "since an arbitrary 𝒮 may consist only of the smallest-norm elements of a box". This is unsubstantiated, and the draft's own lemmas suggest it is false.

- Corollary 5′ gives, for all but E/ω + 2Π elements, ln|N_iN_j| ≥ (D/2)(ln E − ln(768ωΠ)) + n/(D−1).
- That is the same shape as box-(N1) at t = 
draft: round_2/D3.draft.md

## [round 4] D1: ADVERSARIAL AUDIT, not a new proof. Verify or refute paths/sa-specialq/REPORT.md Lemma SQ-1 (an unbounded chain of special-q lattices collapses to one application of Lemma 5(2) with E the total enumer
verdict: REJECT; cross: REJECT
fatal objection: 1. **False and unsubstantiated claim that `Theorem SQ-1` is false (Lines 11–21, 265, 267–270; violating Standing Instructions 5, 8, 10, 21).** D1 marks `Theorem SQ-1` "checked and wrong" and asserts: *"Both **Lemma SQ-1** and **Theorem SQ-1** (as stated in Briefing §1) are **false** under any consistent formalization of $\mathcal{M}_r$ special-$q$ chains"* (Line 11), claiming in Lines 13–14 and 269 that per-lattice `(N1)` exception sets $|\mathcal{E}_j| = o(E_j)$ accumulate across $k$ lattices, *"supplying $> \sum_i \pi(B_i)$ relations at quasi-polynomial total enumeration $E = \exp((\ln n)^2 
draft: round_4/D1.draft.md

## [round 4] D2: ADVERSARIAL AUDIT, not a new proof. Verify or refute paths/sa-highdeg/REPORT.md: the claim that sieving degree t > Sigma is degenerate because a = f_1*f_{i*}*g is sieveable with BOTH norms vanishing i
verdict: REJECT; cross: REJECT
fatal objection: 1. **False stated theorem in Theorem 2(2) (mandatory constant change from $1$ to $1/\sqrt{2}$ under D2's own axioms) paired with ~6.5k characters of raw scratch notes in Section 3 (Standing Instructions 1, 5, 6, 11).**
   - In Section 1, Theorem 2(2) explicitly claims that for $t > \Sigma_{\max}$ and $\Sigma_{\max} \le \sqrt{2n/\ln n}$, as $N \to \infty$ *"uniformly in $r = r(N)$, $t$, $s > 0$, selective testing $T(a) \subseteq V$, and arbitrary $B_i \ge 2$, $\ln\mathrm{Cost} \ge (1 - o(1))\sqrt{n\ln n}$."*
   - Under D2's own stated axioms $(\text{N1}_r)$–$(\text{N3}_r)$ in Section 1, this st
draft: round_4/D2.draft.md

## [round 4] D3: Settle the one remaining open case in the special-q analysis: fully non-uniform chains, where the number of lattices k is of the same order as the total enumerated count E (so each lattice contributes
verdict: REJECT; cross: REJECT
fatal objection: - **Missing essential steps (complete generation failure of Draft D3).** Line-by-line inspection of `# DRAFT D3` shows that its entire visible text consists of the single failure token `AGY_FAILED`. No mathematical content was produced—any intended model specification, main theorem, proof skeleton, lemmas, or parameter regime is completely absent (**NOT VISIBLE**). Consequently, the visible submission omits every essential step required by the assigned direction: it neither states nor proves preservation of the barrier constants in the fully non-uniform special-$q$ chain regime ($k = \Theta(E)
draft: round_4/D3.draft.md
