# sa-lean-link — statement-drift hardening of the Lean formalization

Branch `prove/sa-lean-link`. Pattern adopted from kzoacn/math (`notes/priors-2026-12-16.md` §3):
the intended claim is written as a standalone `Prop` in a file that **does not import the proof**,
and a separate links file proves `theorem X : Expected.X := <our proof constant>`. The kernel then
certifies that the real proof inhabits the independently elaborated claim, so statement drift is
impossible by construction rather than merely unlikely under a manual audit.

## Files

| file | lines | role |
|---|---|---|
| `lean/TorsionLean/TorsionLean/Expected.lean` | 377 | 13 `Prop`s + 12 non-vacuity `example`s. **Imports only `Mathlib`.** |
| `lean/TorsionLean/TorsionLean/Links.lean` | 109 | 13 links against `Core.lean`, `SimplexBound`, `BarrierPigeonhole`, `DickmanLogBound`, `BarrierOptimisation` |
| `lean/TorsionLean/TorsionLean/LinksOpus.lean` | 25 | the same `Expected.torsion_core`, linked to the machine-generated proof in `CoreOpus.lean` |

A third file is needed because `Core.lean` and `CoreOpus.lean` both declare the root name
`torsion_core`; Lean refuses to import both into one module (verified: `environment already contains
'torsion_core._proof_1_1'`). Both proofs are linked to the *same* `Prop`, which is itself the check
that the hand proof and the Opus proof prove the same theorem.

Each `Prop` was written from the informal source — torsion D2 Theorem 1 (counting core) and D3
Lemma 3.2(1); conjC D3 Theorem C1's proof and Lemma 5(1)/(2); Prop 3 of
`notes/spotcheck-sa-grh-g3.md`; the `eps`-form recorded in `notes/spotcheck-sa-lean-c1.md` — not by
copying our Lean statements.

Compile: `export PATH=$HOME/.elan/bin:$PATH; cd lean/TorsionLean && lake env lean TorsionLean/<f>.lean`.
All three files compile with exit 0 and **zero warnings**. `grep -c 'sorry\|admit\|native_decide'`
is 0 in all three. (Build note: the worktree's `.lake/packages` is a symlink to the main checkout's
prebuilt Mathlib; `.lake/build` is local to the worktree, so nothing is written into the main tree.)

## Per-theorem results

Axioms below are `#print axioms` on the **link** theorem, which transitively covers the proof
constant it is built from.

