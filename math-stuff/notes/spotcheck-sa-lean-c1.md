# Claude spot-check — sa-lean-c1: Wall II's counting core is now machine-checked. VERIFIED.

Branch prove/sa-lean-c1 @ 72b13e2. I re-ran every check myself rather than relaying the agent's report.

**Compilation (my run, not theirs).** Three files, 83 + 196 + 149 lines, all compile under `lake env lean`
on Lean v4.37 + Mathlib. `grep -c 'sorry\|admit\|native_decide'` = 0 in all three.

**Axioms (my run).** All **11** theorems report exactly `[propext, Classical.choice, Quot.sound]` — Lean's
three standard axioms, nothing extra.

**Statement audit — the check that matters.** I read each statement against the informal source:
- `barrier_pigeonhole` / `_C1`: faithful. Hypotheses are the indicator bound (Y i a ≤ 1), the pointwise
  bound Ic a ≤ Σ_i Y i a (valid however the tested subset was chosen, even adaptively), one unknown per side
  (1 ≤ U i), and relations > unknowns. Conclusion: ∃ i ≠ i₁ with U i < Σ_a Y i a. That is exactly C1's
  pigeonhole step. Nice detail: ℕ-subtraction in `Ic a - 1` truncates at 0, which models max(0, |I(a)|−1)
  correctly and for free.
- `barrier_cube_bound`: the clean algebraic form I authorised, with `eps` absorbing the o(1) and `L` playing
  ln n: from u ≥ α√(en)/β, log u ≥ (1−eps)L/3, e ≥ (1−eps)(β + u log u), it concludes
  16α²/9 · (1−eps)^6 · n · L² ≤ e³. Matches Lemma 5(2) as eps → 0.
- **Vacuity check (the real risk).** `eps = 1` would make the conclusion `0 ≤ e³`, trivially true. Their
  non-vacuity example uses **eps = 0** — the strongest case — with (e,β,u,n,L,α) = (100, 10, e¹, 1, 1, 1).
  I verified those satisfy all three hypotheses. So the theorem is not vacuous and not trivially satisfied.
- **Constant tightness, verified independently.** At eps = 0 the optimum is β = √C with C = α√(en)L/3, giving
  e = 2√C and hence e³ = 16α²nL²/9 *exactly*. I computed β + u·log u / e at three parameter sets: ratio
  1.000000 each time. The Lean constant is the true optimum, not a weakened one.

**A real gap the agent found in the source draft.** Lemma 5(1)'s parenthetical derivation of ρ ≤ 1 does not go
through as written. It is now an explicit hypothesis, so the Lean chain is
[ρ ≤ 1 assumed] → ρ ≤ 1/⌊u⌋! → log(1/ρ) > u log u − 2u. Honest and correctly flagged, but note the
consequence: **the Dickman file is conditional on an unproven-in-Lean property of ρ.** ρ ≤ 1 is true, but it
needs a real argument. Their non-vacuity witness is the constant function 1/2, which shows the hypotheses are
consistent but does *not* exhibit the genuine Dickman function. Recorded as the one soft spot here.

**Net:** Wall II's counting core (pigeonhole + Dickman log bound + optimisation + the absorption bridge) is
machine-checked, modulo that one hypothesis. Wall I had two lemmas checked; Wall II now has nine.
