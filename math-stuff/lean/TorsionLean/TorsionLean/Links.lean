import Mathlib
import TorsionLean.Expected
import TorsionLean.Core
import TorsionLean.SimplexBound
import TorsionLean.BarrierPigeonhole
import TorsionLean.DickmanLogBound
import TorsionLean.BarrierOptimisation

/-!
# Links: our proof constants inhabit the independently elaborated claims

Each theorem below has the shape `theorem <name> : Expected.<name> := <our proof constant>`.
`Expected.lean` imports only Mathlib, so the claims were elaborated without seeing the proofs; the
kernel therefore certifies that each real proof proves the intended statement.  Anything that failed
to typecheck here would be a genuine statement mismatch (see `paths/sa-lean-link/REPORT.md`).

Two kinds of glue appear, and **neither** changes the mathematical content:
* `classical` — our `torsion_core` and `barrier_pigeonhole_C1` carry a `DecidableEq` instance
  argument that the informal claim does not; it is discharged from `Classical.decEq`, so the
  `Expected` versions are stated without it (strictly stronger than our Lean statements);
* the `simplex_card_le` link specialises `Expected`'s "any family of exponent vectors in the
  simplex" form to our concrete `Finset`, using only our theorem as the engine.

`TorsionLean/LinksOpus.lean` links the second (machine-generated) proof of `torsion_core`; it must
be a separate file because `Core.lean` and `CoreOpus.lean` declare the same name.
-/

namespace Links

/-! ## Wall I -/

theorem torsion_core : Expected.torsion_core.{u} := by
  intro ι _ N M T L U Y F hLpos hYpos hL hU hdvd hT hF
  classical
  exact _root_.torsion_core N M T L U Y F hLpos hYpos hL hU hdvd hT hF

theorem simplex_card_le : Expected.simplex_card_le := by
  intro R M S hS
  refine le_trans (Finset.card_le_card ?_) (_root_.simplex_card_le R M)
  intro e he
  refine Finset.mem_filter.mpr ⟨Fintype.mem_piFinset.mpr (fun i => ?_), hS e he⟩
  have hi : e i ≤ ∑ j, e j :=
    Finset.single_le_sum (f := e) (fun j _ => Nat.zero_le (e j)) (Finset.mem_univ i)
  have := hS e he
  simp only [Finset.mem_range]
  omega

/-! ## Wall II: pigeonhole -/

theorem relations_le_sum_erase : Expected.relations_le_sum_erase.{u, v} :=
  fun Y Ic i₁ hY hIc => _root_.relations_le_sum_erase Y Ic i₁ hY hIc

theorem barrier_pigeonhole : Expected.barrier_pigeonhole.{u, v} :=
  fun Y K U i₁ hpoint hU hrel => _root_.barrier_pigeonhole Y K U i₁ hpoint hU hrel

theorem barrier_pigeonhole_C1 : Expected.barrier_pigeonhole_C1.{u, v} := by
  intro α σ _ _ Y Ic U i₁ hY hIc hU hrel
  classical
  exact _root_.barrier_pigeonhole_C1 Y Ic U i₁ hY hIc hU hrel

/-! ## Wall II: Dickman -/

theorem log_factorial_ge : Expected.log_factorial_ge :=
  fun k hk => _root_.log_factorial_ge k hk

theorem dickman_log_lower : Expected.dickman_log_lower :=
  fun ρ u hu hpos hρ => _root_.dickman_log_lower ρ u hu hpos hρ

theorem rho_le_inv_factorial : Expected.rho_le_inv_factorial :=
  fun ρ hint hle1 heq => _root_.rho_le_inv_factorial ρ hint hle1 heq

theorem dickman_log_lower_of_integral_eq : Expected.dickman_log_lower_of_integral_eq :=
  fun ρ hint hle1 heq u hu hpos =>
    _root_.dickman_log_lower_of_integral_eq ρ hint hle1 heq u hu hpos

theorem smoothness_axiom_to_log_bound : Expected.smoothness_axiom_to_log_bound :=
  fun ρ u E P C G hu hE hP hpos hρ hax =>
    _root_.smoothness_axiom_to_log_bound ρ u E P C G hu hE hP hpos hρ hax

/-! ## Wall II: optimisation -/

theorem barrier_cube_bound : Expected.barrier_cube_bound :=
  fun e beta u n L alpha eps he hb hn hL ha heps hu hlogu hchain =>
    _root_.barrier_cube_bound e beta u n L alpha eps he hb hn hL ha heps hu hlogu hchain

theorem absorption_bridge : Expected.absorption_bridge :=
  fun e beta logP u C G delta hu hb hd hlogP hG hCu hC hchain =>
    _root_.absorption_bridge e beta logP u C G delta hu hb hd hlogP hG hCu hC hchain

theorem barrier_cube_bound_absorbed : Expected.barrier_cube_bound_absorbed :=
  fun e beta logP u n L alpha C G delta he hb hn hL ha hd0 hd1 hu hlogu hlogP hG hCu hC hchain =>
    _root_.barrier_cube_bound_absorbed e beta logP u n L alpha C G delta
      he hb hn hL ha hd0 hd1 hu hlogu hlogP hG hCu hC hchain

end Links

#print axioms Links.torsion_core
#print axioms Links.simplex_card_le
#print axioms Links.relations_le_sum_erase
#print axioms Links.barrier_pigeonhole
#print axioms Links.barrier_pigeonhole_C1
#print axioms Links.log_factorial_ge
#print axioms Links.dickman_log_lower
#print axioms Links.rho_le_inv_factorial
#print axioms Links.dickman_log_lower_of_integral_eq
#print axioms Links.smoothness_axiom_to_log_bound
#print axioms Links.barrier_cube_bound
#print axioms Links.absorption_bridge
#print axioms Links.barrier_cube_bound_absorbed
