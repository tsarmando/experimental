import Mathlib

/-!
# Independently elaborated statements of the formalized claims

This file states, as standalone `Prop`s, the claims our Lean theorems are *intended* to prove.
It **imports only Mathlib** — never any of our proof files — so each `Prop` here is elaborated
without reference to the proof it is meant to pin down.  `TorsionLean/Links.lean` then proves
`theorem <name> : Expected.<name> := <our proof constant>`, so the kernel, not a human reading two
statements side by side, is what certifies that the real proof inhabits the intended claim.
Statement drift is thereby impossible rather than merely unlikely.

Pattern adopted from the kzoacn/math ECDLP formalization (see `notes/priors-2026-12-16.md` §3).

Each `Prop` below was written from the **informal** source, not by copying our Lean statement:
* `torsion_core`          — torsion run, round 1, draft D2, Theorem 1 (counting core), as audited in
                            `notes/spotcheck-torsion-r1.md`;
* `simplex_card_le`       — torsion run, round 3, draft D3, Lemma 3.2(1);
* the pigeonhole group    — conjC run, round 1, draft D3, proof of Theorem C1 (the pointwise bound
                            and the pigeonhole step);
* the Dickman group       — conjC run, round 1, draft D3, Lemma 5(1), plus Prop 3 of
                            `notes/spotcheck-sa-grh-g3.md` (absorption);
* the optimisation group  — conjC D3 Lemma 5(2) in the explicit-slack (`eps`) form recorded in
                            `notes/spotcheck-sa-lean-c1.md`, plus Prop 3's absorption bridge.

Non-vacuity `example`s for every `Prop` that carries hypotheses are at the bottom of this file; they
too are independent of the proof files.
-/

universe u v

namespace Expected

/-! ## 1. Wall I: the counting core of the ECM torsion barrier -/

/-- **`torsion_core`.**  Informal claim (torsion D2, Theorem 1).  Index `i` ranges over the primes
`p ∈ [X, 2X]`; `N i = #E(𝔽_p)` lies in the Hasse window `[L, U]`; `M i = #E(𝔽_p)[K]` divides `N i`
and lies in the set `T` of `S`-smooth numbers; and at most `F` primes share a group order.  Splitting
at a threshold `Y > 0`: each small-torsion prime contributes at most `Y / L`, and each large-torsion
prime contributes at most `1` while its group order `N i = M i · c` has `M i ∈ T` and
`c ≤ ⌊U / Y⌋`, so there are at most `F · |T| · (⌊U/Y⌋ + 1)` of them.  Hence the total success
probability obeys
`∑ i, M i / N i ≤ |ι| · (Y / L) + F · |T| · (⌊U/Y⌋ + 1)`.
No decidability assumption on `ι` is part of the informal claim. -/
def torsion_core : Prop :=
  ∀ {ι : Type u} [Fintype ι] (N M : ι → ℕ) (T : Finset ℕ) (L U Y F : ℕ),
    0 < L → 0 < Y →
    (∀ i, L ≤ N i) → (∀ i, N i ≤ U) →
    (∀ i, M i ∣ N i) → (∀ i, M i ∈ T) →
    (∀ n : ℕ, (Finset.univ.filter fun i => N i = n).card ≤ F) →
    ∑ i, (M i : ℝ) / (N i : ℝ) ≤
      (Fintype.card ι : ℝ) * ((Y : ℝ) / (L : ℝ))
        + (F : ℝ) * ((T.card : ℝ) * ((U / Y + 1 : ℕ) : ℝ))

/-- **`simplex_card_le`.**  Informal claim (torsion D3, Lemma 3.2(1)): a `y`-smooth `n ≤ Z` factors
as `∏ p_i ^ e_i` with `∑ e_i ≤ M`, and the number of exponent vectors in that simplex is
`C(M + r, r)`; hence `Ψ(Z, y) ≤ C(M + r, r)`.  The content used is therefore: **any** family of
exponent vectors in `ℕ^R` whose coordinate sums are at most `M` has at most `C(M + R, R)` members. -/
def simplex_card_le : Prop :=
  ∀ (R M : ℕ) (S : Finset (Fin R → ℕ)),
    (∀ e ∈ S, ∑ i, e i ≤ M) → S.card ≤ Nat.choose (M + R) R

