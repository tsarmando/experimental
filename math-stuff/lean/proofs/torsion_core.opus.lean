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
  -- Step 1: bound for one term
  have hterm : ∀ i, (M i : ℝ) / N i ≤ (Y : ℝ) / L + (if Y < M i then (1:ℝ) else 0) := by
    intro i
    have hNpos : 0 < N i := lt_of_lt_of_le hLpos (hL i)
    have hNposR : (0:ℝ) < N i := by exact_mod_cast hNpos
    have hLposR : (0:ℝ) < L := by exact_mod_cast hLpos
    have hYL : (0:ℝ) ≤ (Y:ℝ) / L := by positivity
    split_ifs with h
    · have hMN : M i ≤ N i := Nat.le_of_dvd hNpos (hdvd i)
      have hMNR : (M i : ℝ) ≤ N i := by exact_mod_cast hMN
      have h1 : (M i : ℝ) / N i ≤ 1 := by
        first
          | (rw [div_le_iff₀ hNposR]; linarith)
          | exact (div_le_one hNposR).2 hMNR
          | (rw [div_le_iff hNposR]; linarith)
      linarith
    · have hMY : (M i : ℝ) ≤ Y := by exact_mod_cast Nat.le_of_not_lt h
      have hLN : (L : ℝ) ≤ N i := by exact_mod_cast hL i
      have hdiff : 0 ≤ (Y:ℝ) / L - (M i : ℝ) / N i := by
        rw [div_sub_div _ _ hLposR.ne' hNposR.ne']
        apply div_nonneg
        · nlinarith [mul_nonneg (sub_nonneg.2 hMY) hLposR.le,
            mul_nonneg (sub_nonneg.2 hLN) (Nat.cast_nonneg (α := ℝ) Y)]
        · positivity
      linarith
  -- Step 2: add up the terms
  have hsum : ∑ i, (M i : ℝ) / N i
      ≤ ∑ i, ((Y : ℝ) / L + (if Y < M i then (1:ℝ) else 0)) :=
    Finset.sum_le_sum fun i _ => hterm i
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
    Finset.sum_boole] at hsum
  -- Step 3: count the indices with Y < M i
  have hcount : (univ.filter fun i => Y < M i).card ≤ F * (T.card * (U / Y + 1)) := by
    have hmaps : ∀ i ∈ (univ.filter fun i => Y < M i),
        (M i, N i / M i) ∈ T ×ˢ range (U / Y + 1) := by
      intro i hi
      have hi' := (Finset.mem_filter.mp hi).2
      rw [Finset.mem_product, Finset.mem_range]
      refine ⟨hT i, ?_⟩
      have hk : N i / M i ≤ U / Y := by
        have hle : N i / M i * Y ≤ U :=
          calc N i / M i * Y ≤ N i / M i * M i := Nat.mul_le_mul le_rfl hi'.le
            _ ≤ N i := Nat.div_mul_le_self _ _
            _ ≤ U := hU i
        first
          | exact (Nat.le_div_iff_mul_le hYpos).2 hle
          | exact (Nat.le_div_iff_mul_le' hYpos).2 hle
      omega
    rw [Finset.card_eq_sum_card_fiberwise hmaps]
    calc ∑ p ∈ T ×ˢ range (U / Y + 1),
          ((univ.filter fun i => Y < M i).filter fun i => (M i, N i / M i) = p).card
        ≤ ∑ p ∈ T ×ˢ range (U / Y + 1), F := by
          apply Finset.sum_le_sum
          intro p _
          calc ((univ.filter fun i => Y < M i).filter fun i => (M i, N i / M i) = p).card
              ≤ (univ.filter fun i => N i = p.1 * p.2).card := by
                apply Finset.card_le_card
                intro i hi
                rw [Finset.mem_filter] at hi ⊢
                refine ⟨Finset.mem_univ _, ?_⟩
                rw [← hi.2]
                exact (Nat.mul_div_cancel' (hdvd i)).symm
            _ ≤ F := hF _
      _ = F * (T.card * (U / Y + 1)) := by
          rw [Finset.sum_const, Finset.card_product, Finset.card_range, smul_eq_mul]
          ring
  -- Step 4: cast to ℝ and finish
  have hcountR : (((univ.filter fun i => Y < M i).card : ℕ) : ℝ)
      ≤ (F : ℝ) * ((T.card : ℝ) * ((U / Y + 1 : ℕ) : ℝ)) := by
    exact_mod_cast hcount
  linarith