| # | theorem | link typechecks | axioms | non-vacuity witness |
|---|---|---|---|---|
| 1 | `torsion_core` (Core.lean, hand proof) | **yes** | `[propext, Classical.choice, Quot.sound]` | `ι = Fin 2`, `N ≡ 12`, `M ≡ 4`, `T = {4}`, `L = U = 12`, `Y = 2`, `F = 2`; example also proves `0 < ∑ M i / N i`, so `ι` is not empty and the conclusion is not `0 ≤ RHS` |
| 1b | `torsion_core` (CoreOpus.lean, Opus proof) | **yes** | `[propext, Classical.choice, Quot.sound]` | same `Prop`, same witness |
| 2 | `simplex_card_le` | **yes** (5-line specialisation, see M2) | `[propext, Classical.choice, Quot.sound]` | `R = 2`, `M = 3`, `S = {(1,2)}` — nonempty, and on the simplex boundary (`∑ = 3 = M`) |
| 3 | `relations_le_sum_erase` | **yes** | `[propext, Classical.choice, Quot.sound]` | 2 sides, 4 elements, `Y ≡ 1`, `Ic ≡ 2`; example also proves `0 < Ic a - 1`, so the conclusion is the attained `1 ≤ 1`, not a vacuous `0 ≤ _` |
| 4 | `barrier_pigeonhole` | **yes** | `[propext, Classical.choice, Quot.sound]` | `Y ≡ 1`, `K ≡ 1`, `U ≡ 1`, `i₁ = 0`; `∑ U = 2 < 4 = ∑ K`, so the relations-vs-unknowns hypothesis bites |
| 5 | `barrier_pigeonhole_C1` | **yes** | `[propext, Classical.choice, Quot.sound]` | `Y ≡ 1`, `Ic ≡ 2`, `U ≡ 1`; `∑ U = 2 < 4 = ∑ (Ic a - 1)` |
| 6 | `log_factorial_ge` | **yes** (see M3) | `[propext, Classical.choice, Quot.sound]` | `k = 3`, where `k log k - k > 0` (needs `e < 3`), so the inequality is a real constraint, not a nonpositive bound on a nonnegative quantity |
| 7 | `dickman_log_lower` | **yes** | `[propext, Classical.choice, Quot.sound]` | `ρ ≡ 1/24`, `u = 4`: the factorial hypothesis `ρ u ≤ 1/⌊u⌋!` holds with **equality** (extremal case) |
| 8 | `rho_le_inv_factorial` | **yes** (see M4) | `[propext, Classical.choice, Quot.sound]` | `ρ ≡ 0` — satisfiable but **degenerate**; see M5 |
| 9 | `dickman_log_lower_of_integral_eq` | **yes** | `[propext, Classical.choice, Quot.sound]` | **none exhibited**; see M5 |
| 10 | `smoothness_axiom_to_log_bound` | **yes** | `[propext, Classical.choice, Quot.sound]` | `ρ ≡ 1/24`, `u = 4`, `E = 24`, `P = 1`, `C = 1/10`, `G = 1` — both absorption parameters nonzero |
| 11 | `barrier_cube_bound` | **yes** | `[propext, Classical.choice, Quot.sound]` | `(e,β,u,n,L,α,eps) = (100,5,4,4,2,1,**0**)`. `eps = 0`, not the degenerate `eps = 1` (which would collapse the conclusion to `0 ≤ e³`); `α√(en)/β ≤ u` holds with equality (`20/5 = 4`) |
| 12 | `absorption_bridge` | **yes** | `[propext, Classical.choice, Quot.sound]` | `u = exp 7` (so `log u = 7` exactly), `β = logP = 1`, `C = 0`, `G = 1`, `δ = 3/10`, `e = 5 exp 7`. **`1 - 3δ = 1/10 > 0`**, so the conclusion is a genuine lower bound, not "bounded below by a nonpositive quantity"; the chain hypothesis holds with equality |
| 13 | `barrier_cube_bound_absorbed` | **yes** | `[propext, Classical.choice, Quot.sound]` | composed witness: `α = n = 1`, `L = 3`, `β = logP = 1`, `u = exp 7`, `e = 5 exp 7`, `C = 0`, `G = 1`, `δ = 3/10` (again `1 - 3δ = 1/10 > 0`) |

14 / 14 links typecheck (13 theorems + the second `torsion_core` proof), all on the first attempt,
all on the three standard axioms only. No custom axioms anywhere.

## The harness has teeth (drift test)

A links file that typechecks is only meaningful if a *wrong* claim would fail. Two deliberate
perturbations were tried against the real proof constants:

* `16 α²/9 → 17 α²/9` in `barrier_cube_bound` → `error: Type mismatch ... has type 16 * alpha ^ 2 / 9 * ... but is expected to have type 17 * alpha ^ 2 / 9 * ...`
* `Nat.choose (M+R) R → Nat.choose (M+R) (R+1)` in `simplex_card_le` → `error: Application type mismatch`

Both rejected. The pattern detects constant-level drift, which is exactly the failure mode the
manual statement audit was protecting against.

## Mismatches found between the informal claim and our Lean statements

None of these is a weakening of a headline result, but all four are real differences and are
recorded rather than absorbed silently.

