# Claude spot-check — conjC round 1, draft D3 (Theorem C1)

Checked: model M_r (N1_r per-side norm size, N2_r per-subset Dickman bound, N3_r relations > Σπ(B_i),
cost ≥ E + tests), Lemma 4(1) (pairwise S_i + S_j ≥ (√2 − o(1))√(en) via the pairwise resultant/Mahler
bound h_i + h_j ≥ n/Σ − ln Σ and AM-GM with (t−1)L ≥ e/2), Lemma 5 (single-side Dickman optimisation,
e ≥ (16α²/9)^{1/3} n^{1/3}(ln n)^{2/3} when S ≥ α√(en)), and the proof of C1 (sort sides by S_i; relations
per element ≤ Σ_{i≥2} Y_i(a); pigeonhole gives a side i* ≥ 2 with > π(B_{i*}) smooth norms;
S_{i*} ≥ (S_1 + S_{i*})/2 ≥ √(en/2); α = 1/√2 ⇒ (8/9)^{1/3} ≈ 0.96). **Correct within the model.**

Result: **Conjecture C holds in M_r with c = (8/9)^{1/3}** for every N and any r = r(N) (conditional on the
model's N2 heuristic, as designed). Consistent with MNFS 1.902 (lower bound below the best algorithm).
Weak points: only single-side smoothness is used (constant loses vs. joint J = {1, i*}); Lemma 2(2)'s
ln Σ correction (Mahler discriminant bound) not re-derived by me; verifier's two SERIOUS items are fixable
(unused hypothesis c0(2A)^t ≤ E; unproved Remark 4.2 side claims). C2 ((16/9)^{1/3} off an exceptional set,
t = o(n^{1/6})) not checked.
