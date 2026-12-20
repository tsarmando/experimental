# sa-lean-c1 — Lean 4 formalization of the counting core of the Wall II barrier (Theorem C1)

Branch `prove/sa-lean-c1`. Lean v4.37.0-rc1 + Mathlib (`lean/TorsionLean`), compiled with
`lake env lean`. **No independent-family (Gemini) check was possible — `agy` quota exhausted.**
Instead I ran a separate adversarial pass over my own statements (see "Adversarial pass" below),
including explicit **non-vacuity examples** in Lean for every hypothesis set, and an independent
numerical tightness check of the constant.

Files (all standalone, `import Mathlib`, same style as `Core.lean` / `SimplexBound.lean`: an
abstract finite/real statement with the deep analytic inputs as explicit hypotheses):

| file | theorems |
|---|---|
| `lean/TorsionLean/TorsionLean/BarrierPigeonhole.lean` | `relations_le_sum_erase`, `barrier_pigeonhole`, `barrier_pigeonhole_C1` |
| `lean/TorsionLean/TorsionLean/DickmanLogBound.lean` | `log_factorial_ge`, `dickman_log_lower`, `smoothness_axiom_to_log_bound`, `rho_le_inv_factorial`, `dickman_log_lower_of_integral_eq` |
| `lean/TorsionLean/TorsionLean/BarrierOptimisation.lean` | `barrier_cube_bound`, `absorption_bridge`, `barrier_cube_bound_absorbed` |

Global evidence (full log in `out/final-compile.log`):

* all three files compile with `lake env lean`, exit 0, **zero warnings**;
* `grep -c sorry` = **0** in each file; also 0 occurrences of `admit`, `native_decide`, `axiom`;
* every theorem's `#print axioms` is exactly `[propext, Classical.choice, Quot.sound]`.

Build note: this worktree's `.lake/packages` is a symlink to the prebuilt Mathlib in the main
checkout (`/home/armando/claude-scratch/factoring-in-p/lean/TorsionLean/.lake/packages`);
`lake-manifest.json` is byte-identical between the two, so the same Mathlib revision
(`31ce06ea`) is used. `.lake/` is gitignored.

---

## 1. Pigeonhole step of Theorem C1 — `barrier_pigeonhole_C1` (+ 2 supporting lemmas)

(a) Compiles. (b) `sorry` count 0. (c) Axioms:

```
'relations_le_sum_erase' depends on axioms: [propext, Classical.choice, Quot.sound]
'barrier_pigeonhole'     depends on axioms: [propext, Classical.choice, Quot.sound]
'barrier_pigeonhole_C1'  depends on axioms: [propext, Classical.choice, Quot.sound]
```

(d) **STATEMENT AUDIT.**

Lean (`barrier_pigeonhole_C1`, as elaborated):

```lean
theorem barrier_pigeonhole_C1 {α σ : Type*} [Fintype α] [Fintype σ] [DecidableEq σ]
    (Y : σ → α → ℕ) (Ic : α → ℕ) (U : σ → ℕ) (i₁ : σ)
    (hY : ∀ i a, Y i a ≤ 1)
    (hIc : ∀ a, Ic a ≤ ∑ i, Y i a)
    (hU : ∀ i, 1 ≤ U i)
    (hrel : ∑ i, U i < ∑ a, (Ic a - 1)) :
    ∃ i, i ≠ i₁ ∧ U i < ∑ a, Y i a
```

Informal (D3.draft.md, proof of Theorem C1): sides `1..r` sorted so `S_1 ≤ … ≤ S_r`;
`Y_i(a) = 𝟙{N_i(a) ≠ 0 is B_i-smooth} ∈ {0,1}`; `K(a) = ∑_i Y_i(a)`; `|I(a)| ≤ K(a)` however the
tested subset `T(a)` was chosen (even adaptively); pointwise
`max(0,|I(a)|-1) ≤ max(0,K(a)-1) ≤ ∑_{i≥2} Y_i(a)`; summing and invoking **(N3_r)**
`∑_a max(0,|I(a)|-1) > ∑_{i=1}^r π(B_i)` with `π(B_1) ≥ π(2) = 1` gives, by pigeonhole, some
`i* ∈ {2,…,r}` with `∑_a Y_{i*}(a) > π(B_{i*})`.

