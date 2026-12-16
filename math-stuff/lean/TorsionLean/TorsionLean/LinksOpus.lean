import Mathlib
import TorsionLean.Expected
import TorsionLean.CoreOpus

/-!
# Link for the second (machine-generated) proof of `torsion_core`

`Core.lean` (hand proof) and `CoreOpus.lean` (proved by claude-opus-5-5 via `agy`, see
`notes/leanverify-pilot.md`) declare the *same* name `torsion_core`, so they cannot be imported
into one module.  This file therefore links the machine-generated proof to the **same**
independently elaborated claim `Expected.torsion_core` that `Links.lean` uses for the hand proof.
Both proofs inhabiting one `Prop` is exactly the check that the two are proofs of the same theorem,
without anyone comparing statements by eye.
-/

namespace LinksOpus

theorem torsion_core : Expected.torsion_core.{u} := by
  intro ι _ N M T L U Y F hLpos hYpos hL hU hdvd hT hF
  classical
  exact _root_.torsion_core N M T L U Y F hLpos hYpos hL hU hdvd hT hF

end LinksOpus

#print axioms LinksOpus.torsion_core