/-! ## 2. Wall II: the pigeonhole step of Theorem C1 -/

/-- **`relations_le_sum_erase`.**  Informal claim (conjC D3, proof of Theorem C1, pointwise step):
with `Y i a ∈ {0,1}` the smoothness indicators and `|I(a)| ≤ ∑ i, Y i a` (true however the tested
subset was chosen, even adaptively), dropping the distinguished smallest-norm side `i₁` gives
`max(0, |I(a)| - 1) ≤ ∑_{i ≠ i₁} Y i a`.  In `ℕ`, `Ic a - 1` *is* `max(0, |I(a)| - 1)`.
`DecidableEq σ` is needed to write `Finset.univ.erase i₁` at all, so it is not an extra assumption. -/
def relations_le_sum_erase : Prop :=
  ∀ {α : Type u} {σ : Type v} [Fintype σ] [DecidableEq σ]
    (Y : σ → α → ℕ) (Ic : α → ℕ) (i₁ : σ),
    (∀ i a, Y i a ≤ 1) → (∀ a, Ic a ≤ ∑ i, Y i a) →
    ∀ a, Ic a - 1 ≤ ∑ i ∈ Finset.univ.erase i₁, Y i a

/-- **`barrier_pigeonhole`.**  Informal claim (conjC D3, proof of Theorem C1, pigeonhole step):
summing the pointwise bound over `a ∈ 𝒜` and using `(N3_r)` (more relations than unknowns), with
`U i = π(B_i) ≥ π(2) = 1`, some side `i* ≠ i₁` must satisfy `∑_a Y_{i*} a > U_{i*}`. -/
def barrier_pigeonhole : Prop :=
  ∀ {α : Type u} {σ : Type v} [Fintype α] [Fintype σ] [DecidableEq σ]
    (Y : σ → α → ℕ) (K : α → ℕ) (U : σ → ℕ) (i₁ : σ),
    (∀ a, K a ≤ ∑ i ∈ Finset.univ.erase i₁, Y i a) →
    (∀ i, 1 ≤ U i) →
    (∑ i, U i < ∑ a, K a) →
    ∃ i, i ≠ i₁ ∧ U i < ∑ a, Y i a

/-- **`barrier_pigeonhole_C1`.**  The same step in one statement, straight from the indicators:
from `Y i a ≤ 1`, `|I(a)| ≤ ∑ i, Y i a`, `U i ≥ 1` and the relations-vs-unknowns condition
`∑_i U i < ∑_a max(0, |I(a)| - 1)`, there is a side `i* ≠ i₁` with more smooth norms than unknowns —
exactly the hypothesis consumed by Lemma 5(2).  Note this statement needs **no** decidability
assumption on `σ`, matching the informal claim. -/
def barrier_pigeonhole_C1 : Prop :=
  ∀ {α : Type u} {σ : Type v} [Fintype α] [Fintype σ]
    (Y : σ → α → ℕ) (Ic : α → ℕ) (U : σ → ℕ) (i₁ : σ),
    (∀ i a, Y i a ≤ 1) → (∀ a, Ic a ≤ ∑ i, Y i a) → (∀ i, 1 ≤ U i) →
    (∑ i, U i < ∑ a, (Ic a - 1)) →
    ∃ i, i ≠ i₁ ∧ U i < ∑ a, Y i a

/-! ## 3. Wall II: the Dickman tail bound (Lemma 5(1)) and the absorption chain -/

/-- **`log_factorial_ge`.**  Informal claim (conjC D3, Lemma 5(1)): from `e^k > k^k / k!`,
`ln(k!) > k(ln k - 1) = k ln k - k` for `k ≥ 1`.
*Documented difference:* the source asserts this **strictly**; the Lean proof establishes only the
non-strict `k ln k - k ≤ ln(k!)`, which is the form the Dickman chain consumes.  The `Prop` below is
therefore the non-strict one — weaker than the informal assertion, and sufficient downstream. -/
def log_factorial_ge : Prop :=
  ∀ (k : ℕ), 1 ≤ k → (k : ℝ) * Real.log k - (k : ℝ) ≤ Real.log (Nat.factorial k)

