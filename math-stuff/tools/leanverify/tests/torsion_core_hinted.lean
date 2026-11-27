import Mathlib


open Finset

/- Proof plan (informal):
1. Let B = indices with Y < M i (large torsion). Split the sum over univ into B and its complement
   (Finset.sum_filter_add_sum_filter_not).
2. Complement: M i ≤ Y and L ≤ N i, so M i / N i ≤ Y / N i ≤ Y / L; sum ≤ card univ * (Y / L).
3. On B: each term ≤ 1 since M i ∣ N i and N i > 0 (Nat.le_of_dvd). So the sum over B ≤ B.card.
4. For i ∈ B write N i = M i * k (from M i ∣ N i). Then k * Y < k * M i = N i ≤ U so k ≤ U / Y
   (Nat.le_div_iff_mul_le). Hence N i ∈ S := image (fun x => x.1 * x.2) (T ×ˢ range (U / Y + 1)).
5. B.card = Σ_{n ∈ S} card (B.filter (N · = n)) (Finset.card_eq_sum_card_fiberwise) ≤ S.card * F
   (each fibre ≤ F by hF), and S.card ≤ T.card * (U / Y + 1) (card_image_le, card_product, card_range).
6. Combine 2, 3, 5 and cast to ℝ (exact_mod_cast).
-/
theorem torsion_core {ι : Type*} [Fintype ι] [DecidableEq ι]
    (N M : ι → ℕ) (T : Finset ℕ) (L U Y F : ℕ)
    (hLpos : 0 < L) (hYpos : 0 < Y)
    (hL : ∀ i, L ≤ N i) (hU : ∀ i, N i ≤ U)
    (hdvd : ∀ i, M i ∣ N i) (hT : ∀ i, M i ∈ T)
    (hF : ∀ n, (univ.filter fun i => N i = n).card ≤ F) :
    ∑ i, (M i : ℝ) / N i ≤
      (Fintype.card ι : ℝ) * ((Y : ℝ) / L) + (F : ℝ) * ((T.card : ℝ) * ((U / Y + 1 : ℕ) : ℝ)) := by
  sorry
