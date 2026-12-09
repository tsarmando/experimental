import Mathlib

/-!
# Lemma 5(1) of draft D3 (abstract form) and the absorption chain of Prop 3

`ρ` is Dickman's function.  Lemma 5(1) has two halves:

* (a) `ρ u ≤ 1 / ⌊u⌋!` — this is the part that needs the defining ODE
  (`ρ = 1` on `[0,1]`, `u ρ'(u) = -ρ(u-1)`), i.e. the integral equation
  `u ρ(u) = ∫_{u-1}^u ρ`.  It is NOT formalized here; it is taken as an explicit hypothesis,
  exactly as the brief permits, and exactly in the form the main proof consumes.
* (b) `log (1/ρ u) > u log u - 2 u` for `u ≥ 2`.  This is proved below from (a).

The second theorem is the step of Lemma 5(2) (in the absorbed form of
`notes/spotcheck-sa-grh-g3.md`, Prop 3) that turns the `(N2_r)` singleton-`J` axiom, weakened by an
extra gain `exp G`, into the lower bound on `e = log E`:
`e > log π(B) + u (log u - C - 2 - G/u) - C`.
-/

open Real

/-- `log (k !) ≥ k log k - k` for `k ≥ 1` (a weak corollary of Mathlib's Stirling lower bound;
the informal proof uses the cruder `e^k > k^k / k!`). -/
theorem log_factorial_ge (k : ℕ) (hk : 1 ≤ k) :
    (k : ℝ) * Real.log k - k ≤ Real.log (Nat.factorial k) := by
  have h := Stirling.le_log_factorial_stirling (n := k) (by omega)
  have h1 : (0 : ℝ) ≤ Real.log k := Real.log_nonneg (by exact_mod_cast hk)
  have h2 : (0 : ℝ) ≤ Real.log (2 * Real.pi) := by
    apply Real.log_nonneg
    nlinarith [Real.pi_gt_three]
  linarith

/-- **Lemma 5(1)(b), abstract form.**  If `ρ u > 0` and `ρ u ≤ 1 / ⌊u⌋!`, then for `u ≥ 2`
`log (1 / ρ u) > u log u - 2 u`. -/
theorem dickman_log_lower (ρ : ℝ → ℝ) (u : ℝ) (hu : 2 ≤ u)
    (hρpos : 0 < ρ u)
    (hρ : ρ u ≤ 1 / (Nat.factorial ⌊u⌋₊ : ℝ)) :
    u * Real.log u - 2 * u < Real.log (1 / ρ u) := by
  have hu0 : (0 : ℝ) < u := by linarith
  set k : ℕ := ⌊u⌋₊ with hkdef
  have hk2 : 2 ≤ k := Nat.le_floor (by exact_mod_cast hu)
  have hK2 : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk2
  have hKpos : (0 : ℝ) < (k : ℝ) := by linarith
  have hkle : (k : ℝ) ≤ u := Nat.floor_le hu0.le
  have hklt : u < (k : ℝ) + 1 := Nat.lt_floor_add_one u
  have hfacpos : (0 : ℝ) < (Nat.factorial k : ℝ) := by
    exact_mod_cast Nat.factorial_pos k
  -- Step 1: `log (1/ρ u) ≥ log (k !)`
  have step1 : Real.log (Nat.factorial k : ℝ) ≤ Real.log (1 / ρ u) := by
    have hmono : Real.log (ρ u) ≤ Real.log (1 / (Nat.factorial k : ℝ)) :=
      Real.log_le_log hρpos hρ
    rw [one_div, Real.log_inv] at hmono
    rw [one_div, Real.log_inv]
    linarith
  -- Step 2: `log (k !) ≥ k log k - k`
  have step2 : (k : ℝ) * Real.log k - (k : ℝ) ≤ Real.log (Nat.factorial k : ℝ) :=
    log_factorial_ge k (by omega)
  -- auxiliary logarithm estimates
  have hkinv : (k : ℝ) * (1 / (k : ℝ)) = 1 := by field_simp
  have hkinvle : 1 / (k : ℝ) ≤ 1 / 2 := by
    rw [div_le_div_iff₀ hKpos (by norm_num)]; linarith
  have hlogk : Real.log k ≤ (k : ℝ) - 1 := Real.log_le_sub_one_of_pos hKpos
  have hlogk1 : Real.log ((k : ℝ) + 1) ≤ Real.log k + 1 / (k : ℝ) := by
    have h := Real.log_le_sub_one_of_pos (x := ((k : ℝ) + 1) / (k : ℝ)) (by positivity)
    rw [Real.log_div (by positivity) hKpos.ne'] at h
    have he : ((k : ℝ) + 1) / (k : ℝ) - 1 = 1 / (k : ℝ) := by
      field_simp; ring
    rw [he] at h
    linarith
  have hlogu_le : Real.log u ≤ Real.log k + 1 / (k : ℝ) :=
    le_trans (Real.log_le_log hu0 hklt.le) hlogk1
  -- Step 3: `u log u - 2 u < k log k - k`
  have step3 : u * Real.log u - 2 * u < (k : ℝ) * Real.log k - (k : ℝ) := by
    rcases le_or_gt (Real.log u) 2 with hc | hc
    · -- `log u ≤ 2`: use `u ≥ k` with a nonpositive factor
      have t1 : (u - (k : ℝ)) * (Real.log u - 2) ≤ 0 :=
        mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith)
      have t2 : (k : ℝ) * Real.log u ≤ (k : ℝ) * Real.log k + 1 := by
        nlinarith [hlogu_le, hKpos]
      nlinarith [t1, t2]
    · -- `log u > 2`: use `u ≤ k + 1` with a positive factor
      have t1 : ((k : ℝ) + 1 - u) * (Real.log u - 2) ≥ 0 :=
        mul_nonneg (by linarith) (by linarith)
      have t2 : ((k : ℝ) + 1) * Real.log u
          ≤ (k : ℝ) * Real.log k + Real.log k + 1 + 1 / (k : ℝ) := by
        nlinarith [hlogu_le, hKpos]
      nlinarith [t1, t2, hlogk, hkinvle]
  linarith