/-- **`dickman_log_lower`.**  Informal claim (conjC D3, Lemma 5(1)(b)): for `u ≥ 2`,
`ln (1 / ρ u) > u ln u - 2 u`, given the factorial bound `ρ u ≤ 1 / ⌊u⌋!`.
`0 < ρ u` is an explicit hypothesis here: informally it is a consequence of the defining ODE
(`u ρ(u) = ∫_{u-1}^u ρ`), which is not formalized at this point of the chain. -/
def dickman_log_lower : Prop :=
  ∀ (ρ : ℝ → ℝ) (u : ℝ), 2 ≤ u → 0 < ρ u →
    ρ u ≤ 1 / (Nat.factorial ⌊u⌋₊ : ℝ) →
    u * Real.log u - 2 * u < Real.log (1 / ρ u)

/-- **`rho_le_inv_factorial`.**  Informal claim (conjC D3, Lemma 5(1)(a)): from the Dickman integral
equation `u ρ(u) = ∫_{u-1}^u ρ` (`u ≥ 1`), induction on `k` gives `ρ u ≤ 1 / k!` for every `u ≥ k`.

**Documented extra hypothesis (the known soft spot).**  The informal induction's base case `k = 0`
asserts `ρ ≤ 1`, and the source draft's parenthetical derivation of it *does not go through as
written* (recorded in `notes/spotcheck-sa-lean-c1.md`).  `ρ ≤ 1` on `[0, ∞)` is therefore carried
here as an explicit hypothesis, exactly as in our Lean statement.  Local integrability, which the
informal proof uses silently when it bounds the integral, is likewise explicit. -/
def rho_le_inv_factorial : Prop :=
  ∀ (ρ : ℝ → ℝ),
    (∀ a b : ℝ, IntervalIntegrable ρ MeasureTheory.volume a b) →
    (∀ v : ℝ, 0 ≤ v → ρ v ≤ 1) →
    (∀ u : ℝ, 1 ≤ u → u * ρ u = ∫ v in (u - 1)..u, ρ v) →
    ∀ (k : ℕ) (u : ℝ), (k : ℝ) ≤ u → ρ u ≤ 1 / (Nat.factorial k : ℝ)

/-- **`dickman_log_lower_of_integral_eq`.**  The composition of the two halves of Lemma 5(1): the
log bound straight from the integral equation.  Carries the same documented `ρ ≤ 1` hypothesis. -/
def dickman_log_lower_of_integral_eq : Prop :=
  ∀ (ρ : ℝ → ℝ),
    (∀ a b : ℝ, IntervalIntegrable ρ MeasureTheory.volume a b) →
    (∀ v : ℝ, 0 ≤ v → ρ v ≤ 1) →
    (∀ u : ℝ, 1 ≤ u → u * ρ u = ∫ v in (u - 1)..u, ρ v) →
    ∀ (u : ℝ), 2 ≤ u → 0 < ρ u →
      u * Real.log u - 2 * u < Real.log (1 / ρ u)

/-- **`smoothness_axiom_to_log_bound`.**  Informal claim (Prop 3 of
`notes/spotcheck-sa-grh-g3.md`): the `(N2_r)` smoothness axiom for a singleton `J = {i*}`, weakened
by an arbitrary extra gain `exp G`, reads `π(B) < E · ρ(u) · exp(C(u+1) + G)`; combined with
`ln(1/ρ(u)) > u ln u - 2u` it yields
`e = ln E > ln P + u (ln u - C - 2 - G/u) - C`, where `P = π(B)`.  `G = 0` recovers Lemma 5(2)'s
original chain. -/
def smoothness_axiom_to_log_bound : Prop :=
  ∀ (ρ : ℝ → ℝ) (u E P C G : ℝ), 2 ≤ u → 0 < E → 0 < P →
    0 < ρ u → ρ u ≤ 1 / (Nat.factorial ⌊u⌋₊ : ℝ) →
    P < E * ρ u * Real.exp (C * (u + 1) + G) →
    Real.log P + u * (Real.log u - C - 2 - G / u) - C < Real.log E

/-! ## 4. Wall II: the AM-GM optimisation of Lemma 5(2), with absorption -/

