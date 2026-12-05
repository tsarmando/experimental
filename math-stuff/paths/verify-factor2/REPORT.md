# verify-factor2 — adversarial verification of the "factor-2 transfer" to the conjC barrier

Branch `verify/factor2`. Adversarial verifier; **no independent-family (Gemini) critique was possible** —
`agy -p "/usage"` returns `Gemini Models … 0%` and `Claude and GPT models … 0%` (weekly pools reset
2026-12-10/11). Per AGENT_BRIEF.md I substituted a second, separately-adversarial pass over my own draft;
the findings of that pass are folded in below and marked **[2nd pass]** where they changed a conclusion.

---

## VERDICT: PARTIAL

**The arithmetic is right and the transfer is wrong.** Task 1 is fully **CONFIRMED**: I re-derived Lemma 5(2)
symbolically with a free density weight `w` and obtained `e ≥ ((16 w² α²/9)^{1/3} − o(1)) n^{1/3}(ln n)^{2/3}`;
`w` enters *linearly* in exactly one of the two AM-GM terms and the AM-GM output is raised to the power `4/3`,
so `w: 1 → 2` multiplies the constant by `(w²)^{1/3} = 2^{2/3} = 1.587401` — not by `2` and not by `2^{1/3}` —
and `(8/9)·4 = 32/9`, `(16/9)·4 = 64/9` identically. An independent numeric fixed-point solve (no closed form
used) reproduces 0.96150 / 1.52629 / 1.21141 / 1.92300 to five places. **But the transfer itself fails, and it
fails at Task 2.** The factor-2 lemma bounds the yield of *one specific certification weight*, which is a
**lower** bound on the true smooth count; `(N2_r)` is an **upper** bound on the true smooth count, and
substituting the weight's density for `ρ(u)` in `(N2_r)` produces an axiom that is **false as a statement about
arithmetic** (the weight detects a strict sub-family of the smooth norms, so its density is *smaller* than the
quantity `(N2_r)` bounds; asserting the smooth density is `≤ ρ²` is simply untrue). The transfer is therefore
not a restriction of `M_r` to a subclass of algorithms — it is a replacement of `M_r`'s arithmetic axiom by a
false one. It can be repaired only by rewriting `(N3_r)` so that relations may be drawn **only** from
weight-detected elements, i.e. by assuming the conclusion's mechanism: `M_r` as specified hands every algorithm
an *exact* smoothness oracle (`I(a) = {i ∈ T(a) : N_i(a) is B_i-smooth}`, charged `k(a)`), so no algorithm in
`M_r` pays the factor 2 at all. And the extra hypothesis needed ("every rigorous algorithm's relations come
from a weight supported on O(1) dyadic prime blocks") is **not defensible for `M_r`**: in `paths/sa-grh-g1`
that support restriction is forced by the *blinded-Dixon lattice of determinant `N`*, which puts the relations
inside an arithmetic progression of modulus `X^{Ω(1)}`; `M_r` contains no such constraint, so the mechanism
that creates the factor 2 is absent from the model the barrier is about. Finally Task 4 is a **red flag, not a
coincidence**: `(32/9)^{1/3}` and `(64/9)^{1/3}` are *already* the constants of R2-A's Theorems A and B
(`SURVEY.md:113`, `notes/review-R2-A.md:7`), and `runs/conjC/round_1/audit.md:100` records that they come out
of the *same* AM-GM with the norm-splitting constant `κ̃ = 1` instead of `κ̃ = 1/4` — a factor 4 in `c³` that
is numerically indistinguishable from `w² : 1 → 4`. The "transferred" constants are therefore a
reparameterisation collision inside a one-parameter family in which every constant has the form
`(2^m/9)^{1/3}`; they carry no information, and the headline "the heuristic GNFS constant is simultaneously the
best achievable and the proved floor for rigorous algorithms" is false, because in the same architecture the
*achievable* rigorous constant is `(256/9)^{1/3} = 3.0526`, not `1.9230`.

---

## 0. Provenance check (done first, because every citation is wrong until checked)

| claim | status |
|---|---|
| `paths/sa-grh-g1/REPORT.md` exists at the cited location | **NO.** It is not in `master`'s tree. It exists only on branch `prove/sa-grh-g1` (added in commit `00d081f`). `STATUS.md:19` and `notes/grh-impact.md:28` cite material that `master` does not contain. Read via `git show prove/sa-grh-g1:paths/sa-grh-g1/REPORT.md`. |
| the transfer is the director's own inference | **Only partly.** It is written out verbatim in g1's own §3.3 closing paragraph (lines 274–278): *"R2-A's Theorem C1 derives c ≥ (8/9)^{1/3} … replacing (N2_r) by the dyadic-weight density **should** carry the same proof through to c ≥ 2^{2/3}(8/9)^{1/3} = 1.5266 for every rigorous algorithm in M_r. **GAP**, and offered only as the natural conjecture, not as a result."* So the claim is g1's own GAP-marked conjecture; `notes/spotcheck-sa-grh-g1.md:13` ("I derived and checked this") overstates its provenance and drops g1's own GAP tag. |
| g1's figure `2^{2/3}(8/9)^{1/3} = 1.5266` | **Slightly wrong.** The value is `1.526286`. Cosmetic. |
| `(256/9)^{1/3} = 2^{2/3}(64/9)^{1/3} = 3.052571` | ✓ |
| g1's own §3.3 density arithmetic | ✓ re-derived, see §1.3 |

---

## 1. Task 1 — the scaling factor, symbolically

### 1.1 Where the density exponent enters Lemma 5(2)

`runs/conjC/round_1/D3.draft.md:135–156`. The only place the density enters is the single-side instance of
`(N2_r)` with `J = {i*}`:

```
π(B) < E · ρ(u) · e^{C₂(u+1)}            u := S/β,  S := S_{i*},  β := ln B_{i*},  e := ln E
```

Take logs and apply Lemma 5(1) (`ln(1/ρ(u)) > u ln u − 2u`, proved from `ρ(u) ≤ 1/⌊u⌋!` — I checked that
induction, it is correct):

```
e  >  ln π(B) + ln(1/ρ(u)) − C₂(u+1)  >  ln π(B) + u ln u − (C₂+2)u − C₂            (★)
```

Everything after `(★)` is bookkeeping: Rosser–Schoenfeld gives `ln π(B) > β − ln β = (1−o(1))β`; two
contradiction arguments pin `ε₁ L < β < 2.1 L` with `L := n^{1/3}(ln n)^{2/3}`; that pins
`u ≍ n^{1/3}(ln n)^{−1/3}`, hence `ln u = (1−o(1))·(1/3)ln n`; then `S ≥ (α−o(1))√(en)` and AM-GM over `β`.

### 1.2 The derivation with a free weight `w`

Replace the axiom by `density ≤ exp(−w(u ln u − 2u) + C₂(u+1))`, `w ≥ 1`. Then `(★)` becomes
`e > ln π(B) + w·u ln u − w(C₂+2)u − C₂`, and:

* the **β-upper bound** step is untouched (it uses only `e > ln π(B)`);
* the **divergence-of-u** and **β-lower-bound** steps used `e > ½ u ln u`; with `w ≥ 1` we get
  `e > (w/2) u ln u ≥ ½ u ln u`, so both go through verbatim;
* so `ln u ≥ (1−o(1))·(1/3)ln n` as before, and with `S ≥ (α−o(1))√(en)`, `u = S/β`:

```
e  ≥  (1−o(1))·β  +  (1−o(1))· w·α√(e n)·ln n / (3β)
```

AM-GM over `β > 0` (`β + K/β ≥ 2√K`, `K = w α √(en) ln n / 3`):

```
e  ≥  (2√(wα/3) − o(1)) · e^{1/4} n^{1/4} (ln n)^{1/2}
e^{3/4} ≥ (2√(wα/3) − o(1)) n^{1/4}(ln n)^{1/2}
e  ≥  ((4wα/3)^{2/3} − o(1)) · n^{1/3}(ln n)^{2/3}  =  ((16 w² α²/9)^{1/3} − o(1)) · L
```

`w = 1` returns Lemma 5(2) exactly (`(16α²/9)^{1/3}`), which is the required self-consistency check.

**Why the factor is `2^{2/3}` and nothing else.** `w` multiplies **only** the `u ln u` term, i.e. only the
`K/β` leg of the AM-GM, so the minimum scales as `√w`; the final step raises the result to the power `4/3`,
giving `w^{2/3} = (w²)^{1/3}`. Two instructive contrasts, which is what the director asked me to rule out:
if the doubling had also doubled the `ln π(B) ≈ β` term (both legs), the minimum would scale as `w` and the
constant as `w^{4/3}` — a factor `2^{4/3} = 2.52`; if `w` had entered inside `ln u` rather than multiplying it
(`u ln(u^w)` is the same thing, but `u^w ln u` is not), the exponent arithmetic would differ. Neither happens.
The constant scales by `w^{2/3}`, hence `2^{2/3} = 1.587401`. **CONFIRMED.**

### 1.3 Is "doubling" the right model of g1's lemma? (a check the claim's wording hides)

g1 §3.3 does *not* produce `2 u ln u`. It produces, for the single-dyadic-block weight,
`ln ν = −u(ln ln y + ln u) + O(u)` with `y = B`, i.e. `ln(1/ν) = u ln u + u ln β + O(u) = u ln S + O(u)`.
(I re-derived `ν ≍ Z_P(y)^{k−1}/k!`, `Z_P(y) = Σ_{p∈(y/2,y]} 1/p ≍ ln2/ln y`:
`ln ν = −(k−1)ln ln y − k ln k + k + O(ln k)`, and `u ≍ k` — correct. The comparison with
`ln ρ(u) = −u ln u − u ln ln u + u + …` is also correct: Dickman's second term is `u ln ln u ≍ u ln ln n`,
which is `o(u ln n)` and hence negligible, whereas the weight's second term is `u ln ln y ≍ u·(1/3)ln n`,
which is *not*. Hence factor exactly 2 at leading order.)

So the honest statement is `w = 2` **only inside the regime Lemma 5 forces**: `ln β = (1/3)ln n + (2/3)ln ln n
+ O(1)` and `ln u = (1/3)ln n − (1/3)ln ln n + O(1)`, both `(1+o(1))(1/3)ln n`, equivalently
`ln S = (2+o(1))·(1/3)ln n`. This is a point **in the claim's favour** and I verified it holds across the whole
admissible band `ε₁ L < β < 2.1 L` that Lemma 5 independently establishes, so it is not a lucky choice of `β`.
I checked it numerically as a separate column ("model B", `u ln u + (w−1)u ln β`) and it agrees with the naive
`w·u ln u` to five places at `ln n = 10⁸` (`out/factor2_fixpt.log`). **[2nd pass]** this was my first suspected
failure point and it survived; the claim's arithmetic is sounder than its logic.

### 1.4 Numerics (`scripts/factor2_check.py`, `out/factor2_fixpt.log`, `out/factor2_gnfs.log`)

Independent fixed-point solve of `c = min_b [ b + w(α√c/b)·ln u/ln n ]` in scaled variables, no closed form
used, 40-point log grids refined 200×:

| case | closed form | fixed point, `ln n = 10⁴` | `ln n = 10⁸` | model B, `ln n = 10⁸` |
|---|---|---|---|---|
| C1, `w=1`, `α=1/√2` | 0.96150 | 0.96098 | 0.96150 | 0.96150 |
| C1, `w=2`, `α=1/√2` | 1.52629 | 1.52539 | 1.52629 | 1.52629 |
| C2, `w=1`, `α=1`   | 1.21141 | 1.21081 | 1.21141 | 1.21141 |
| C2, `w=2`, `α=1`   | 1.92300 | 1.92196 | 1.92300 | 1.92300 |
| (control) `w=3`, `α=1` | 2.51984 | 2.51841 | 2.51984 | 2.51984 |

Ratio `w=2 : w=1` at `ln n = 10⁸` is `1.587401 = 2^{2/3}` to 6 places. `8/9·4 = 32/9` and `16/9·4 = 64/9` hold
in exact rationals. g1's GNFS-shape optimisation also reproduces by bisection + numeric minimisation over `δ`:
`δ* = √(2/β)`, bracket `= 2√(2β)`, `β³ = 8w²/9`, `c = 2β = (64w²/9)^{1/3}` → `1.92300` (`w=1`), `3.05257`
(`w=2`). All ✓.

---

## 2. Task 2 — is the lemma applicable? **No. Three independent failures.**

### 2.1 Failure A (fatal, mechanical): the two statements bound different quantities, and substitution makes the axiom false

`(N2_r)` (`D3.draft.md:22–24`) bounds

```
(1/E) · #{a ∈ A : N_i(a) ≠ 0 is B_i-smooth for all i ∈ J}   ≤   Π_{i∈J} ρ(u_i) e^{C₂(u_i+1)}
```

— the **true** count of smooth norm values. The factor-2 lemma computes the density `ν` of integers detected by
`w_{y,k}`, i.e. integers that are products of `k` primes from a single dyadic block. Those are a **strict
sub-family** of the `y`-smooth integers, so

```
ν  ≤  (true y-smooth density)  ≤  ρ(u)·e^{O(u)} .
```

`ν` is thus a **lower** bound certificate for the smooth count, not an upper bound on it. Writing `ν` in place
of `ρ(u)` in `(N2_r)` asserts `#{smooth norms} ≤ E·ρ(u)^{2+o(1)}`, which is **false** about the arithmetic:
the smooth norms outside the weight's support do not stop existing because the analyst cannot count them. So
the "transferred" axiom `(N2'_r)` is not a strengthening of a heuristic — it is a counterfactual. A barrier
proved from a false axiom proves nothing.

**[2nd pass]** I tried hard to rescue this by reading `(N2'_r)` as being about *usable* relations rather than
*existing* smooth norms. That reading is coherent, but it is a change to `(N3_r)`, not `(N2_r)` — see §2.3 —
and it changes which algorithms the model contains.

### 2.2 Failure B (fatal, structural): `M_r` gives every algorithm an exact smoothness oracle, so no member of `M_r` pays the factor 2

`(N3_r)` (`D3.draft.md:25`): the algorithm picks `T(a) ⊆ {1..r}`, is charged `k(a) = |T(a)|`, and receives
`I(a) = {i ∈ T(a) : N_i(a) ≠ 0 is B_i-smooth}`. **Exactly.** The model does not model *how* the test is done
and charges nothing for the method. An algorithm in `M_r` that trial-divides, or uses ECM, or uses a
Lenstra–Pila–Pomerance hyperelliptic test, obtains **every** smooth norm in the box. "Rigorous" is a property
of an *analysis*, not of an object in `M_r`: `M_r`'s data is `(r, f_i, t, s, A, B_i, T)` and contains no
smoothness weight at all. There is therefore no sub-class of `M_r` on which the factor-2 penalty bites. The
factor 2 is a property of a *proof technique for lower-bounding yield*, and the barrier never lower-bounds
yield — it upper-bounds it.

This is the same direction asymmetry that `notes/spotcheck-sa-grh-g3.md` already identified and that I
re-verified: *"GRH supplies equidistribution and lower bounds for smooth-number counts, whereas the barrier
needs only an upper bound on a single side, and that direction is unconditional for integers."* The upper-bound
direction is where `(N2_r)` lives; for genuine integers it is elementary and unconditional (Rankin's trick:
`Ψ(x,y) ≤ x^σ Π_{p≤y}(1−p^{−σ})^{−1}` gives `exp(−u ln u(1+o(1)))`). What is heuristic in `(N2_r)` is only the
transfer from integers to **polynomial norm values** — and *that* is a statement about the polynomials `f_i` and
the box `B(A,s,t)`, i.e. about arithmetic. It cannot be made stronger by restricting attention to algorithms
whose runtime analysis is rigorous. **There is no rigour dial on `(N2_r)`.** That is the category error.

### 2.3 Failure C (fatal, scope): the extra hypothesis the transfer needs is architecture-specific, and `M_r` lacks the architecture

The transferred statement needs, at minimum:

> **(H)** Every algorithm in `M_r` that must be rigorous draws its relations only from elements certified by a
> smoothness weight whose prime support lies in `O(1)` multiplicative blocks of bounded width.

**(H) is not defensible, and the reason is specific and checkable.** In g1, the block restriction is *not* a
free modelling choice: it is forced because relation generation is **blinded Dixon** — a random `z`, `w = z²
mod N`, and Lagrange–Gauss reduction of the lattice `L_w = {(x,y) : x ≡ wy}`, which has **determinant `N`**
(g1 §5.1). Smooth values therefore have to be counted inside an arithmetic progression of modulus
`q = X^{Ω(1)}`, and g1 §3.3 is explicit that this is the whole obstruction: *"Recovering the Dickman exponent
would require counting all `y`-smooth numbers in a long-but-not-complete interval inside an AP of modulus
`X^{Ω(1)}` … Published results on smooth numbers in progressions need `q` small relative to `y`."*

`M_r` has **no AP constraint of any modulus**. Its elements range over a full skewed box `B(A,s,t)` and the
quantity to be counted is smooth *polynomial values on a box* — a setting in which nothing forces a
single-dyadic-block weight. So (H) does not merely lack a proof; the mechanism that would make it true is
absent from the model. Transferring it imports the Cogentic paper's relation-generation architecture into `M_r`
under the label "rigorous", which is precisely smuggling in the conclusion: (H) is a *definition* of
"rigorous algorithm" chosen so that the factor 2 applies.

**[2nd pass] — the most charitable reading, and why it still is not the claimed theorem.** One can argue: a
Las Vegas algorithm with an exact smoothness oracle has no *provable* expected runtime, because proving one
requires a yield lower bound, and the only known provable yield bounds are block-restricted. I accept that
rigour does cost something somewhere. But the resulting statement is
*"no cost bound below `(32/9)^{1/3}` is obtainable **by this proof method**"* — a statement about proofs, not
about algorithms. It does not have the form of C1/C2 (`ln Cost ≥ …`), it is not what C1/C2's machinery
establishes, and "the only known provable route is block-restricted" is a survey claim, not a theorem.
g1 itself undercuts it twice: its `(HST)` item (§5.1) is exactly a *rigorous* smoothness test
(Lenstra–Pila–Pomerance) which g1 believes would collapse its own recursion multiplier, and g1 flags its own
literature survey as a GAP because the primary PDFs 404'd.

### 2.4 What survives, and one structural endorsement

`notes/spotcheck-sa-grh-g3.md`'s **Prop 3 (absorption lemma)** says: weakening `(N2_r)` by `exp(G)` turns the
Lemma 5 chain into `e > ln π(B) + u(ln u − C₂ − 2 − G/u) − C₂`, and `G = o(u ln u)` leaves C1/C2's constants
unchanged. I re-derived this and it is correct. It has a bearing here that is worth recording honestly: a
factor-2 change is `G = Θ(u ln u)`, i.e. exactly at the boundary the absorption lemma leaves open, and it is
the *only* shape of perturbation that can move the constant. So **if** an admissible `w = 2` axiom existed, the
machinery would indeed deliver `2^{2/3}` — Task 1 — and that is why the claim looks plausible. The defect is
entirely in whether such an axiom is admissible, which is §2.1–§2.3.

---

## 3. Task 3 — the transfer is invalid; here is what is true instead

**The claim as committed is REFUTED.** Specifically: the sentence *"for algorithms that must be RIGOROUS …
the barrier constants rise from `(8/9)^{1/3}` to `(32/9)^{1/3}` (all N, r rings), and from `(16/9)^{1/3}` to
`(64/9)^{1/3}` (outside the exceptional set)"* does not follow from C1/C2 plus the factor-2 lemma, and the step
that fails is the substitution of the weight density for `ρ(u)` inside `(N2_r)` (§2.1), compounded by the fact
that `M_r`'s own `(N3_r)` grants an exact smoothness oracle so that no member of `M_r` is subject to the
penalty (§2.2), and by the absence from `M_r` of the large-modulus AP constraint that forces block support in
the first place (§2.3).

Two things *are* established and should be recorded in their place.

> **Lemma 5(2)-`w` (proved; the solid residue of this run).** Fix `α ∈ (0,1]` and `w ≥ 1`. In a model
> identical to `M_r` except that the single-side instance of `(N2_r)` reads
> `(1/E)·#{a : N_{i*}(a) ≠ 0 is B_{i*}-smooth} ≤ exp(−w(u ln u − 2u) + C₂(u+1))`,
> and under the remaining hypotheses of Lemma 5(2) as stated in `D3.draft.md:137`, we have as `n → ∞`
> `e ≥ ((16 w² α²/9)^{1/3} − o(1))·n^{1/3}(ln n)^{2/3}`.
>
> *Proof.* §1.2 above, verbatim from the proof of Lemma 5(2) with the three steps that use the density
> re-checked for `w ≥ 1`. ∎
>
> *Corollary.* `w: 1 → 2` multiplies the constant by `2^{2/3}`; with `α = 1/√2` and `α = 1` this gives
> `(32/9)^{1/3}` and `(64/9)^{1/3}`. **This is a statement about a hypothetical axiom, not about rigorous
> algorithms.**

> **Conditional Theorem (honest form; hypothesis does all the work).** Let `M_r^{blk}` be `M_r` with `(N3_r)`
> replaced by `(N3_r^{blk})`: an element `a` may contribute relations on side `i` only if the algorithm holds a
> certificate issued by a smoothness weight whose prime support lies in `O(1)` multiplicative blocks of width
> `y^{O(1)}`, and the number of such certified elements per side is at most `E·exp(−(2−o(1))u_i ln u_i)`. Then
> every algorithm in `M_r^{blk}` satisfies `ln Cost ≥ ((32/9)^{1/3} − o(1))L` for all `N`, and, for each
> `ε ∈ (0,1)` and `N ∈ [X,2X] \ E_ε(X)` with `t = o(n^{1/6}(ln n)^{1/3})`, `ln Cost ≥ ((64/9)^{1/3} − ε)L`.
>
> *Proof.* Lemma 5(2)-`w` with `w = 2`, substituted into the proofs of C1 and C2 unchanged (they invoke the
> density only through `J = {i*}` — Prop 1 of `spotcheck-sa-grh-g3.md`, which I re-verified against
> `D3.draft.md:148`). ∎
>
> **Scope warnings that must travel with it, or it is misleading:** `M_r^{blk}` is **not** a subclass of
> `M_r`; `(N3_r^{blk})` is an added hypothesis, not a restriction of the algorithm set. It excludes plain
> GNFS-with-trial-division, excludes any `(HST)`/LPP-based rigorous smoothness test, and is motivated only by
> an architecture (blinded Dixon over a determinant-`N` lattice) that `M_r` does not contain. The constant
> `(64/9)^{1/3}` is never attained — C2 yields `(64/9)^{1/3} − ε` on an `ε`-dependent exceptional set — so the
> word "exactly" in the committed claim is wrong even inside the conditional theorem, and the committed claim
> also silently drops C2's hypothesis `t = o(n^{1/6}(ln n)^{1/3})`.

Note also that `M_r` already contains, per `D3.draft.md:192`, a two-stage adaptive MNFS reaching `c ≈ 1.885`
for general `N` and (claimed) `c ≈ 1.487` on special `N`. The transferred "all `N`" constant `1.52629` sits
**above** that `1.487`, so the transferred barrier would have to be carried entirely by the rigour restriction
against a heuristic algorithm only a few percent faster. (`runs/conjC/round_1/D3.verdict.md:19–23` holds that
the `1.487` figure is itself **false** and contradicts the draft's own Lemma 1(3) — so this is an alarm, not a
contradiction. It is logged here because it is the kind of near-miss that a correct barrier should not have.)

---

## 4. Task 4 — the `(64/9)^{1/3}` numerology: not a coincidence of the optimisation, and worse than circular

### 4.1 The whole family is one formula, and it depends only on the product `αw`

From §1.2, `c(w,α) = (16 α² w²/9)^{1/3}` — a function of `αw` alone. From g1 §3.3, the GNFS-*shape*
achievable constant is `c_GNFS(w) = (64 w²/9)^{1/3} = c(w, α = 2)`. Hence, for every `w`:

```
c(w, 1/√2) = (8w²/9)^{1/3} = β_GNFS(w)      and      c_GNFS(w) = 2·β_GNFS(w) = 2·c(w, 1/√2)
c_GNFS(w) / c(w, 1) = 2 / 2^{1/3} = 2^{2/3}
```

I verified numerically (`out/factor2_gnfs.log`) that the GNFS-shape optimum has `β = 0.961500` at `w=1` and
`β = 1.526286` at `w=2` — i.e. **the C1 barrier constant and the claimed transferred C1 constant are literally
the GNFS sieve parameter `β`**, and the barrier/achievable ratio is `(1/2)^{2/3} = 0.62996` at every `w`.

So the equality "transferred C2 = heuristic GNFS" is the identity

```
2^{1/3}  ·  2^{2/3}  =  2
(α: 1/√2 → 1)   (w: 1 → 2)   (the c = 2β sieve/linear-algebra balance)
```

— arithmetic among powers of 2 in a family where every constant is of the form `(2^m/9)^{1/3}`
(`m ∈ {3,4,5,6,8}` gives `8/9, 16/9, 32/9, 64/9, 256/9`). Two of the five values are bound to collide across
the two lists. **No information.**

### 4.2 The far more damaging point: `(32/9)^{1/3}` and `(64/9)^{1/3}` are already R2-A's Theorems A and B

* `SURVEY.md:113`: *"Theorems A and B (conditional on N1 and N2): cost ≥ L[1/3,(32/9)^{1/3}] for every N, and
  ≥ L[1/3,(64/9)^{1/3}−ε] outside an exceptional set. **SNFS and GNFS meet these bounds exactly.**"*
* `notes/review-R2-A.md:7`, `runs/conjC/problem.md:31` — same two constants, `w = 1`, two rings.
* `runs/conjC/round_1/audit.md:100`: *"The requirement `c ≥ b + √(c/2)/(3b)`, at the best `b`, becomes
  `c² ≥ (4/3)√(c/2)`, i.e. `c³ ≥ 8/9`. **With `κ̃ = 1`, the same computation recovers Theorem A's 32/9.**"*

That is the same AM-GM as §1.2, with `α² = 2κ̃`. The passage from `M_r`'s C1/C2 (`κ̃ = 1/4`, `α = 1/√2`:
smallest-norm side dropped, pigeonhole over `r` sides) to `M`'s Theorems A/B (`κ̃ = 1`, `α = √2`: both sides
charged) is **a factor 4 in `c³`** — numerically identical to `w² : 1 → 4`. The parameters `α` and `w` are
therefore **not identifiable** from the constant: the director's transfer attributes to the rigour weight
exactly the factor that the existing literature attributes to the norm-splitting constant. Producing
`(32/9)^{1/3}` and `(64/9)^{1/3}` out of a new mechanism is thus *evidence against* the mechanism being new,
and it is the fingerprint of a reparameterisation rather than a result.

