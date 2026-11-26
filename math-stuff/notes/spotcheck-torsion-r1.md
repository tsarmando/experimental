# Claude spot-check — torsion round 1, draft D2 (Theorem 1, unconditional)

Checked: Lemma 1 (S-unit compression to Ψ(Z, y) with y ≈ s, then Rankin), Lemma 3(1) (#E(F_p) = n forces p
into a Hasse interval of length ≈ 4√(2X); Montgomery–Vaughan Brun–Titchmarsh), Theorem 1 (split
m(p) ≤ X^{1−δ} vs. #E = m·c with m ∈ S(S), c < 3X^δ; count ≤ X^{1−1/Ã+δ+o(1)} orders × 28X^{1/2}/log X
primes each; exponent 1/2 − 1/Ã + δ = −δ). **Correct.**

Statement: for any fixed E/Q and any torsion SLP with K ≤ 2^{(log X)^A}, A < 2, the success chance averaged
over p ∈ [X, 2X] is ≤ X^{−(2−Ã)/(5Ã)}, Ã = max(A, 5/4). Elementary; likely folklore-adjacent (cf. the
G_m argument), but clean. The A < 2 limit is the √X Brun–Titchmarsh loss per group order.
Not checked: Theorem 2 (GRH, all A: Lemma 5 point-stabilizer bound via effective Chebotarev in Q(E[d])),
Corollary 2 (x-only/twist version). Cross-verifier "truncated" rejection was a harness bug (fixed).