/-- **`barrier_cube_bound`.**  Informal claim (conjC D3, Lemma 5(2)) in the explicit-slack form
recorded in `notes/spotcheck-sa-lean-c1.md`: one parameter `eps` absorbs every `(1 - o(1))` factor
and `L` plays `ln n`.  From
* `u ≥ α √(e n) / β`                  (from `S ≥ α √(e n)` and `u = S / β`),
* `log u ≥ (1 - eps) L / 3`           (the `log u - (C+2) ≥ (1-o(1)) (ln n)/3` step),
* `e ≥ (1 - eps) (β + u log u)`       (from `(N2_r)` + Lemma 5(1)),

AM-GM over `β > 0` gives `e ≥ 2 √((1-eps)² α √(e n) L / 3)`, i.e. after cubing
`e³ ≥ (16 α² / 9) (1 - eps)^6 · n · L²`, which at `eps = 0` is the informal
`e ≥ (16α²/9)^{1/3} n^{1/3} (ln n)^{2/3}`. -/
def barrier_cube_bound : Prop :=
  ∀ (e beta u n L alpha eps : ℝ),
    0 < e → 0 < beta → 0 < n → 0 < L → 0 < alpha → eps ≤ 1 →
    alpha * Real.sqrt (e * n) / beta ≤ u →
    (1 - eps) * L / 3 ≤ Real.log u →
    (1 - eps) * (beta + u * Real.log u) ≤ e →
    16 * alpha ^ 2 / 9 * (1 - eps) ^ 6 * n * L ^ 2 ≤ e ^ 3

/-- **`absorption_bridge`.**  Informal claim (Prop 3 of `notes/spotcheck-sa-grh-g3.md`): if each of
the three losses `(C+2) u`, `G` and `C` is at most `δ · u log u`, and `log P ≥ (1 - δ) β`, then the
absorbed chain `e ≥ log P + u (log u - C - 2 - G/u) - C` implies the hypothesis `he` of
`barrier_cube_bound` with `eps = 3 δ`. -/
def absorption_bridge : Prop :=
  ∀ (e beta logP u C G delta : ℝ),
    0 < u → 0 ≤ beta → 0 ≤ delta →
    (1 - delta) * beta ≤ logP →
    G ≤ delta * (u * Real.log u) →
    (C + 2) * u ≤ delta * (u * Real.log u) →
    C ≤ delta * (u * Real.log u) →
    logP + u * (Real.log u - C - 2 - G / u) - C ≤ e →
    (1 - 3 * delta) * (beta + u * Real.log u) ≤ e

/-- **`barrier_cube_bound_absorbed`.**  The composition: the absorbed `(N2_r)` chain plus the two
size inputs give the cubed `L[1/3]` lower bound with constant `(16 α² / 9) (1 - 3δ)^6`. -/
def barrier_cube_bound_absorbed : Prop :=
  ∀ (e beta logP u n L alpha C G delta : ℝ),
    0 < e → 0 < beta → 0 < n → 0 < L → 0 < alpha → 0 ≤ delta → 3 * delta ≤ 1 →
    alpha * Real.sqrt (e * n) / beta ≤ u →
    (1 - 3 * delta) * L / 3 ≤ Real.log u →
    (1 - delta) * beta ≤ logP →
    G ≤ delta * (u * Real.log u) →
    (C + 2) * u ≤ delta * (u * Real.log u) →
    C ≤ delta * (u * Real.log u) →
    logP + u * (Real.log u - C - 2 - G / u) - C ≤ e →
    16 * alpha ^ 2 / 9 * (1 - 3 * delta) ^ 6 * n * L ^ 2 ≤ e ^ 3

/-!
## Non-vacuity

A Lean proof of a statement with unsatisfiable hypotheses is worthless, so for every `Prop` above
that carries hypotheses we exhibit an instance satisfying all of them.  For the inequality-shaped
claims the witness is deliberately **not** the degenerate one: `eps = 0` (not `eps = 1`, which would
collapse the conclusion of `barrier_cube_bound` to `0 ≤ e³`) and `1 - 3 δ = 1/10 > 0` (not `δ ≥ 1/3`,
which would make the conclusion of `absorption_bridge` a lower bound by a nonpositive quantity).
Where a hypothesis bundle can only be met degenerately, that is stated instead of papered over.
-/