**Match: yes.** Dictionary: `α` = `𝒜`, `σ` = the used sides, `Ic a` = `|I(a)|`, `U i` = `π(B_i)`,
`i₁` = side 1 (the smallest-threshold side that gets dropped). `Ic a - 1` is ℕ-truncated
subtraction, i.e. literally `max(0, |I(a)| - 1)`; likewise `∑ i, U i` is over **all** sides, as in
(N3_r). `hU` is `π(B_i) ≥ π(2) = 1`, and `U i₁ ≥ 1` is exactly the informal
"since `π(B_1) ≥ 1 > 0`" that upgrades `∑_{i=1}^r` to `∑_{i≥2}`. The pointwise bound is *derived*
in Lean (`relations_le_sum_erase`) from `hY` and `hIc` rather than assumed, so the formalization
covers the whole pigeonhole step, not only its last line.

Hypotheses added / weakened, stated plainly:
* `hIc : |I(a)| ≤ ∑_i Y_i(a)` is a **hypothesis**, not derived — it is where "regardless of how
  `T(a)` was chosen, including adaptively" lives. This is the honest modelling boundary: adaptivity
  is not modelled in Lean, it is subsumed by this inequality.
* **The sorting `S_1 ≤ … ≤ S_r` is NOT formalized.** `i₁` is an arbitrary designated side. The
  sorting is not needed for the pigeonhole step; it is needed for the *next* step of C1
  (`2 S_{i*} ≥ S_1 + S_{i*}`), which is not formalized here.
* `r ≥ 2` is not assumed: it is implied by the hypotheses (if `σ = {i₁}` then `hrel` is
  contradictory), so the Lean statement is slightly more general.
* Nothing is weakened: `Y` is allowed to be any ℕ-valued function bounded by 1, so the `{0,1}`
  indicator case is covered.

Non-vacuity: an `example` in the file exhibits `σ = Fin 2`, `α = Fin 4`, `Y ≡ 1`, `Ic ≡ 2`, `U ≡ 1`
satisfying all four hypotheses.

---

## 2. Lemma 5(1) — `dickman_log_lower`, `rho_le_inv_factorial`, `dickman_log_lower_of_integral_eq`

(a) Compiles. (b) `sorry` count 0. (c) Axioms:

```
'log_factorial_ge'                 depends on axioms: [propext, Classical.choice, Quot.sound]
'dickman_log_lower'                depends on axioms: [propext, Classical.choice, Quot.sound]
'rho_le_inv_factorial'             depends on axioms: [propext, Classical.choice, Quot.sound]
'dickman_log_lower_of_integral_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'smoothness_axiom_to_log_bound'    depends on axioms: [propext, Classical.choice, Quot.sound]
```

(d) **STATEMENT AUDIT.**

```lean
theorem dickman_log_lower (ρ : ℝ → ℝ) (u : ℝ) (hu : 2 ≤ u)
    (hρpos : 0 < ρ u) (hρ : ρ u ≤ 1 / (Nat.factorial ⌊u⌋₊ : ℝ)) :
    u * Real.log u - 2 * u < Real.log (1 / ρ u)
```

Informal Lemma 5(1): "For all `u ≥ 0`, `ρ(u) ≤ 1/⌊u⌋!`; in particular
`ln(1/ρ(u)) > u ln u − 2u` for all `u ≥ 2`."

**Match: yes**, for the "in particular" half, in the abstract form the brief permits and the form
the main proof consumes: `ρ(u) ≤ 1/⌊u⌋!` is an explicit hypothesis. `⌊u⌋₊ = Nat.floor u = ⌊u⌋`
for `u ≥ 0`. `0 < ρ u` is an added hypothesis (needed to take `log`; true for Dickman's `ρ`, and
the informal proof establishes `ρ > 0` in the same breath). The inequality is strict, as informal.