**M1 — gratuitous `DecidableEq` hypotheses.** Our `torsion_core` assumes `[DecidableEq ι]` and our
`barrier_pigeonhole_C1` assumes `[DecidableEq σ]`; neither informal claim mentions decidability, and
neither statement needs it (the `filter` in `torsion_core`'s fibre hypothesis is decided by `ℕ`'s
equality, and `barrier_pigeonhole_C1` never writes `erase`). `Expected` states both **without** the
instance, so the links prove strictly stronger claims; the instance is discharged inside the link by
`classical`. (`relations_le_sum_erase` and `barrier_pigeonhole` keep `[DecidableEq σ]` because
`Finset.univ.erase i₁` cannot be written without it — there it is not an extra assumption.)

**M2 — `simplex_card_le` is tied to one `Finset` representation.** Our statement bounds the card of
`filter (∑ e i ≤ M) (piFinset fun _ => range (M+1))`; the informal claim bounds *any* family of
exponent vectors with coordinate sum ≤ M (it is applied to the exponent vectors of the `y`-smooth
`n ≤ Z`, which are not literally that `Finset`). `Expected.simplex_card_le` states the
representation-free form, and the link derives it from our theorem alone in five lines (the
`e i ≤ M` cut in the `piFinset` is redundant, being implied by the sum bound, so nothing is lost).
This is a representation artefact, not drift, but it does mean the bare Lean statement is narrower
than the lemma as used.

**M3 — `log_factorial_ge` is non-strict where the source is strict.** conjC D3 Lemma 5(1) asserts
`ln(k!) > k ln k - k` (from `e^k > k^k/k!`); our Lean proves only `k log k - k ≤ log (k!)`. Our
constant therefore does **not** inhabit the strict claim. `Expected.log_factorial_ge` is stated
non-strictly with an explicit comment saying so. The weakening is in the harmless direction and the
Dickman chain only consumes `≤`; the strict form is reachable from the same Mathlib input
(`Stirling.le_log_factorial_stirling` has slack `log(2πk)/2 > 0`) if it is ever wanted.

**M4 — the `ρ ≤ 1` hypothesis is carried, as instructed.** `rho_le_inv_factorial` and
`dickman_log_lower_of_integral_eq` assume `∀ v ≥ 0, ρ v ≤ 1`, which the informal Lemma 5(1)(a)
asserts parenthetically with a derivation that does not go through (`notes/spotcheck-sa-lean-c1.md`).
`Expected` states both `Prop`s **with** that hypothesis and says explicitly why. Local integrability,
used silently by the informal proof when it bounds the integral, is likewise explicit.

**M5 — new finding: the Dickman non-vacuity gap is worse than "one soft spot".** The spotcheck noted
that the existing witness (`ρ ≡ 1/2`) shows the hypotheses of `dickman_log_lower` are consistent but
is not the genuine `ρ`. Exhibiting witnesses for the *integral-equation* theorems makes the gap
precise:
* `rho_le_inv_factorial`: the only witness we can write is `ρ ≡ 0`. A constant `ρ ≡ c` forces
  `u·c = c` for all `u ≥ 1`, hence `c = 0`; a nonconstant solution of `u ρ(u) = ∫_{u-1}^u ρ` is (a
  multiple of) Dickman's function, which Mathlib does not define. At `ρ ≡ 0` the conclusion is the
  trivial `0 ≤ 1/k!`.
* `dickman_log_lower_of_integral_eq` additionally assumes `0 < ρ u`, which `ρ ≡ 0` fails, so **no
  witness is exhibited for it at all**.

To be precise about what this does and does not mean: the hypothesis sets are mathematically
consistent — the true Dickman function satisfies all of them — so the theorems are not vacuous. But
nothing machine-checked demonstrates that, so their non-vacuity rests on the same human argument the
rest of the Dickman file already rests on. Closing it needs `ρ` itself in Mathlib (or a construction
of it), which is a real piece of work and is the right next target for this file.

## Net

Wall I's counting core (both proofs) and Wall II's pigeonhole, Dickman log bound, absorption bridge
and optimisation are now pinned to independently elaborated statements; the statement audit is no
longer the thing standing between us and statement drift. Four differences between the informal
claims and our Lean statements were found and are listed above; none weakens a headline result, and
two of them (M1, M2) were removed outright by stating `Expected` the stronger way and proving it.
