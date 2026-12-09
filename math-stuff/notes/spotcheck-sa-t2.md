# Claude spot-check — sa-t2: T2 is UNPROVABLE from the available inputs. Strong negative result.

Branch prove/sa-t2 @ 5d11da3. Claude prover; no second-family check (agy out); its own adversarial pass
caught a numerics error before delivery.

**The result (a barrier-to-proof, not a failed attempt).** Theorem 5: for every A > 2 there is a data set
satisfying *all* the constraints every unconditional argument here relies on — the Hasse range, both
Brun–Titchmarsh fibre bounds, and the group/Weil constraints — whose average success probability is exactly
**1**. So no proof of T2 for A > 2 can be assembled from those inputs; it needs genuinely new input. That is a
more useful outcome than another failed attempt.

**The saturation point, which I verified.** A = 2 is where X^{1−1/A}·X^{1/2} = X: the number of attainable
smooth group orders times the per-order fibre bound reaches the total number of primes in [X, 2X]. I computed
the exponent (1−1/A) + 1/2 at A = 1.5, 2.0, 2.5 → 0.833, 1.000, 1.100. Exactly 1 at A = 2. ✓ Equivalently
(their Prop 6) the attainable orders' Hasse windows over-tile [X,2X], which kills **route 1** (my suggested
large sieve over orders) at its root.

**Why my other two routes fail.** Route 2 (unconditional Chebotarev substitutes): reaches only
d ≪ (log X)^{1/12} but needs d ≥ X^η — and notably **Siegel zeros are not the blocker**, so the GRH
announcement would not have helped even if it covered non-abelian fields. Route 3 (hybrid): the bad set is
not sparse, and the averaged theorem is vacuous per curve.

**Positives.** The unconditional exponent on A < 2 improves to 1/max(A,1) − 1/2 (2.5–4.2× the ledger value;
re-derives round-3's C5 independently). The rank-2 part is free for all A. T2 is reduced to a single smooth
group-order count (★), which is now the precise open problem.

**Standing correction maintained:** the fixed-curve case needs RH for *non-abelian* Dedekind zetas, which the
2026 Dirichlet-only announcement does not supply — and per route 2 above, zero-location is not even the
obstruction.
