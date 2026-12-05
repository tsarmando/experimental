# Claude spot-check — sa-n4r: (N4_r) NOT provable by the suggested route. Honest negative result.

Branch prove/sa-n4r @ cd61dc1. Claude prover; no second-family check (agy out). 7 GAPs self-listed.
I asked for permission to report failure, and it reported failure. That is the right outcome here.

**Central claim, verified by me independently.** The pair (N_1(a), N_{i*}(a)) lies in a determinant-N
sublattice of Z² **iff both f_i have degree 1**. Reason: Res(a, f) is a form of degree deg(f) in the
coefficients of a, so it is linear exactly when deg f = 1. I checked this dependency-free via exact Sylvester
determinants: for deg f = 1 the map is additive and homogeneous of degree 1 (a lattice exists); for deg f = 2
and 3 it is neither. So for degree ≥ 2 **there is no lattice for Minkowski to act on** — the suggested route
cannot work, and that is a structural obstruction, not a missing estimate.
The agent also reports the artefact is not size-degenerate (90 parameter sets: û_i ≤ 1, ln A = O(n)).

**It found an error in sa-grh-g3's work, which I had repeated.** g3's Proposition 6 — the t = 3 Minkowski
refutation of the artefact — is **wrong as written**: its count needs λ₁(Λ) > C, which Minkowski's second
theorem does not supply, and the explicit pair f₁ = x − m, f₂ = x − (m+N) gives λ₁ = 1 inside M_r. My
spot-check note notes/spotcheck-sa-grh-g3.md credited that refutation; **that credit is withdrawn.**
Replacement: elementary Theorems 2+3 (dichotomy + proportional degeneracy), which close the degree-1 case for
**all** t — a better result than g3's single t = 3 case.

**What is now closed, and what is not.**
- Closed: degree 1 on both sides, every t.
- Theorem 1 (payment bound) kills the artefact *as g3 wrote it* (its ℓ = 6n + 2e is internally inconsistent),
  but leaves a residual below the model's own η_A slack.
- **Theorem 4 (the significant negative): no "distinct-rows" (N4_r) can ever restore C1/C2.** So the axiom
  approach I proposed is dead, not merely unfinished.
- **Open: t > Σ with a degree ≥ 2 side, and the true special-q / multi-lattice model at every degree.**
  The agent's parenthetical says this "includes classical NFS geometry". **I am not repeating that without
  checking:** classical GNFS sieves linear forms (t = 2) against degrees 1 and d, so t = 2 ≪ Σ = 1 + d and
  classical GNFS sits in the *safe* regime. The claim is defensible for the **special-q** part — real NFS does
  use lattice sieving, and the true special-q model is open at every degree — but not for the t > Σ part.
  Flagged for the next verifier.

**Director decision.** Accept the recommendation: **C1/C2 keep the side condition κ ≤ Σ/t.** The barrier is
therefore a conditional statement about sieves without unbounded-index lattice sieving, and I will state it
that way. STATUS.md updated.
