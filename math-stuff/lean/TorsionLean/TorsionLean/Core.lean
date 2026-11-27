import Mathlib

/-!
# Counting core of the torsion barrier (torsion run, round 1, draft D2, Theorem 1)

Abstract, finite form. Index set `ι` = primes `p ∈ [X, 2X]`. For each `i`:
* `N i` = `#E(𝔽_p)` (group order), with `L ≤ N i ≤ U`            — from Hasse's bound (hypothesis)
* `M i` = `#E(𝔽_p)[K]` (K-torsion count), `M i ∣ N i` (Lagrange), `M i ∈ T` (T = S-smooth numbers ≤ U)
* fibres: at most `F` indices share a group order              — Hasse + Brun–Titchmarsh (hypothesis)

Conclusion: the total success probability `∑ M i / N i` is at most
`|ι| · Y / L + F · |T| · (U / Y + 1)` for any threshold `Y > 0`.
The draft's exponent bookkeeping (Y = X^{1-δ}, |T| ≤ X^{1-1/Ã+o(1)}, F ≈ X^{1/2}) is applied on top of this.
-/

open Finset

theorem torsion_core {ι : Type*} [Fintype ι] [DecidableEq ι]
    (N M : ι → ℕ) (T : Finset ℕ) (L U Y F : ℕ)
    (hLpos : 0 < L) (hYpos : 0 < Y)
    (hL : ∀ i, L ≤ N i) (hU : ∀ i, N i ≤ U)
    (hdvd : ∀ i, M i ∣ N i) (hT : ∀ i, M i ∈ T)
    (hF : ∀ n, (univ.filter fun i => N i = n).card ≤ F) :
    ∑ i, (M i : ℝ) / N i ≤
      (Fintype.card ι : ℝ) * ((Y : ℝ) / L) + (F : ℝ) * ((T.card : ℝ) * ((U / Y + 1 : ℕ) : ℝ)) := by
  classical
  -- the set of attainable "large-torsion" group orders
  set S : Finset ℕ := (T ×ˢ range (U / Y + 1)).image (fun x => x.1 * x.2) with hS
  set B : Finset ι := univ.filter fun i => Y < M i with hB
  have hNpos : ∀ i, (0 : ℝ) < N i := fun i => by
    have := hL i; exact_mod_cast lt_of_lt_of_le hLpos this
  -- each term is at most 1
  have hle1 : ∀ i, (M i : ℝ) / N i ≤ 1 := by
    intro i
    rw [div_le_one (hNpos i)]
    exact_mod_cast Nat.le_of_dvd (lt_of_lt_of_le hLpos (hL i)) (hdvd i)
  -- small-torsion terms are at most Y / L
  have hsmall : ∀ i, M i ≤ Y → (M i : ℝ) / N i ≤ (Y : ℝ) / L := by
    intro i hi
    have hL' : (0 : ℝ) < L := by exact_mod_cast hLpos
    calc (M i : ℝ) / N i ≤ (Y : ℝ) / N i := by
            apply div_le_div_of_nonneg_right (by exact_mod_cast hi) (le_of_lt (hNpos i))
      _ ≤ (Y : ℝ) / L := by
            apply div_le_div_of_nonneg_left (by positivity) hL' (by exact_mod_cast hL i)
  -- large-torsion indices have group order in S
  have hmaps : ∀ i ∈ B, N i ∈ S := by
    intro i hi
    have hYM : Y < M i := (mem_filter.mp hi).2
    obtain ⟨k, hk⟩ := hdvd i
    rw [hS, mem_image]
    refine ⟨(M i, k), ?_, by simp [hk]⟩
    rw [mem_product, mem_range]
    refine ⟨hT i, ?_⟩
    have h1 : k * Y ≤ U := by
      calc k * Y ≤ k * M i := Nat.mul_le_mul_left k hYM.le
        _ = N i := by rw [hk, mul_comm]
        _ ≤ U := hU i
    have : k ≤ U / Y := (Nat.le_div_iff_mul_le hYpos).mpr h1
    omega
  -- |B| ≤ F · |S| ≤ F · |T| · (U/Y + 1)
  have hBcard : (B.card : ℝ) ≤ (F : ℝ) * ((T.card : ℝ) * ((U / Y + 1 : ℕ) : ℝ)) := by
    have h1 : B.card ≤ S.card * F := by
      rw [card_eq_sum_card_fiberwise hmaps]
      calc ∑ n ∈ S, (B.filter fun i => N i = n).card
          ≤ ∑ _n ∈ S, F := by
            apply sum_le_sum; intro n _
            exact le_trans (card_le_card (filter_subset_filter _ (filter_subset _ _))) (hF n)
        _ = S.card * F := by rw [sum_const, smul_eq_mul]
    have h2 : S.card ≤ T.card * (U / Y + 1) := by
      calc S.card ≤ (T ×ˢ range (U / Y + 1)).card := card_image_le
        _ = T.card * (U / Y + 1) := by rw [card_product, card_range]
    have h3 : B.card ≤ F * (T.card * (U / Y + 1)) := by
      calc B.card ≤ S.card * F := h1
        _ ≤ T.card * (U / Y + 1) * F := Nat.mul_le_mul_right F h2
        _ = F * (T.card * (U / Y + 1)) := by ring
    exact_mod_cast h3
  -- split the sum
  calc ∑ i, (M i : ℝ) / N i
      = ∑ i ∈ univ.filter (fun i => ¬ Y < M i), (M i : ℝ) / N i + ∑ i ∈ B, (M i : ℝ) / N i := by
        rw [hB, add_comm, sum_filter_add_sum_filter_not]
    _ ≤ ∑ _i ∈ univ.filter (fun i => ¬ Y < M i), (Y : ℝ) / L + ∑ _i ∈ B, (1 : ℝ) := by
        apply add_le_add
        · exact sum_le_sum fun i hi => hsmall i (not_lt.mp (mem_filter.mp hi).2)
        · exact sum_le_sum fun i _ => hle1 i
    _ ≤ (Fintype.card ι : ℝ) * ((Y : ℝ) / L) + (F : ℝ) * ((T.card : ℝ) * ((U / Y + 1 : ℕ) : ℝ)) := by
        rw [sum_const, sum_const, nsmul_eq_mul, nsmul_eq_mul, mul_one]
        gcongr
        · exact_mod_cast card_le_univ _
