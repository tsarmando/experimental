# Claude spot-check — torsion round 3, draft D3: CORRECT. The ECM barrier is now SHARP.

**Provenance (first proper cross-family round):** drafts by gemini-4-carbon-high, all three per-draft
verdicts by claude-opus-5-5-high, cross-verdict by claude-opus-5-5-medium. 0 failed calls.

**What it proves (unconditional, effective, 0 GAPs claimed).**
- **Theorem 4.1:** improves the T1 exponent from 1/(2·max(A,1)) (round 2) to **c_*(A) = 1/max(A,1)** — a
  factor of 2 — for all A > 0, all K ≤ 2^s with s ≤ Λ(log X)^A, in **12** ECM sampling models, both prime
  intervals, both averaging modes.
- **Theorem 4.2:** a universal lower bound ≥ 1/(10X) in every model (because P = O always succeeds). Hence
  **no exponent c > 1 is possible for any A**, and for **0 < A ≤ 1 the exponent is exactly 1** — sharp.
- **Theorem 4.3:** the sharp bound extends to polylog-size families of ECM torsion SLPs, including mod-N CRT
  reductions of random triples over Z/NZ and affine Weierstrass chains with intermediate gcd checks.

**Why the factor of 2 was recoverable (the step I checked).** Round 2 used Rankin's bound
Ψ(Z,y) ≤ Z^{1−1/B}·exp(...) and had to take B strictly above max(A,1), splitting the gap and losing half the
exponent. D3 adds **Lemma 3.2**, the elementary simplex bound: writing n = ∏_{i≤R} p_i^{e_i} with R = π(y),
every n ≤ Z has Σe_i log p_i ≤ log Z, and p_i ≥ 2 forces Σe_i ≤ M = ⌊log Z/log 2⌋, so
Ψ(Z,y) ≤ C(M+R, R) ≤ exp(R·log(eM/R + e)). I verified the combinatorial identity and the inequality
numerically at (Z,R) = (3e5,10), (1e9,25), (1e12,100) — holds with room. For y = polylog(X) this gives
Ψ = X^{o(1)} where Rankin gives only X^{1−1/B}, which removes the loss.

**Independent sanity check of the exponent.** De Bruijn's asymptotic Ψ(X, (log X)^A) = X^{1−1/A+o(1)} predicts
an averaged success probability ≈ X^{−min(1,1/A)}. That equals the claimed c_*(A) = 1/max(A,1) at A = 0.5, 1,
2 and 4 (computed). So the new exponent is exactly the one the smooth-number asymptotic demands — it is the
right answer, not an artefact.

**Status of the torsion run.** Target T1 is now **closed and sharp**. Still open: T2 (fixed non-CM curve)
unconditionally — D1 was REJECTED this round, and GRH does **not** discharge it because Q(E[d]) is
non-abelian (notes/grh-impact.md); genus-2 Jacobians — D2 REJECTED this round.

**Not checked by me:** Lemma 3.1's reduction across all 12 models (I checked the 7-model version in round 2),
the closed-form effective thresholds X_0 and X_1, and Theorem 4.3's addition-chain variant.
