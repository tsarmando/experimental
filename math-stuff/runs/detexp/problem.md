# Problem: deterministic integer factoring below N^{1/5}

Known. Deterministic factoring in N^{1/5}·log^{16/5}N/(log log N)^{3/5} (Harvey 2021 arXiv 2010.05450;
Harvey–Hittmeir; order-finding precondition removed in Harvey–Hittmeir 2026 arXiv 2601.11131). Method:
Lehman's lemma — if p ≥ (N/r)^{1/2} there exist a,b with ab ≤ r and
0 ≤ aq + bp − √(4abN) < N^{1/2}/(4r√(ab)) — so aq + bp lies in a known window W_{a,b} of length
L_{ab} ≈ N^{1/2}/(4r√(ab)) starting at c_{a,b} ≈ √(4abN). With α of large order mod N (and
α^{aq+bp} ≡ α^{aN+b} mod p), one baby-step/giant-step search over all windows finds aq+bp; collisions mod
the unknown p are detected by polynomial multipoint evaluation + gcd. Cost ≈ m + r log r +
N^{1/2} log r/(r^{1/2} m) ⇒ N^{1/5}. Harvey's open question: a full square root over Lehman's r = N^{1/3}
range would give N^{1/6}.
Known obstruction (unverified sketch): the b = 1 slice {c_{a,1}: a ∈ [r/2, r]} at r ≈ N^{1/3} is near-Sidon
(O(r) nontrivial additive quadruples; none for r ≤ c N^{1/3}); by Kővári–Sós–Turán any difference cover
G − B of the windows needs max(|G|,|B|) ≥ r^{2/3}, giving a floor ≈ N^{2/11} for BSGS-over-Lehman.

Targets (any one is a result).
E1. A deterministic algorithm with exponent < 1/5 (e.g. structured sets B, G with |B|,|G| = o(r) covering
all Lehman windows; or a different combination with Hittmeir's/Harvey's identities α^{P(p,q)} ≡ α^{P(1,N)}).
E2. A rigorous lower bound: within the BSGS-over-Lehman-windows model (made precise), exponent ≥ 2/11
(or ≥ 1/5), via the Sidon/Kővári–Sós–Turán argument done carefully.
E3. Close the gap between 2/11 and 1/5 in that model.