Proof note: the informal chain goes `ln(1/ρ) ≥ ln⌊u⌋! > (u-1)(ln(u-1)-1) ≥ u ln u − u − ln u`.
My Lean proof uses the same `ln(k!) ≥ k ln k − k` (obtained from Mathlib's
`Stirling.le_log_factorial_stirling`, which is *stronger* than the informal `e^k > k^k/k!`) but
replaces the monotonicity-of-`x(ln x − 1)` step by a two-case elementary estimate
(`log u ≤ 2` / `log u > 2`) using only `log(1+1/k) ≤ 1/k` and `log k ≤ k − 1`. Same conclusion,
no additional hypotheses.

The first half of Lemma 5(1) is *also* formalized, conditionally:

```lean
theorem rho_le_inv_factorial (ρ : ℝ → ℝ)
    (hintegrable : ∀ a b : ℝ, IntervalIntegrable ρ volume a b)
    (hle1 : ∀ v : ℝ, 0 ≤ v → ρ v ≤ 1)
    (hint : ∀ u : ℝ, 1 ≤ u → u * ρ u = ∫ v in (u - 1)..u, ρ v) :
    ∀ k : ℕ, ∀ u : ℝ, (k : ℝ) ≤ u → ρ u ≤ 1 / (Nat.factorial k : ℝ)
```

Informal: "We prove `ρ(u) ≤ 1/k!` for all `u ≥ k` by induction on `k`… Taking `k = ⌊u⌋` gives
`ρ(u) ≤ 1/⌊u⌋!`." **Match: yes**, and the induction is exactly the informal one.

Hypotheses added, stated plainly — this is NOT a formalization of Dickman's `ρ` itself:
* `ρ` is an arbitrary function; the defining ODE is used only through its **integral-equation
  form** `u ρ(u) = ∫_{u-1}^u ρ` for `u ≥ 1` (the informal proof derives this equivalence from
  `ρ = 1` on `[0,1]` and `u ρ'(u) = −ρ(u−1)`; that derivation is **not** formalized).
* `ρ ≤ 1` on `[0,∞)` is **assumed**, not derived. The informal proof asserts it parenthetically
  ("`ρ(u) = (1/u)∫_{u-1}^u ρ` inductively keeps `ρ ≤ 1`"); I tried to formalize that induction and
  it does **not** go through as written — the induction step for `u ∈ (m, m+1]` needs the bound on
  `[u−1, u]`, which is not contained in `[0, m]`. The clean route is via monotonicity of `ρ`
  (`ρ' = −ρ(u−1)/u ≤ 0` given `ρ ≥ 0`), which needs `ρ ≥ 0` first. **This is a (small, standard,
  certainly true) gap in the write-up of Lemma 5(1), and it is now an explicit hypothesis rather
  than a hidden step.** Note the base case `k = 0` is the only place `hle1` is used.
* Local integrability of `ρ` is assumed (true: `ρ` is continuous).
* `ρ = 1` on `[0,1]` turned out **not** to be needed at all, so it is not a hypothesis.

`dickman_log_lower_of_integral_eq` composes the two: from integrability + `ρ ≤ 1` + the integral
equation + `0 < ρ u` + `u ≥ 2`, it concludes `log(1/ρ u) > u log u − 2u`.

### Bonus: the absorbed `(N2_r)` chain (Prop 3 of `notes/spotcheck-sa-grh-g3.md`)

```lean
theorem smoothness_axiom_to_log_bound (ρ : ℝ → ℝ) (u E P C G : ℝ)
    (hu : 2 ≤ u) (hEpos : 0 < E) (hPpos : 0 < P)
    (hρpos : 0 < ρ u) (hρ : ρ u ≤ 1 / (Nat.factorial ⌊u⌋₊ : ℝ))
    (haxiom : P < E * ρ u * Real.exp (C * (u + 1) + G)) :
    Real.log P + u * (Real.log u - C - 2 - G / u) - C < Real.log E
```

