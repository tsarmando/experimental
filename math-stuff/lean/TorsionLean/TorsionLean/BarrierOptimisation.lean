import Mathlib

/-!
# The optimisation core of Lemma 5(2) of draft D3, with absorption built in

This is the *clean algebraic inequality* form offered by the brief (no `o(1)` bookkeeping): all the
`(1 - o(1))` factors of the informal proof are replaced by one explicit slack parameter `eps`, and
the conclusion is stated as the cubed inequality
`e^3 ≥ (16 α²/9)(1-eps)^6 · n · (log n)^2`,
which is equivalent to `e ≥ ((16α²/9)(1-eps)^6)^{1/3} n^{1/3}(log n)^{2/3}` and specialises at
`eps = 0` to the informal `e ≥ (16α²/9)^{1/3} n^{1/3}(log n)^{2/3}`.

`L` plays the role of `log n`.  The three inputs are exactly the informal ones:
* `hu`    : `u ≥ α √(e n) / β`              (from `S ≥ α √(e n)` and `u = S/β`)
* `hlogu` : `log u ≥ (1-eps) L / 3`          (the "`log u - (C₂+2) ≥ (1-o(1)) (log n)/3`" step)
* `he`    : `e ≥ (1-eps)(β + u log u)`       (from `(N2_r)` + Lemma 5(1), after absorption)

`absorption_bridge` derives `he` from the absorbed chain of Prop 3 of
`notes/spotcheck-sa-grh-g3.md`, and `barrier_cube_bound_absorbed` is the composition.
-/

open Real

/-- **Optimisation core (AM-GM) of Lemma 5(2).** -/
theorem barrier_cube_bound
    (e beta u n L alpha eps : ℝ)
    (hepos : 0 < e) (hbpos : 0 < beta) (hnpos : 0 < n) (hLpos : 0 < L)
    (halpha : 0 < alpha) (heps1 : eps ≤ 1)
    (hu : alpha * Real.sqrt (e * n) / beta ≤ u)
    (hlogu : (1 - eps) * L / 3 ≤ Real.log u)
    (he : (1 - eps) * (beta + u * Real.log u) ≤ e) :
    16 * alpha ^ 2 / 9 * (1 - eps) ^ 6 * n * L ^ 2 ≤ e ^ 3 := by
  have hq : (0 : ℝ) ≤ 1 - eps := by linarith
  set s : ℝ := Real.sqrt (e * n) with hsdef
  have hspos : 0 < s := Real.sqrt_pos.mpr (by positivity)
  have hs2 : s ^ 2 = e * n := Real.sq_sqrt (by positivity)
  -- the AM-GM quantity
  set K : ℝ := alpha * (1 - eps) * L * s / 3 with hKdef
  have hK0 : 0 ≤ K := by positivity
  have hupos : 0 < u := lt_of_lt_of_le (by positivity) hu
  have hlogu0 : 0 ≤ Real.log u := le_trans (by positivity) hlogu
  -- Step 1: `K / beta ≤ u * log u`
  have hKb : K / beta ≤ u * Real.log u := by
    have hsplit : K / beta = alpha * s / beta * ((1 - eps) * L / 3) := by
      rw [hKdef]; field_simp
    rw [hsplit]
    exact mul_le_mul hu hlogu (by positivity) hupos.le
  -- Step 2: AM-GM `beta + K / beta ≥ 2 √K`
  have hamgm : 2 * Real.sqrt K ≤ beta + K / beta := by
    have hsq : Real.sqrt K * Real.sqrt K = K := Real.mul_self_sqrt hK0
    have hmul : (beta + K / beta) * beta = beta ^ 2 + K := by field_simp
    have key : 2 * Real.sqrt K * beta ≤ (beta + K / beta) * beta := by
      rw [hmul]; nlinarith [sq_nonneg (beta - Real.sqrt K), hsq]
    exact le_of_mul_le_mul_right key hbpos
  -- Step 3: `e ≥ 2 (1-eps) √K`
  have h3 : 2 * (1 - eps) * Real.sqrt K ≤ e := by
    have h3a : (1 - eps) * (beta + K / beta) ≤ (1 - eps) * (beta + u * Real.log u) :=
      mul_le_mul_of_nonneg_left (by linarith) hq
    have h3b : (1 - eps) * (2 * Real.sqrt K) ≤ (1 - eps) * (beta + K / beta) :=
      mul_le_mul_of_nonneg_left hamgm hq
    nlinarith [h3a, h3b, he]
  -- Step 4: square once
  have h4 : 4 * alpha * (1 - eps) ^ 3 * L / 3 * s ≤ e ^ 2 := by
    have hnn : (0 : ℝ) ≤ 2 * (1 - eps) * Real.sqrt K := by positivity
    have hsq : (2 * (1 - eps) * Real.sqrt K) ^ 2 ≤ e ^ 2 := by
      exact pow_le_pow_left₀ hnn h3 2
    have hexp : (2 * (1 - eps) * Real.sqrt K) ^ 2 = 4 * (1 - eps) ^ 2 * K := by
      rw [mul_pow, mul_pow, Real.sq_sqrt hK0]; ring
    rw [hexp, hKdef] at hsq
    nlinarith [hsq]
  -- Step 5: square again and cancel one factor of `e`
  have h5 : (4 * alpha * (1 - eps) ^ 3 * L / 3) ^ 2 * (e * n) ≤ e ^ 4 := by
    have hnn : (0 : ℝ) ≤ 4 * alpha * (1 - eps) ^ 3 * L / 3 * s := by positivity
    have hsq : (4 * alpha * (1 - eps) ^ 3 * L / 3 * s) ^ 2 ≤ (e ^ 2) ^ 2 :=
      pow_le_pow_left₀ hnn h4 2
    have hexp : (4 * alpha * (1 - eps) ^ 3 * L / 3 * s) ^ 2
        = (4 * alpha * (1 - eps) ^ 3 * L / 3) ^ 2 * (e * n) := by
      rw [mul_pow, hs2]
    nlinarith [hsq, hexp]
  refine le_of_mul_le_mul_right ?_ hepos
  nlinarith [h5]

