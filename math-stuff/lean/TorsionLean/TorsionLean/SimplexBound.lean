import Mathlib

open Finset

def simplexSet (R M : ℕ) : Finset (Fin R → ℕ) :=
  Finset.filter (fun e : Fin R → ℕ => ∑ i, e i ≤ M)
    (Fintype.piFinset fun _ => Finset.range (M + 1))

lemma mem_simplexSet {R M : ℕ} (e : Fin R → ℕ) :
    e ∈ simplexSet R M ↔ ∑ i, e i ≤ M := by
  unfold simplexSet
  rw [Finset.mem_filter, Fintype.mem_piFinset]
  constructor
  · exact fun h => h.2
  · intro h
    refine ⟨fun i => ?_, h⟩
    simp only [Finset.mem_range]
    have := Finset.single_le_sum (f := e) (fun j _ => Nat.zero_le (e j)) (Finset.mem_univ i)
    omega

theorem simplexSet_card_le (R M : ℕ) :
    (simplexSet R M).card ≤ Nat.choose (M + R) R := by
  induction R generalizing M with
  | zero =>
    rw [Nat.choose_zero_right]
    unfold simplexSet
    refine (Finset.card_filter_le _ _).trans ?_
    simp [Fintype.card_piFinset]
  | succ R ih =>
    induction M with
    | zero =>
      unfold simplexSet
      refine (Finset.card_filter_le _ _).trans ?_
      simp [Fintype.card_piFinset]
    | succ M ihM =>
      have hsub : simplexSet (R + 1) (M + 1) ⊆
          (simplexSet R (M + 1)).image
            (fun t : Fin R → ℕ => (Fin.cons (0 : ℕ) t : Fin (R + 1) → ℕ)) ∪
          (simplexSet (R + 1) M).image
            (fun e : Fin (R + 1) → ℕ =>
              (Fin.cons (e 0 + 1) (fun i : Fin R => e i.succ) : Fin (R + 1) → ℕ)) := by
        intro e he
        rw [mem_simplexSet, Fin.sum_univ_succ] at he
        rw [Finset.mem_union, Finset.mem_image, Finset.mem_image]
        rcases Nat.eq_zero_or_pos (e 0) with h0 | h0
        · left
          refine ⟨fun i => e i.succ, ?_, ?_⟩
          · simp only [mem_simplexSet]
            omega
          · funext i
            cases i using Fin.cases <;> simp <;> omega
        · right
          refine ⟨(Fin.cons (e 0 - 1) (fun i : Fin R => e i.succ) : Fin (R + 1) → ℕ), ?_, ?_⟩
          · simp only [mem_simplexSet, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ]
            omega
          · funext i
            cases i using Fin.cases <;> simp <;> omega
      calc (simplexSet (R + 1) (M + 1)).card
          ≤ (simplexSet R (M + 1)).card + (simplexSet (R + 1) M).card :=
            (Finset.card_le_card hsub).trans
              ((Finset.card_union_le _ _).trans
                (Nat.add_le_add Finset.card_image_le Finset.card_image_le))
        _ ≤ Nat.choose (M + 1 + R) R + Nat.choose (M + (R + 1)) (R + 1) :=
            Nat.add_le_add (ih (M + 1)) ihM
        _ = Nat.choose (M + 1 + (R + 1)) (R + 1) := by
            rw [show M + 1 + (R + 1) = (M + R + 1) + 1 by omega,
              show M + 1 + R = M + R + 1 by omega,
              show M + (R + 1) = M + R + 1 by omega]
            exact (Nat.choose_succ_succ (M + R + 1) R).symm

theorem simplex_card_le (R M : ℕ) :
    (Finset.filter (fun e : Fin R → ℕ => ∑ i, e i ≤ M)
      (Fintype.piFinset fun _ => Finset.range (M + 1))).card ≤ Nat.choose (M + R) R := by
  exact simplexSet_card_le R M