/-- `torsion_core`: hypotheses met, with a **nonzero** success sum (so `ι` is not empty and the
conclusion is not `0 ≤ RHS`).  Two primes, both of group order 12, 4-torsion, `T = {4}`, Hasse
window `[12, 12]`, threshold `Y = 2`, fibre bound `F = 2`. -/
example : ∃ (N M : Fin 2 → ℕ) (T : Finset ℕ) (L U Y F : ℕ),
    0 < L ∧ 0 < Y ∧ (∀ i, L ≤ N i) ∧ (∀ i, N i ≤ U) ∧ (∀ i, M i ∣ N i) ∧ (∀ i, M i ∈ T) ∧
    (∀ n : ℕ, (Finset.univ.filter fun i => N i = n).card ≤ F) ∧
    0 < ∑ i, (M i : ℝ) / (N i : ℝ) := by
  refine ⟨fun _ => 12, fun _ => 4, {4}, 12, 12, 2, 2, by norm_num, by norm_num, fun _ => le_rfl,
    fun _ => le_rfl, fun _ => ⟨3, by norm_num⟩, fun _ => Finset.mem_singleton_self 4,
    fun n => le_trans (Finset.card_filter_le _ _) (by simp), ?_⟩
  norm_num [Fin.sum_univ_two]

/-- `simplex_card_le`: a nonempty family of exponent vectors on the boundary of the simplex
(`R = 2`, `M = 3`, the vector `(1,2)` with coordinate sum exactly `3`). -/
example : ∃ (R M : ℕ) (S : Finset (Fin R → ℕ)),
    (∀ e ∈ S, ∑ i, e i ≤ M) ∧ S.Nonempty := by
  refine ⟨2, 3, {![1, 2]}, ?_, ⟨![1, 2], Finset.mem_singleton_self _⟩⟩
  intro e he
  rw [Finset.mem_singleton] at he
  subst he
  simp [Fin.sum_univ_two]

/-- `relations_le_sum_erase`: 2 sides, 4 elements, every norm smooth on every side, `|I(a)| = 2`.
The conclusion is then `1 ≤ 1`, i.e. the bound is attained and not vacuously `0 ≤ _`. -/
example : ∃ (Y : Fin 2 → Fin 4 → ℕ) (Ic : Fin 4 → ℕ) (_i₁ : Fin 2),
    (∀ i a, Y i a ≤ 1) ∧ (∀ a, Ic a ≤ ∑ i, Y i a) ∧ (∀ a, 0 < Ic a - 1) := by
  refine ⟨fun _ _ => 1, fun _ => 2, 0, fun _ _ => le_rfl, ?_, ?_⟩ <;> simp

/-- `barrier_pigeonhole`: 2 sides, 4 elements, one relation per element, one unknown per side;
`∑ i, U i = 2 < 4 = ∑ a, K a`, so the relations-vs-unknowns hypothesis genuinely bites. -/
example : ∃ (Y : Fin 2 → Fin 4 → ℕ) (K : Fin 4 → ℕ) (U : Fin 2 → ℕ) (i₁ : Fin 2),
    (∀ a, K a ≤ ∑ i ∈ Finset.univ.erase i₁, Y i a) ∧ (∀ i, 1 ≤ U i) ∧
    (∑ i, U i < ∑ a, K a) := by
  refine ⟨fun _ _ => 1, fun _ => 1, fun _ => 1, 0, ?_, ?_, ?_⟩ <;> decide

/-- `barrier_pigeonhole_C1`: the same instance stated through the indicators. -/
example : ∃ (Y : Fin 2 → Fin 4 → ℕ) (Ic : Fin 4 → ℕ) (U : Fin 2 → ℕ) (_i₁ : Fin 2),
    (∀ i a, Y i a ≤ 1) ∧ (∀ a, Ic a ≤ ∑ i, Y i a) ∧ (∀ i, 1 ≤ U i) ∧
    (∑ i, U i < ∑ a, (Ic a - 1)) := by
  refine ⟨fun _ _ => 1, fun _ => 2, fun _ => 1, 0, ?_, ?_, ?_, ?_⟩ <;> decide