/-- **Prop 3 of `spotcheck-sa-grh-g3.md` (absorption chain).**  The `(N2_r)` axiom for a singleton
`J = {i*}`, weakened by an arbitrary extra gain `exp G`, reads `π < E * ρ u * exp (C*(u+1) + G)`.
Together with Lemma 5(1) this gives
`e = log E > log P + u * (log u - C - 2 - G/u) - C`, where `P = π(B)`.
`G = 0` recovers the original Lemma 5(2) chain. -/
theorem smoothness_axiom_to_log_bound
    (ρ : ℝ → ℝ) (u E P C G : ℝ)
    (hu : 2 ≤ u) (hEpos : 0 < E) (hPpos : 0 < P)
    (hρpos : 0 < ρ u) (hρ : ρ u ≤ 1 / (Nat.factorial ⌊u⌋₊ : ℝ))
    (haxiom : P < E * ρ u * Real.exp (C * (u + 1) + G)) :
    Real.log P + u * (Real.log u - C - 2 - G / u) - C < Real.log E := by
  have hu0 : (0 : ℝ) < u := by linarith
  have hdick := dickman_log_lower ρ u hu hρpos hρ
  rw [one_div, Real.log_inv] at hdick
  -- take logs in the axiom
  have hrhs : (0 : ℝ) < E * ρ u * Real.exp (C * (u + 1) + G) := by positivity
  have hlog : Real.log P < Real.log (E * ρ u * Real.exp (C * (u + 1) + G)) :=
    Real.log_lt_log hPpos haxiom
  rw [Real.log_mul (by positivity) (Real.exp_ne_zero _), Real.log_mul hEpos.ne' hρpos.ne',
    Real.log_exp] at hlog
  -- `u * (G / u) = G`
  have hGu : u * (G / u) = G := by field_simp
  have hexp : u * (Real.log u - C - 2 - G / u)
      = u * Real.log u - 2 * u - C * u - G := by
    field_simp
    ring
  rw [hexp]
  linarith

/-!
## Lemma 5(1)(a): `ρ u ≤ 1 / k!` for `u ≥ k`, from the Dickman integral equation

The defining ODE `ρ = 1` on `[0,1]`, `u ρ'(u) = -ρ(u-1)` is equivalent (as the informal proof of
Lemma 5(1) notes) to the integral equation `u ρ(u) = ∫_{u-1}^u ρ` for `u ≥ 1`, which is the form
taken as a hypothesis below, together with local integrability and the standard bound `ρ ≤ 1`
(the informal proof asserts the latter parenthetically; it is *not* derived here).
-/

open MeasureTheory

