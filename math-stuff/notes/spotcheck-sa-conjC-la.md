# Claude spot-check — sa-conjC-la (linear-algebra cost in M_r): CORRECT, and it validates the fixed model

Branch prove/sa-conjC-la @ 6c07fcf. Claude prover; no independent-family check available (agy quota out).

**The headline, verified numerically by me.** Charging linear algebra as U^ω with U = Σ_i π(B_i) and ω = 2,
the round-2 in-model construction rises from c_* = (3125/486)^{1/3} = 1.859536 to exactly
  ((92 + 26√13)/27)^{1/3} = 1.9018836,
which **is Coppersmith's published MNFS constant 1.9019** (agrees to all 4 published decimals; I recomputed
the radical). Strictly below for ω < 2, above for ω > 2 ⇒ **ω = 2 is the unique faithful exponent.** An
exact match to an independently known constant is strong evidence the extended model is now faithful —
this is the test I asked for, and it passed.

**The lower bound does NOT improve.** c_LB = (16α²/9)^{1/3} for ω ∈ [1,2]: still (8/9)^{1/3} = 0.96150
(all N) and (16/9)^{1/3} = 1.21141 (non-exceptional), for every ω ≤ 2 including the realistic ω = 2. Reason
(accepted): at the lower bound's extremal parameters π(B)² ≍ E already, so a U² charge is free. Only ω = 3
would raise them (1.04004 / 1.31037) — recomputed, matches.

**Net:** the stretch goal is now *exactly calibrated rather than refuted*. Inside the faithful model the truth
sits in [1.21141, 1.9018836], with the upper end pinned to the real algorithm. Closing that gap is the open
problem. **α = 1/3 is unaffected** (monotonicity, their Lemma LA-0) — Wall II's actual claim is about the
exponent, not the constant.

**It corrected my prompt, and it is right.** I had written that ω ≈ 1 + o(1) is block Lanczos/Wiedemann and
ω = 2 dense. Correct: **ω = 2 is sparse block Lanczos/Wiedemann** (Θ(U²w) with row weight w, ln w = o(L)),
ω = 3 is dense Gaussian elimination, and ω ≈ 1 is merely the cost of reading the matrix. My framing of the
realistic case was wrong; the agent's is right, and the ω = 2 result is therefore the relevant one.

**Not checked by me:** the derivation of the closed form's parameters (β₀ = c/2, β₁ = (√13−1)c/6,
γ = (4−√13)c/6), Theorem LA-1's ω ≥ 2 branch, Lemma LA-0's monotonicity argument. **Attribution VERIFIED 2026-12-20** (paths/lit-sieve): the closed form (1/3)(92+26√13)^{1/3} = 1.901884 is in
print in LNM 1554 — Buhler–Lenstra–Pomerance p.52 and Lenstra–Lenstra–Manasse–Pollard p.41. So this is a
**calibration against a published constant, not a rediscovery**, which is the stronger reading for our purpose:
it means the extended model reproduces a known value rather than inventing one.