/-- `log_factorial_ge`: `k = 3`, where the left-hand side `k log k - k` is **positive**, so the
inequality is a real constraint rather than a nonpositive bound on a nonnegative quantity. -/
example : ∃ k : ℕ, 1 ≤ k ∧ 0 < (k : ℝ) * Real.log k - (k : ℝ) := by
  refine ⟨3, by norm_num, ?_⟩
  have h : (1 : ℝ) < Real.log 3 := by
    rw [show (1 : ℝ) = Real.log (Real.exp 1) by rw [Real.log_exp]]
    refine Real.log_lt_log (Real.exp_pos 1) ?_
    have := Real.exp_one_lt_d9
    linarith
  push_cast
  nlinarith [h]

/-- `dickman_log_lower`: `u = 4` with `ρ u = 1/24 = 1/⌊4⌋!` — the factorial hypothesis holds with
**equality**, the extremal case, so the witness is as tight as the hypothesis allows. -/
example : ∃ (ρ : ℝ → ℝ) (u : ℝ), 2 ≤ u ∧ 0 < ρ u ∧ ρ u ≤ 1 / (Nat.factorial ⌊u⌋₊ : ℝ) := by
  refine ⟨fun _ => 1 / 24, 4, by norm_num, by norm_num, ?_⟩
  norm_num [Nat.factorial]

