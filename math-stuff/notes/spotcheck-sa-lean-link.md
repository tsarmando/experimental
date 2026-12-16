# Claude spot-check — sa-lean-link: 14 links typecheck. One agent claim REFUTED by me.

Branch prove/sa-lean-link @ 7dd016a. Adopts the separate-elaboration pattern learned from kzoacn/math:
`Expected.lean` imports Mathlib ONLY and restates each claim re-derived from the informal source; `Links.lean`
/ `LinksOpus.lean` prove `Expected.X := <our proof constant>`. Statement drift is now impossible by
construction rather than caught by my eye. 14 links typecheck, zero `sorry`, all on
`[propext, Classical.choice, Quot.sound]`.

**The drift test has teeth** (the part that makes this worth having): perturbing the constant 16 → 17 and
`choose (M+R) R` → `(R+1)` are both REJECTED by the kernel. So the links are load-bearing, not decorative.

**Three differences found, all benign or improvements**
- Gratuitous `DecidableEq` hypotheses and `simplex_card_le`'s Finset-specific form: `Expected` states them
  *stronger*, and our proofs still inhabit the stronger Props. Good.
- `log_factorial_ge` is non-strict in our Lean where the source draft is strict. Noted, harmless downstream.

**The fourth claim I checked myself and it is WRONG as stated.** The agent reported the Dickman soft spot is
"worse than recorded — `rho_le_inv_factorial` admits only `ρ ≡ 0`". That would make the theorem vacuous. It is
not true. The hypotheses are `ρ` interval-integrable, `ρ(v) ≤ 1` for `v ≥ 0`, and
`u·ρ(u) = ∫_{u−1}^{u} ρ` for `u ≥ 1` — and **the genuine Dickman function satisfies all three**: that integral
equation is exactly the integrated form of `u ρ'(u) = −ρ(u−1)` with `ρ ≡ 1` on `[0,1]`.
I built ρ numerically from the recurrence and checked: ρ(2) = 0.30684 (known 0.306853), ρ(3) = 0.04859
(known 0.048608), and the integral equation holds to 8e-14 at u = 1, 1.1e-5 at u = 1.5, 2.8e-5 at u = 2.
(My check degrades at u ≥ 4 — 2.5e-3, then 47% at u = 6 — which is my crude Euler integration losing precision
where ρ ~ 1e-5, not a violation.) The conclusion also holds: ρ(2) ≤ 1/2!, ρ(3) ≤ 1/3!, ρ(4) ≤ 1/4!.

**What IS true is the weaker claim**, which the agent also made: there is **no exhibitable witness in Lean**,
because Mathlib has no Dickman function, so a non-vacuity `example` cannot be constructed without formalising
it. That is a limitation of the *evidence*, not vacuity of the *theorem*. The two must not be conflated —
"I could not exhibit a model" and "no model exists" are different statements, and only the second would be
damaging.

**Net:** our Dickman file is conditional on hypotheses that the real Dickman function provably satisfies, with
the formal witness outstanding. I am leaving the STATUS wording as "modulo an explicit ρ ≤ 1 hypothesis" —
accurate — rather than downgrading it.
