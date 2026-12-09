import Mathlib

/-!
# Pigeonhole core of the Wall II barrier (conjC run, round 1, draft D3, Theorem C1)

Abstract, finite form of the combinatorial step in the proof of Theorem C1.

Informal setting.  Sides `i = 1, …, r` are sorted so that their `(N1_r)` log-norm thresholds satisfy
`S_1 ≤ S_2 ≤ ⋯ ≤ S_r`; `i₁` below is the distinguished smallest-threshold side (the one that gets
dropped).  For `a ∈ 𝒜` and side `i`, `Y i a = 𝟙{N_i(a) ≠ 0 is B_i-smooth} ∈ {0,1}`, and
`Ic a = |I(a)|` is the number of tested sides on which `a` is smooth.  An element contributes
`max(0, |I(a)| - 1)` relations, and `(N3_r)` demands more relations than unknowns,
`∑_a max(0,|I(a)|-1) > ∑_i π(B_i)`, with `U i = π(B_i) ≥ π(2) = 1`.

Conclusion: some side `i* ≠ i₁` has `∑_a Y_{i*}(a) > U_{i*}`, i.e. more `B_{i*}`-smooth norms than
there are rational primes below `B_{i*}` — which is the hypothesis of Lemma 5(2).

Note on `ℕ`-subtraction: `Ic a - 1` in `ℕ` *is* `max(0, |I(a)| - 1)`, so the statements below use it
directly.
-/

open Finset

/-- Pointwise step: dropping the distinguished side `i₁`.  Since `Y i₁ a ≤ 1` and
`|I(a)| ≤ ∑_i Y i a`, we get `max(0, |I(a)| - 1) ≤ ∑_{i ≠ i₁} Y i a`. -/
theorem relations_le_sum_erase {α σ : Type*} [Fintype σ] [DecidableEq σ]
    (Y : σ → α → ℕ) (Ic : α → ℕ) (i₁ : σ)
    (hY : ∀ i a, Y i a ≤ 1)
    (hIc : ∀ a, Ic a ≤ ∑ i, Y i a) :
    ∀ a, Ic a - 1 ≤ ∑ i ∈ univ.erase i₁, Y i a := by
  intro a
  have hsplit : Y i₁ a + ∑ i ∈ univ.erase i₁, Y i a = ∑ i, Y i a :=
    Finset.add_sum_erase univ (fun i => Y i a) (Finset.mem_univ i₁)
  have h1 := hY i₁ a
  have h2 := hIc a
  omega

/-- Pigeonhole step: if the total relation count `∑_a K a` exceeds `∑_i U i`, all `U i ≥ 1`, and
pointwise `K a ≤ ∑_{i ≠ i₁} Y i a`, then some side `i* ≠ i₁` has `∑_a Y_{i*} a > U_{i*}`. -/
theorem barrier_pigeonhole {α σ : Type*} [Fintype α] [Fintype σ] [DecidableEq σ]
    (Y : σ → α → ℕ) (K : α → ℕ) (U : σ → ℕ) (i₁ : σ)
    (hpoint : ∀ a, K a ≤ ∑ i ∈ univ.erase i₁, Y i a)
    (hU : ∀ i, 1 ≤ U i)
    (hrel : ∑ i, U i < ∑ a, K a) :
    ∃ i, i ≠ i₁ ∧ U i < ∑ a, Y i a := by
  classical
  by_contra hcon
  push Not at hcon
  have h1 : ∑ a, K a ≤ ∑ i ∈ univ.erase i₁, ∑ a, Y i a := by
    calc ∑ a, K a ≤ ∑ a, ∑ i ∈ univ.erase i₁, Y i a :=
          Finset.sum_le_sum (fun a _ => hpoint a)
      _ = ∑ i ∈ univ.erase i₁, ∑ a, Y i a := Finset.sum_comm
  have h2 : ∑ i ∈ univ.erase i₁, ∑ a, Y i a ≤ ∑ i ∈ univ.erase i₁, U i :=
    Finset.sum_le_sum (fun i hi => hcon i (Finset.ne_of_mem_erase hi))
  have h3 : ∑ i ∈ univ.erase i₁, U i + U i₁ = ∑ i, U i :=
    Finset.sum_erase_add univ U (Finset.mem_univ i₁)
  have h4 := hU i₁
  omega

/-- The pigeonhole step of Theorem C1, in one statement: from the `{0,1}`-indicators, the bound
`|I(a)| ≤ ∑_i Y i a` (valid however the tested subset `T(a)` was chosen, even adaptively), and the
relations-vs-unknowns condition `(N3_r)`, there is a side `i* ≠ i₁` with more smooth norms than
unknowns. -/
theorem barrier_pigeonhole_C1 {α σ : Type*} [Fintype α] [Fintype σ] [DecidableEq σ]
    (Y : σ → α → ℕ) (Ic : α → ℕ) (U : σ → ℕ) (i₁ : σ)
    (hY : ∀ i a, Y i a ≤ 1)
    (hIc : ∀ a, Ic a ≤ ∑ i, Y i a)
    (hU : ∀ i, 1 ≤ U i)
    (hrel : ∑ i, U i < ∑ a, (Ic a - 1)) :
    ∃ i, i ≠ i₁ ∧ U i < ∑ a, Y i a :=
  barrier_pigeonhole Y (fun a => Ic a - 1) U i₁
    (relations_le_sum_erase Y Ic i₁ hY hIc) hU hrel

/-- Non-vacuity: the hypotheses of `barrier_pigeonhole_C1` are simultaneously satisfiable
(2 sides, 4 elements, every norm smooth on every side, one unknown per side). -/
example : ∃ (Y : Fin 2 → Fin 4 → ℕ) (Ic : Fin 4 → ℕ) (U : Fin 2 → ℕ),
    (∀ i a, Y i a ≤ 1) ∧ (∀ a, Ic a ≤ ∑ i, Y i a) ∧ (∀ i, 1 ≤ U i) ∧
    (∑ i, U i < ∑ a, (Ic a - 1)) := by
  refine ⟨fun _ _ => 1, fun _ => 2, fun _ => 1, ?_, ?_, ?_, ?_⟩ <;> simp

#print axioms relations_le_sum_erase
#print axioms barrier_pigeonhole
#print axioms barrier_pigeonhole_C1