/-- **Lemma 5(1)(a).**  From the Dickman integral equation, `ρ u ≤ 1 / k!` whenever `u ≥ k`.
Taking `k = ⌊u⌋₊` gives `ρ u ≤ 1 / ⌊u⌋!`, the hypothesis of `dickman_log_lower`. -/
theorem rho_le_inv_factorial (ρ : ℝ → ℝ)
    (hintegrable : ∀ a b : ℝ, IntervalIntegrable ρ volume a b)
    (hle1 : ∀ v : ℝ, 0 ≤ v → ρ v ≤ 1)
    (hint : ∀ u : ℝ, 1 ≤ u → u * ρ u = ∫ v in (u - 1)..u, ρ v) :
    ∀ k : ℕ, ∀ u : ℝ, (k : ℝ) ≤ u → ρ u ≤ 1 / (Nat.factorial k : ℝ) := by
  intro k
  induction k with
  | zero =>
    intro u hu
    simpa using hle1 u (by simpa using hu)
  | succ k ih =>
    intro u hu
    have hcast : ((k : ℝ) + 1) ≤ u := by push_cast at hu; linarith
    have hk1 : (1 : ℝ) ≤ u := by
      have hk0 : (0 : ℝ) ≤ (k : ℝ) := Nat.cast_nonneg k
      linarith
    have hupos : (0 : ℝ) < u := by linarith
    have hfk : (0 : ℝ) < (Nat.factorial k : ℝ) := by
      exact_mod_cast Nat.factorial_pos k
    -- bound the integral by the inductive hypothesis
    have hconst : (∫ _v in (u - 1)..u, (1 / (Nat.factorial k : ℝ)))
        = 1 / (Nat.factorial k : ℝ) := by
      rw [intervalIntegral.integral_const, smul_eq_mul]; ring
    have hbound : (∫ v in (u - 1)..u, ρ v) ≤ 1 / (Nat.factorial k : ℝ) := by
      rw [← hconst]
      refine intervalIntegral.integral_mono_on (by linarith) (hintegrable _ _)
        intervalIntegrable_const ?_
      intro x hx
      exact ih x (by have := hx.1; linarith)
    have hmain : u * ρ u ≤ 1 / (Nat.factorial k : ℝ) := by
      rw [hint u hk1]; exact hbound
    have h2 : ρ u * (Nat.factorial k : ℝ) * u ≤ 1 := by
      have := mul_le_mul_of_nonneg_right hmain hfk.le
      rw [div_mul_cancel₀ _ hfk.ne'] at this
      nlinarith [this]
    have hfacsucc : (Nat.factorial (k + 1) : ℝ) = ((k : ℝ) + 1) * (Nat.factorial k : ℝ) := by
      rw [Nat.factorial_succ]; push_cast; ring
    rw [hfacsucc, le_div_iff₀ (by positivity)]
    rcases le_or_gt 0 (ρ u) with hsign | hsign
    · nlinarith [h2, hfk, hcast,
        mul_nonneg (sub_nonneg.mpr hcast) (mul_nonneg hsign hfk.le)]
    · nlinarith [hfk, hcast]

/-- **Lemma 5(1), full abstract form.**  The log bound, straight from the Dickman integral
equation (plus positivity of `ρ u` and the standard `ρ ≤ 1`). -/
theorem dickman_log_lower_of_integral_eq (ρ : ℝ → ℝ)
    (hintegrable : ∀ a b : ℝ, IntervalIntegrable ρ volume a b)
    (hle1 : ∀ v : ℝ, 0 ≤ v → ρ v ≤ 1)
    (hint : ∀ u : ℝ, 1 ≤ u → u * ρ u = ∫ v in (u - 1)..u, ρ v)
    (u : ℝ) (hu : 2 ≤ u) (hρpos : 0 < ρ u) :
    u * Real.log u - 2 * u < Real.log (1 / ρ u) :=
  dickman_log_lower ρ u hu hρpos
    (rho_le_inv_factorial ρ hintegrable hle1 hint ⌊u⌋₊ u (Nat.floor_le (by linarith)))

/-- Non-vacuity: the hypotheses of `dickman_log_lower` are simultaneously satisfiable. -/
example : ∃ (ρ : ℝ → ℝ) (u : ℝ), 2 ≤ u ∧ 0 < ρ u ∧
    ρ u ≤ 1 / (Nat.factorial ⌊u⌋₊ : ℝ) := by
  refine ⟨fun _ => 1 / 2, 2, le_refl 2, by norm_num, ?_⟩
  norm_num

#print axioms log_factorial_ge
#print axioms dickman_log_lower
#print axioms smoothness_axiom_to_log_bound
#print axioms rho_le_inv_factorial
#print axioms dickman_log_lower_of_integral_eq