/-- **Absorption bridge (Prop 3 of `notes/spotcheck-sa-grh-g3.md`).**  The absorbed chain
`e > log P + u (log u - C - 2 - G/u) - C` implies the hypothesis `he` of `barrier_cube_bound`
with `eps = 3 δ`, provided the losses `(C+2)u`, `G` and `C` are each at most `δ · u log u` and
`log P ≥ (1-δ) β`. -/
theorem absorption_bridge
    (e beta logP u C G delta : ℝ)
    (hupos : 0 < u) (hbeta : 0 ≤ beta) (hdelta : 0 ≤ delta)
    (hlogP : (1 - delta) * beta ≤ logP)
    (hG : G ≤ delta * (u * Real.log u))
    (hCu : (C + 2) * u ≤ delta * (u * Real.log u))
    (hC : C ≤ delta * (u * Real.log u))
    (he : logP + u * (Real.log u - C - 2 - G / u) - C ≤ e) :
    (1 - 3 * delta) * (beta + u * Real.log u) ≤ e := by
  have hexp : u * (Real.log u - C - 2 - G / u)
      = u * Real.log u - (C + 2) * u - G := by
    field_simp; ring
  rw [hexp] at he
  nlinarith [mul_nonneg hdelta hbeta, he, hlogP, hG, hCu, hC]

/-- The composition: the absorbed `(N2_r)` chain plus the two size inputs give the cubed
`L[1/3]` lower bound with constant `(16 α²/9)(1 - 3δ)^6`. -/
theorem barrier_cube_bound_absorbed
    (e beta logP u n L alpha C G delta : ℝ)
    (hepos : 0 < e) (hbpos : 0 < beta) (hnpos : 0 < n) (hLpos : 0 < L)
    (halpha : 0 < alpha) (hdelta0 : 0 ≤ delta) (hdelta1 : 3 * delta ≤ 1)
    (hu : alpha * Real.sqrt (e * n) / beta ≤ u)
    (hlogu : (1 - 3 * delta) * L / 3 ≤ Real.log u)
    (hlogP : (1 - delta) * beta ≤ logP)
    (hG : G ≤ delta * (u * Real.log u))
    (hCu : (C + 2) * u ≤ delta * (u * Real.log u))
    (hC : C ≤ delta * (u * Real.log u))
    (he : logP + u * (Real.log u - C - 2 - G / u) - C ≤ e) :
    16 * alpha ^ 2 / 9 * (1 - 3 * delta) ^ 6 * n * L ^ 2 ≤ e ^ 3 := by
  have hupos : 0 < u := lt_of_lt_of_le (by positivity) hu
  have hlogu0 : 0 ≤ Real.log u := le_trans (by positivity) hlogu
  exact barrier_cube_bound e beta u n L alpha (3 * delta) hepos hbpos hnpos hLpos halpha
    hdelta1 hu hlogu
    (absorption_bridge e beta logP u C G delta hupos hbpos.le hdelta0 hlogP hG hCu hC he)

#print axioms barrier_cube_bound
#print axioms absorption_bridge
#print axioms barrier_cube_bound_absorbed

/-!
## Non-vacuity check

A Lean proof of a statement with contradictory hypotheses is worthless, so we exhibit an explicit
instantiation satisfying every hypothesis of `barrier_cube_bound`
(`e = 100, β = 10, u = exp 1, n = L = α = 1, eps = 0`).
-/
example : ∃ e beta u n L alpha eps : ℝ,
    0 < e ∧ 0 < beta ∧ 0 < n ∧ 0 < L ∧ 0 < alpha ∧ eps ≤ 1 ∧
    alpha * Real.sqrt (e * n) / beta ≤ u ∧
    (1 - eps) * L / 3 ≤ Real.log u ∧
    (1 - eps) * (beta + u * Real.log u) ≤ e := by
  refine ⟨100, 10, Real.exp 1, 1, 1, 1, 0, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num, ?_, ?_, ?_⟩
  · have hs : Real.sqrt ((100 : ℝ) * 1) = 10 := by
      rw [mul_one, show (100 : ℝ) = 10 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
    rw [hs]
    have := Real.exp_one_gt_d9
    norm_num
  · rw [Real.log_exp]; norm_num
  · rw [Real.log_exp]
    have := Real.exp_one_lt_d9
    norm_num
    linarith