### 4.3 Circular?

Not formally circular — no step uses its own conclusion. But the two computations **are** the same
computation, in the precise sense that (i) both are "balance `β` against `density/β`, then AM-GM, then take the
`4/3` power", and (ii) R2-A's Theorems A/B were calibrated so that *SNFS and GNFS meet them exactly*
(`SURVEY.md:113`), while g1 §3.3 presents `w = 1 → (64/9)^{1/3}` as *"an independent check of the density
bookkeeping"* — i.e. the `(64/9)^{1/3}` in the barrier branch and the `(64/9)^{1/3}` in the GNFS branch are
*designed* to agree. Reporting their agreement as a discovery double-counts a calibration.

And the headline framing is substantively false. *"The heuristic GNFS constant is simultaneously the best
achievable and the proved floor for rigorous algorithms in the model"* compares `w = 1` achievability with
`w = 2` floor. Like-for-like at `w = 2`, the achievable constant in the same architecture is
`(256/9)^{1/3} = 3.0526`, so the floor-to-ceiling gap is `(64/256)^{1/3} = (1/2)^{2/3} = 0.63` — **the same
relative gap as at `w = 1`** (`(16/64)^{1/3} = 0.63`). The transfer, even if admissible, would buy **zero**
sharpness. That alone disqualifies it as "a sharper statement than anything we had".

