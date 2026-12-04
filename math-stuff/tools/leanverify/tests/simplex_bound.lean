import Mathlib

/- Lemma 3.2 (torsion r3, draft D3), finite core: the simplex count.
   If every n in a finite set F of positive integers factors as a product of primes drawn from a fixed
   list of R primes, each at least 2, and n ≤ 2^M, then the exponent vector of n lies in the simplex
   {e ∈ ℕ^R : ∑ e i ≤ M}.  Hence #F ≤ #{e : ∑ e i ≤ M} = C(M+R, R).
   Here, abstractly: an injection from F into that simplex bounds #F by the binomial coefficient. -/

open Finset

theorem simplex_card_le (R M : ℕ) :
    (Finset.filter (fun e : Fin R → ℕ => ∑ i, e i ≤ M)
      (Fintype.piFinset fun _ => Finset.range (M + 1))).card ≤ Nat.choose (M + R) R := by
  sorry