Informal Prop 3: "Weakening the axiom by an extra gain `exp(G)` turns Lemma 5's chain into
`e > ln π(B) + u(ln u − C₂ − 2 − G/u) − C₂`", derived from `π(B) < E·ρ(u)·e^{C₂(u+1)+G}` and
`ln(1/ρ(u)) > u ln u − 2u`. **Match: yes, verbatim** (`P = π(B)`, `e = log E`, `C = C₂`).
`G = 0` recovers the original Lemma 5(2) chain, so the absorption generalisation is built in from
the start, as asked. The `(N2_r)` axiom itself is of course a hypothesis — it is the model's
heuristic.

---

## 3. Optimisation core of Lemma 5(2) — `barrier_cube_bound` (+ absorption)

(a) Compiles. (b) `sorry` count 0. (c) Axioms:

```
'barrier_cube_bound'          depends on axioms: [propext, Classical.choice, Quot.sound]
'absorption_bridge'           depends on axioms: [propext, Classical.choice, Quot.sound]
'barrier_cube_bound_absorbed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

(d) **STATEMENT AUDIT.** I proved the **clean algebraic inequality** form, not the asymptotic
`o(1)` form — the brief's second option. Precisely:

```lean
theorem barrier_cube_bound (e beta u n L alpha eps : ℝ)
    (hepos : 0 < e) (hbpos : 0 < beta) (hnpos : 0 < n) (hLpos : 0 < L)
    (halpha : 0 < alpha) (heps1 : eps ≤ 1)
    (hu : alpha * Real.sqrt (e * n) / beta ≤ u)
    (hlogu : (1 - eps) * L / 3 ≤ Real.log u)
    (he : (1 - eps) * (beta + u * Real.log u) ≤ e) :
    16 * alpha ^ 2 / 9 * (1 - eps) ^ 6 * n * L ^ 2 ≤ e ^ 3
```

Informal Lemma 5(2) endgame: from `S ≥ (α − o(1))√(en)`, `u = S/β`,
`ln u − (C₂+2) ≥ (1−o(1))(ln n)/3` and `e ≥ (1−o(1))β + (1−o(1))·α√(en)·ln n/(3β)`, AM-GM over
`β > 0` gives `e ≥ (2√α/√3 − o(1)) e^{1/4} n^{1/4}(ln n)^{1/2}`, hence
`e ≥ ((16α²/9)^{1/3} − o(1)) n^{1/3}(ln n)^{2/3}`.

**Match: yes, in cubed form with the `o(1)`s replaced by one explicit slack `eps`.** Precisely
what differs, stated plainly:

1. **Cubed conclusion.** `e^3 ≥ (16α²/9)(1−eps)^6 · n · L^2` instead of
   `e ≥ ((16α²/9)^{1/3} − o(1)) n^{1/3} L^{2/3}`. For `e, n, L > 0` these are equivalent up to how
   the slack is written; `eps = 0` gives exactly `e^3 ≥ (16α²/9) n L^2`, i.e. the informal
   constant `(16α²/9)^{1/3}` with no loss. I chose the cubed form to avoid `rpow`.
2. **`L` is an abstract positive real** standing for `log n`; no relation between `L` and `n` is
   assumed or used. That makes the statement more general, not weaker.
3. **The `o(1)`s become `(1−eps)`**, appearing in both `hlogu` and `he`, and the conclusion loses
   exactly `(1−eps)^6`. No asymptotic bookkeeping is formalized.
4. `hu` is `u ≥ α√(en)/β`, i.e. the informal `S ≥ α√(en)` with `u = S/β`; the informal
   `(α − o(1))` is absorbed into `α`.
5. `hlogu` carries `ln u ≥ (1−o(1))(ln n)/3`; `he` carries
   `e ≥ (1−o(1))(β + u ln u)` — in the informal proof the latter comes from the `(N2_r)` chain plus
   `ln π(B) > (1−o(1))β` (Rosser–Schoenfeld `π(x) > x/ln x`). **Rosser–Schoenfeld is not
   formalized**; it enters as the hypothesis `hlogP` of `absorption_bridge`.
6. `0 ≤ eps` is **not** needed and is not a hypothesis (the statement is true for `eps < 0` too).
   `heps1 : eps ≤ 1` is needed.
7. **Not formalized** (all of these are the "deep analytic inputs" that the house style puts into
   hypotheses, and all live *before* this step in the informal proof): the reduction
   `e ≤ 2 n^{1/3}(ln n)^{2/3}`; the upper bound `β < 2.1 n^{1/3}(ln n)^{2/3}`; the lower bound
   `β > (α/60) n^{1/3}(ln n)^{2/3}`; the divergence `u → ∞`; and hence the *derivation* of
   `hlogu` from the model. What is formalized is exactly the AM-GM optimisation that converts
   those into the `L[1/3]` bound — the step that produces the constant.

Absorption, built in:

```lean
theorem absorption_bridge (e beta logP u C G delta : ℝ)
    (hupos : 0 < u) (hbeta : 0 ≤ beta) (hdelta : 0 ≤ delta)
    (hlogP : (1 - delta) * beta ≤ logP)
    (hG : G ≤ delta * (u * Real.log u))
    (hCu : (C + 2) * u ≤ delta * (u * Real.log u))
    (hC : C ≤ delta * (u * Real.log u))
    (he : logP + u * (Real.log u - C - 2 - G / u) - C ≤ e) :
    (1 - 3 * delta) * (beta + u * Real.log u) ≤ e
