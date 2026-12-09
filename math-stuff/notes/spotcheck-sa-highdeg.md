# Claude spot-check — sa-highdeg: the t > Σ artefact IS degenerate. ACCEPTED.

Branch prove/sa-highdeg @ b4a47f2. Claude prover; no second-family check (agy out); §6 is its own pass.
8 GAPs self-listed. Outcome (a) — the artefact is degenerate — which is what I hoped for but did not assume.

## The central observation, which I verified myself
t > Σ is *exactly* the condition that the product f_1·f_{i*} (degree Σ) fits inside the sieved degree window
(degree < t). So for any g with deg g < t − Σ, the element a = f_1·f_{i*}·g is sieveable, and **both norms
vanish identically**, since f_1 | a and f_{i*} | a force Res(a,f_1) = Res(a,f_{i*}) = 0. These elements span a
sublattice Δ of rank exactly t − Σ, and they are *short* (λ_j ≤ 2^Σ e^H).

**I checked this independently** with exact Sylvester determinants at degree vectors (1,2), (1,3) and (2,2),
for t = Σ … Σ+3: in every case the rank is exactly t − Σ and both resultants vanish on every basis vector,
with the t = Σ controls correctly showing no such sublattice. 12 cases, all as claimed. ✓

Consequence: t − Σ of the lattice minima are consumed by vectors that produce *nothing*. By Minkowski's second
theorem the useful minima are pushed up to A_1·e^{(Σ−1)H/Σ} = A_1·e^{Ω(n)}, so cofactors are e^{Ω(n)} and
(N3_r) fails — not enough usable relations. **So Σ/t is a geometric threshold, not an algebraic artefact of
Prop 5.** That also means sa-n4r's GAP (†) was the generic case rather than a technicality.

**Apparent tension with sa-n4r, resolved.** sa-n4r showed the lattice/Minkowski route dies for degree ≥ 2
because the *norm map* is nonlinear. This agent applies Minkowski to the **forcing lattice in coefficient
space** (a genuine lattice in Z^t regardless of the f_i degrees), not to the norm pair. Different object, so
no contradiction. I am satisfied these two results are compatible.

**Empirical corroboration:** 10 instances, f_i-divisible basis vectors = t − Σ in every row; cofactors
1.06n–2.57n; only the t = Σ controls balanced. End-to-end run at (1,2), t = 4: **0 relations, 0 factors.**

**Residual sub-case closed via route (b):** M_r^Q never charges the forced divisor's own smoothness, which is
forced to e^{n−o(n)} when t > Σ. Charging it once at the model's own rate gives
ln Cost ≥ (1/√2 − o(1))√(n ln n) for t > Σ and any r, and ≥ 2·3^{−4/3}·L uniformly for r = 2 — and this charge
is invisible to real special-q, GNFS and Coppersmith MNFS, so it does not weaken the model where it matters.

## Convergence, with the caveat stated
Two agents working from different directions — sa-specialq (chaining/region analysis) and sa-highdeg
(geometric degeneracy) — **independently recommend dropping the κ ≤ Σ/t condition I wrongly committed on
12-05.** That is mutually reinforcing. But both are Claude, so this is not independent-family confirmation;
it goes to Gemini when quota returns on 12-12.