/-- `rho_le_inv_factorial`: the hypotheses are satisfiable — but **only degenerately** by anything
we can write down.  A constant `ρ ≡ c` forces `u c = c` for all `u ≥ 1`, hence `c = 0`; and a
nonconstant solution of the integral equation is (a multiple of) Dickman's function itself, which
Mathlib does not define.  So the witness below makes the conclusion `0 ≤ 1/k!` trivially true.
This is recorded as a genuine limitation, not a hypothesis mismatch: the hypothesis set *is*
consistent (Dickman's `ρ` satisfies it), we simply cannot exhibit a nontrivial member of it. -/
example : ∃ ρ : ℝ → ℝ,
    (∀ a b : ℝ, IntervalIntegrable ρ MeasureTheory.volume a b) ∧
    (∀ v : ℝ, 0 ≤ v → ρ v ≤ 1) ∧
    (∀ u : ℝ, 1 ≤ u → u * ρ u = ∫ v in (u - 1)..u, ρ v) := by
  refine ⟨fun _ => 0, fun a b => intervalIntegrable_const, fun v _ => by norm_num, ?_⟩
  intro u _
  simp

/-- `smoothness_axiom_to_log_bound`: `ρ ≡ 1/24`, `u = 4` (again the extremal factorial case),
`E = 24`, `P = 1`, and both constants switched on (`C = 1/10`, `G = 1`), so neither absorption
parameter is set to zero. -/
example : ∃ (ρ : ℝ → ℝ) (u E P C G : ℝ), 2 ≤ u ∧ 0 < E ∧ 0 < P ∧ 0 < ρ u ∧
    ρ u ≤ 1 / (Nat.factorial ⌊u⌋₊ : ℝ) ∧
    P < E * ρ u * Real.exp (C * (u + 1) + G) ∧ 0 < C ∧ 0 < G := by
  refine ⟨fun _ => 1 / 24, 4, 24, 1, 1 / 10, 1, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num [Nat.factorial], ?_, by norm_num, by norm_num⟩
  norm_num

/-- `barrier_cube_bound`: `(e, β, u, n, L, α, eps) = (100, 5, 4, 4, 2, 1, 0)`.
**`eps = 0`** — the strongest case; `eps = 1` would collapse the conclusion to `0 ≤ e³` and is
worthless.  The first hypothesis `α √(e n) / β ≤ u` holds with equality (`20/5 = 4`). -/
example : ∃ e beta u n L alpha eps : ℝ,
    0 < e ∧ 0 < beta ∧ 0 < n ∧ 0 < L ∧ 0 < alpha ∧ eps ≤ 1 ∧ eps = 0 ∧
    alpha * Real.sqrt (e * n) / beta ≤ u ∧
    (1 - eps) * L / 3 ≤ Real.log u ∧
    (1 - eps) * (beta + u * Real.log u) ≤ e := by
  have hlog4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]
    push_cast; ring
  have hlo := Real.log_two_gt_d9
  have hhi := Real.log_two_lt_d9
  refine ⟨100, 5, 4, 4, 2, 1, 0, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, rfl, ?_, ?_, ?_⟩
  · have hs : Real.sqrt ((100 : ℝ) * 4) = 20 := by
      rw [show (100 : ℝ) * 4 = 20 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
    rw [hs]; norm_num
  · rw [hlog4]; norm_num; linarith
  · rw [hlog4]; norm_num; linarith

/-- `absorption_bridge`: `u = exp 7` (so `log u = 7` exactly), `β = log P = 1`, `C = 0`, `G = 1`,
`δ = 3/10`, `e = 5 exp 7`.  Here `1 - 3δ = 1/10 > 0`, so the conclusion is a genuine lower bound and
not the degenerate "bounded below by a nonpositive quantity"; the chain hypothesis holds with
equality. -/
example : ∃ e beta logP u C G delta : ℝ,
    0 < u ∧ 0 ≤ beta ∧ 0 ≤ delta ∧ 0 < 1 - 3 * delta ∧
    (1 - delta) * beta ≤ logP ∧
    G ≤ delta * (u * Real.log u) ∧
    (C + 2) * u ≤ delta * (u * Real.log u) ∧
    C ≤ delta * (u * Real.log u) ∧
    logP + u * (Real.log u - C - 2 - G / u) - C ≤ e := by
  have h8 : (8 : ℝ) ≤ Real.exp 7 := by
    have := Real.add_one_le_exp (7 : ℝ)
    linarith
  have hne : Real.exp 7 ≠ 0 := ne_of_gt (Real.exp_pos 7)
  refine ⟨5 * Real.exp 7, 1, 1, Real.exp 7, 0, 1, 3 / 10, Real.exp_pos 7, by norm_num,
    by norm_num, by norm_num, by norm_num, ?_, ?_, ?_, ?_⟩ <;> rw [Real.log_exp]
  · nlinarith [h8]
  · nlinarith [h8]
  · nlinarith [h8]
  · field_simp
    ring_nf
    nlinarith [h8]

/-- `barrier_cube_bound_absorbed`: the composed witness, `α = n = 1`, `L = 3`, `β = log P = 1`,
`u = exp 7`, `e = 5 exp 7`, `C = 0`, `G = 1`, `δ = 3/10` (again `1 - 3δ = 1/10 > 0`). -/
example : ∃ e beta logP u n L alpha C G delta : ℝ,
    0 < e ∧ 0 < beta ∧ 0 < n ∧ 0 < L ∧ 0 < alpha ∧ 0 ≤ delta ∧ 3 * delta ≤ 1 ∧
    0 < 1 - 3 * delta ∧
    alpha * Real.sqrt (e * n) / beta ≤ u ∧
    (1 - 3 * delta) * L / 3 ≤ Real.log u ∧
    (1 - delta) * beta ≤ logP ∧
    G ≤ delta * (u * Real.log u) ∧
    (C + 2) * u ≤ delta * (u * Real.log u) ∧
    C ≤ delta * (u * Real.log u) ∧
    logP + u * (Real.log u - C - 2 - G / u) - C ≤ e := by
  have h8 : (8 : ℝ) ≤ Real.exp 7 := by
    have := Real.add_one_le_exp (7 : ℝ)
    linarith
  have hep : (0 : ℝ) < Real.exp 7 := Real.exp_pos 7
  have hne : Real.exp 7 ≠ 0 := ne_of_gt hep
  refine ⟨5 * Real.exp 7, 1, 1, Real.exp 7, 1, 3, 1, 0, 1, 3 / 10, by positivity, by norm_num,
    by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, ?_, ?_,
    by norm_num, ?_, ?_, ?_, ?_⟩
  · have hs : Real.sqrt (5 * Real.exp 7 * 1) ≤ Real.exp 7 := by
      rw [mul_one]
      have hmono : Real.sqrt (5 * Real.exp 7) ≤ Real.sqrt (Real.exp 7 ^ 2) :=
        Real.sqrt_le_sqrt (by nlinarith [h8])
      rwa [Real.sqrt_sq hep.le] at hmono
    simpa using hs
  · rw [Real.log_exp]; nlinarith [h8]
  · rw [Real.log_exp]; nlinarith [h8]
  · rw [Real.log_exp]; nlinarith [h8]
  · rw [Real.log_exp]; nlinarith [h8]
  · rw [Real.log_exp]
    field_simp
    ring_nf
    nlinarith [h8]

end Expected