```

This is the Prop 3 statement "with `G = o(u ln u)` we get `G/u = o(ln u)`, the bracket stays
`(1−o(1)) ln u`, and C1/C2 survive with the same constants", made quantitative: each loss
(`(C+2)u`, `G`, `C`) is at most `δ·u log u`, and the conclusion is the `he` hypothesis of
`barrier_cube_bound` with `eps = 3δ`. `barrier_cube_bound_absorbed` is the composition, giving
`e^3 ≥ (16α²/9)(1−3δ)^6 n L^2` directly from the absorbed `(N2_r)` chain. So the generalisation
of `notes/spotcheck-sa-grh-g3.md` Prop 3 is part of the machine-checked result, as requested.

Non-vacuity: an `example` in the file exhibits `e = 100, β = 10, u = exp 1, n = L = α = 1, eps = 0`
satisfying every hypothesis of `barrier_cube_bound`.

---

## Adversarial pass (no independent-family check was available — `agy` quota exhausted)

1. **Contradictory hypotheses?** Checked in Lean: each of the three hypothesis sets has an explicit
   satisfying instance (`example`s in the files). So none of the three results is vacuous.
2. **Right direction?** All three conclusions are *lower* bounds on the cost exponent / the smooth
   count, i.e. barrier statements. Checked by reading the elaborated `#check` output, not the source.
3. **Is the constant right, or did I prove something weaker/stronger?** Independent numerical check
   (outside Lean): at the AM-GM optimum `β = √K`, `K = αL√(en)/3`, the inequality
   `e^3 ≥ (16α²/9) n L^2` is attained with ratio `1.0000000000` — so the constant `16α²/9` is
   exactly tight for these hypotheses, which is strong evidence the formal statement captures the
   informal content rather than a lossier or a stronger one. The same computation shows
   `log u / (L/3) = 0.940, 0.965, 0.984` at `n = 10^9, 10^30, 10^100`: `hlogu` holds only with a
   genuine `eps → 0`, which is exactly why the `(1−eps)` slack is needed and cannot be dropped.
4. **ℕ-subtraction trap.** `Ic a - 1` in ℕ is truncated subtraction and therefore *is*
   `max(0,|I(a)|-1)` — the informal quantity — not a misstatement. Deliberate; stated in the audit.
5. **Unused hypotheses.** The compiler's linter flagged two (`0 ≤ eps` in `barrier_cube_bound`,
   `0 ≤ log u` in `absorption_bridge`); both were removed, so the statements are strictly stronger
   and there are now no unused hypotheses and no warnings.
