import Mathlib


open Finset

theorem torsion_core {ι : Type*} [Fintype ι] [DecidableEq ι]
    (N M : ι → ℕ) (T : Finset ℕ) (L U Y F : ℕ)
    (hLpos : 0 < L) (hYpos : 0 < Y)
    (hL : ∀ i, L ≤ N i) (hU : ∀ i, N i ≤ U)
    (hdvd : ∀ i, M i ∣ N i) (hT : ∀ i, M i ∈ T)
    (hF : ∀ n, (univ.filter fun i => N i = n).card ≤ F) :
    ∑ i, (M i : ℝ) / N i ≤
      (Fintype.card ι : ℝ) * ((Y : ℝ) / L) + (F : ℝ) * ((T.card : ℝ) * ((U / Y + 1 : ℕ) : ℝ)) := by
  sorry