---

## 5. Files

* `scripts/factor2_check.py` — rationals, closed forms, alpha<->w collision table.
* `scripts/factor2_fixpt.py`, `scripts/factor2_gnfs.py` — the two independent numeric checks.
* `out/factor2_fixpt.log` — independent fixed-point solve of the generalised Lemma 5(2) (no closed form used),
  models A (`w·u ln u`) and B (g1's `u ln(uβ)`), `ln n ∈ {10⁴, 10⁸}`.
* `out/factor2_gnfs.log` — bisection + numeric `δ`-minimisation of g1's GNFS-shape optimisation.
* g1's report is readable only as `git show prove/sa-grh-g1:paths/sa-grh-g1/REPORT.md`.

---

## CLAIMED RESULTS

1. **CONFIRMED (Task 1).** Lemma 5(2) generalises to **Lemma 5(2)-`w`**: with the single-side density axiom
   weakened to `exp(−w(u ln u − 2u) + C₂(u+1))`, `e ≥ ((16 w² α²/9)^{1/3} − o(1))n^{1/3}(ln n)^{2/3}`. `w`
   enters linearly in one AM-GM leg only; the `4/3`-power step converts this to `w^{2/3}`. Hence `w: 1 → 2`
   scales the constant by exactly `2^{2/3} = 1.587401`, and `(8/9)·4 = 32/9`, `(16/9)·4 = 64/9` exactly.
   Proved in §1.2, checked by an independent numeric fixed point to 5 decimals in §1.4.
2. **CONFIRMED (Task 1, extra).** g1 §3.3's density is `ln(1/ν) = u ln u + u ln β + O(u)`, not `2u ln u`; the
   two agree to leading order **because** Lemma 5 independently pins `ε₁L < β < 2.1L`, giving
   `ln β = (1+o(1))(1/3)ln n = (1+o(1))ln u`. The `w=2` modelling is therefore legitimate *within Lemma 5's
   own regime*. g1's `ν ≍ Z_P(y)^{k−1}/k!` arithmetic and its "exactly twice Dickman" conclusion are correct.
3. **REFUTED (Task 2/3, the committed claim).** The transfer is a category error. `(N2_r)` is an upper bound
   on the **true** smooth-norm count; the factor-2 lemma computes a **sub-family** density, which is a lower
   bound certificate. Substituting it into `(N2_r)` yields an axiom that is **false about arithmetic**.
   Independently, `M_r`'s `(N3_r)` grants an **exact** smoothness oracle, so no algorithm in `M_r` pays the
   factor 2; "rigorous" is a property of an analysis and `M_r` contains no smoothness weight to restrict.
   Independently again, the block support that creates the factor 2 is forced in g1 by the **determinant-`N`
   blinded-Dixon lattice**, i.e. by needing `Ψ(X,y;q,a)` for `q = X^{Ω(1)}`; `M_r` imposes **no AP
   constraint**, so the generating mechanism is absent. The needed hypothesis (H) — "every rigorous algorithm
   in `M_r` uses an `O(1)`-block weight" — is a definitional restriction chosen to make the conclusion
   follow, and is undercut by g1's own `(HST)`/Lenstra–Pila–Pomerance item.
4. **PROVED, CONDITIONAL, NARROW (Task 3, the salvage).** In the model `M_r^{blk}` (`M_r` with `(N3_r)`
   replaced by a certified-relations axiom of block-weight strength), C1/C2 do give `(32/9)^{1/3}` for all `N`
   and `(64/9)^{1/3} − ε` outside `E_ε(X)` with `t = o(n^{1/6}(ln n)^{1/3})`. `M_r^{blk}` is **not** a
   subclass of `M_r`. The hypothesis carries the whole content. The constant `(64/9)^{1/3}` is approached,
   never attained; "exactly" is wrong, and the committed claim drops C2's `t`-hypothesis.
5. **EXPLAINED, AND A RED FLAG (Task 4).** `c(w,α) = (16α²w²/9)^{1/3}` depends only on `αw`, so `α` and `w`
   are not identifiable from the constant. `(32/9)^{1/3}` and `(64/9)^{1/3}` are **already** R2-A's Theorems A
   and B at `w = 1` (`SURVEY.md:113`), obtained from the **same** AM-GM with `κ̃ = 1` instead of `κ̃ = 1/4`
   (`audit.md:100`) — a factor 4 in `c³` indistinguishable from `w² : 1→4`. The match with the heuristic GNFS
   constant is `2^{1/3}·2^{2/3} = 2`, powers-of-2 bookkeeping inside a family whose every member is
   `(2^m/9)^{1/3}`; and Theorem B was calibrated so that GNFS meets it exactly, so reporting the agreement
   double-counts a calibration. Not formally circular, but the same computation twice. Like-for-like at
   `w = 2` the achievable constant is `(256/9)^{1/3} = 3.0526`, so the floor/ceiling ratio is `(1/2)^{2/3}`
   at every `w`: **the transfer buys no sharpness whatsoever.**
6. **PROVENANCE DEFECT.** `paths/sa-grh-g1/REPORT.md` is cited by `STATUS.md:19` and `notes/grh-impact.md:28`
   but is absent from `master`; it lives only on `prove/sa-grh-g1`. The transfer claim is g1's own
   GAP-tagged conjecture (g1 §3.3, final paragraph), not an independent inference, and the spotcheck note
   dropped that GAP tag.
7. **NO SECOND-FAMILY CHECK.** `agy` quota is 0% in both pools; a self-adversarial second pass was substituted
   per AGENT_BRIEF.md. Its surviving reservation: §2.3's "most charitable reading" (rigour genuinely costs
   something at the level of *provable* runtime) is not refuted here — it is merely shown to be a statement
   about proofs rather than a `ln Cost ≥ …` barrier, and to rest on an unverified "only known route" survey
   claim. If the director wants that line pursued it needs its own model, not `M_r`.