6. **Gap found in the source draft.** Lemma 5(1)'s parenthetical derivation of `ρ ≤ 1` does not go
   through as written (see §2). Everything else in Lemma 5(1)/5(2) and the C1 pigeonhole that I
   touched held up.
7. **What is NOT proved.** None of this makes Theorem C1 machine-checked. The unformalized inputs
   are: (N1_r)/(N2_r)/(N3_r) themselves, Lemma 4(1) (`S_1 + S_{i*} ≥ (√2 − o(1))√(en)`, which is
   where the `α = 1/√2` and hence `(8/9)^{1/3}` comes from), the sorting step, Rosser–Schoenfeld,
   the `β`-range and `u → ∞` arguments, all `o(1)` bookkeeping, and the `(N4_r)` defect recorded in
   `notes/spotcheck-sa-grh-g3.md`. Those remain hand-verified only.

---

## CLAIMED RESULTS

Machine-checked in Lean 4 + Mathlib, no `sorry`, standard axioms only
(`[propext, Classical.choice, Quot.sound]`):

1. **`barrier_pigeonhole_C1`** — the pigeonhole step of Theorem C1 is correct as a piece of finite
   combinatorics: from `{0,1}` per-side indicators, `|I(a)| ≤ ∑_i Y_i(a)`, `π(B_i) ≥ 1`, and
   (N3_r) `∑_a max(0,|I(a)|−1) > ∑_i π(B_i)`, there exists a side `i* ≠ i₁` with
   `∑_a Y_{i*}(a) > π(B_{i*})`. Includes the pointwise "drop the smallest-threshold side" bound
   (`relations_le_sum_erase`). The sorting of sides is not part of this step and is not formalized.
2. **`dickman_log_lower`** — Lemma 5(1), second half: if `ρ(u) > 0` and `ρ(u) ≤ 1/⌊u⌋!` then
   `log(1/ρ(u)) > u log u − 2u` for `u ≥ 2`.
3. **`rho_le_inv_factorial`** — Lemma 5(1), first half, conditional on three standard properties of
   Dickman's `ρ` taken as hypotheses (local integrability, `ρ ≤ 1`, and the integral equation
   `u ρ(u) = ∫_{u-1}^u ρ` for `u ≥ 1`): `ρ(u) ≤ 1/k!` whenever `u ≥ k`. `dickman_log_lower_of_integral_eq`
   composes 2 and 3. `ρ` is not constructed in Lean.
4. **`smoothness_axiom_to_log_bound`** — Prop 3 of `spotcheck-sa-grh-g3.md`, verbatim: the
   `(N2_r)` singleton-`J` axiom weakened by an arbitrary gain `exp(G)` gives
   `e > log π(B) + u(log u − C₂ − 2 − G/u) − C₂`.
5. **`barrier_cube_bound`** — the optimisation core of Lemma 5(2), in the clean algebraic form:
   with `eps ≤ 1`, `e, β, n, L, α > 0`, `u ≥ α√(en)/β`, `log u ≥ (1−eps)L/3` and
   `e ≥ (1−eps)(β + u log u)`, one has `e^3 ≥ (16α²/9)(1−eps)^6 · n · L^2`. At `eps = 0` this is
   exactly the informal constant `(16α²/9)^{1/3}`, and the constant is numerically tight.
   The asymptotic `o(1)` form was **not** proved.
6. **`barrier_cube_bound_absorbed`** — 4 + 5 combined with `absorption_bridge`: the absorbed
   `(N2_r)` chain yields `e^3 ≥ (16α²/9)(1−3δ)^6 n L^2` whenever the losses `(C₂+2)u`, `G` and `C₂`
   are each `≤ δ·u log u` and `log π(B) ≥ (1−δ)β`. This is the machine-checked version of
   "absorption leaves C1/C2 with the same constants".

Not claimed: Theorem C1 itself, Lemma 4, (N1_r)/(N2_r)/(N3_r), Rosser–Schoenfeld, the `β`-range
and `u → ∞` arguments, any `o(1)` bookkeeping, and the open `(N4_r)` high-`t` defect.
