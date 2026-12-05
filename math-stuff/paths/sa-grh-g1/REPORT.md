# Direction G1 — Under GRH for Dirichlet L-functions, how small can the rigorous
# Las Vegas factoring constant `c` in `L_N[1/3, c]` be made?

Branch `prove/sa-grh-g1`. Scripts `scripts/grh_opt.py`, `scripts/grh_opt2.py`; logs `out/grh_opt*.log`.
Source text: `sources/integer_factorization/paper.txt` (the rigorous unconditional
`L_N[1/3, 105]` Las Vegas paper; "the paper" below).

Every unproved step is marked **GAP:**. Nothing here is claimed as a finished theorem.

---

## 0. Hypothesis, and how it is labelled

**(GRH-D)** *For every Dirichlet character `χ` mod `q` (`q ≥ 1`), all non-trivial zeros of
`L(s, χ)` in `0 < Re s < 1` lie on `Re s = 1/2`.*

Status, repeated in every statement below: **announced 2026-11-20 (Alpöge with Claude),
Lean-formalized, NOT yet refereed.** Treated here as a theorem *only* as this run's working
hypothesis. Scope: Dirichlet L-functions, hence — via Artin reciprocity — `ζ_K` for **abelian**
`K/Q` only. It does **not** cover Dedekind zetas of non-abelian extensions, nor Artin/automorphic
L-functions. Any statement below that would need a non-abelian `ζ_K` is flagged explicitly.

Context for calibration (established earlier in this repo, independent of this run):

| landmark | constant `c` in `L_N[1/3,c]` | status |
|---|---|---|
| R2-A sieve-model barrier (lower bound, model `M_r`, Dickman heuristic only) | `(8/9)^{1/3} = 0.9615` | no GRH used, so **GRH cannot weaken it** |
| heuristic GNFS | `(64/9)^{1/3} = 1.9230` | heuristic |
| **(this run)** GNFS-shaped optimum with a *rigorous* dyadic smooth weight | `(256/9)^{1/3} = 3.0526` | derived in §3.3 |
| **(this run)** absolute floor of the paper's architecture, all slack removed | `≈ 9.65` | §5 |
| **(this run)** what the GRH re-optimisation gives | **`≈ 21`, quoted safely as `22`** | §4, modulo §6 GAPs |
| the paper, unconditional | `105` | proved, audited twice here |

---

## 1. What is actually established in this report, and what is not

**Established here (checkable, and checked):**

1. A *cost skeleton* for the paper's machine `M` with all scale parameters left free (§2).
   Fed the paper's own parameter values it returns `c = 101.8`, against the paper's own
   `103.71 → 104 → 105`. Agreement to `≈ 3 %` (`out/grh_opt.log`). The skeleton is therefore a
   faithful model of the paper's §6 cost accounting.
2. The same skeleton, specialised to the GNFS shape (no recursion, no special-`q` descent),
   returns exactly `(64/9)^{1/3} = 1.92300` with the true Dickman density, and exactly
   `(256/9)^{1/3} = 3.05257` with the rigorous dyadic-weight density (§3.3). Two independent
   calibrations against known answers.
3. An exact identification of which of the paper's lemmas exist only to dodge Siegel zeros,
   and what each is replaced by under (GRH-D) (§3.1). In particular the replacement of
   Lemma 3.2 (hybrid large sieve) + Lemma 3.3 (truncated Brun sieve) + the conductor splitting +
   the exceptional sets `X_heavy`, `F_bad`, `Q_exc`, `S_bad`, `H_0`, `K_0`, `E_gcd` by a **one-line**
   GRH bound (§3.2).
4. The arithmetic fact that **(GRH-D) does *not* buy the true Dickman density** (§3.3): the
   convolution weight that makes a short-interval/AP smoothness asymptotic provable at all has a
   density exponent exactly **twice** Dickman's, and GRH removes none of that factor. This is the
   single cleanest new statement in this report, and it is the reason `(64/9)^{1/3}` is
   unreachable by this method family even with GRH and even with every constant optimised.
5. The reason the recursion multiplier `1/(1 − 2^{-1/3}) = 4.8473` is **intrinsic**, not an
   artefact (§5.1).
6. The re-optimised parameters and the constant (§4), with a sensitivity table.

**Not established here (the honest ledger):** I have *not* written out the GRH versions of
Lemmas 3.5, 3.6, 4.3, 4.4, 4.6 at the new parameter values. Those re-derivations are listed as
**GAP:** items in §6, with, for each, an assessment of whether it is a routine re-run of an
existing proof or genuinely open. The claim in §7 is phrased to match exactly that state.

---

## 2. The cost skeleton

Write `n = ln N`, `Λ₁ = n^{1/3}(ln n)^{2/3}`, `Λ₂ = n^{2/3}(ln n)^{1/3}`, `Υ = Λ₂/Λ₁ = (n/ln n)^{1/3}`,
`L[1/3,c] = exp(cΛ₁)`, `L[2/3,c] = exp(cΛ₂)`. All free parameters:

| symbol | meaning | paper |
|---|---|---|
| `β` | `ln B = β Λ₁` (factor base) | `18` |
| `ρ₀` | `r₀ = ρ₀ Υ` root primes per cofactor, `ln Q₀ = Λ₂/(2ρ₀)` | `3/2` |
| `δ` | `d = δ Υ` (degree of `f₁,f₂`) | `1/2` |
| `g` | `ln G = g Λ₂` (base-pair scale) | `3` |
| `µ` | `ln M = µ Λ₂` (leading-coefficient / Laplace-box scale) | `8` |
| `λ` | ladder ratio, `Y_j = Q₀^{λ^j}`, child cap two rungs down | `3/4` |
| `η` | sieve box side `E_q = √q · L[1/3,η]` | `2` |

Two model constants carry the honesty of the whole calculation:

* `w` — the **smooth-density model factor**: a number of size `X = L[2/3,a]` whose `L[1/3,b]`-
  smoothness must be *certified* has success density `L[1/3, −(w/3)·(a/b)]`. `w = 1` is Dickman
  `ρ(u)`; `w = 2` is the provable dyadic convolution weight (§3.3). **`w = 2` is what is provable.**
* `slack` — a uniform multiplier on every density exponent, modelling lemma-level inefficiency.
  `slack = 1.6` reproduces the paper's own explicit constants (its Lemma 4.3 states
  `ν ≥ L[1/3,−0.17]` where the clean `w=2` model gives `0.105`; `0.17/0.105 = 1.62`).
  `slack = 1.0` means "every analytic constant in §3–§4 optimised".
* `s_W := µ − g` — the height overhead of the random-polynomial ensemble above the NFS norm floor
  `G ≈ N^{1/d}`. The paper has `s_W = 8 − 3 = 4.9` effectively (`Lemma 2.8(2)`: the chain
  `W ≥ 8W_cut`, `W_cut ≥ 16(d+1)⌈(d+1)2^{(d+3)/2}G⌉·L[2/3,3.9]`). `s_W = 0` is the GNFS-natural
  value (base-`m` expansion has coefficients `< m = G`).

### 2.1 Sizes

* `ln Q₀ = Λ₂/(2ρ₀)`; `Q₀^{2r₀} ≍ N` (Prop 2.3 needs `Q₀^{r₀} ≤ √N/2`, `Q₀^{2r₀} ≥ N/8`).
* Level 0, special prime `q₀ ≍ Q₀`, box `E_{q₀} = √q₀ L[1/3,η]`:
  rational value `z = (ag₁ − bg₀)/q₀` has `ln z = a_z Λ₂` with `a_z = g − 1/(4ρ₀)`;
  algebraic value `|f₁(a,b)| ≍ M·E_{q₀}^d`, so `ln|f₁| = (δ/(4ρ₀))·n·(1+o(1))` — i.e. `N^κ` with
  `κ := δ/(4ρ₀)` (the paper's `N^{1/10}`: `κ = 0.5/6 = 1/12`).
* Node at depth `≥ 1` with `q ≍ Y_j`: child cap `Y_{j+2} = q^{λ²}`, both `f_ι(a)/q` and `f_{ι'}(a)`
  must be capped-smooth, each with `u = (δ/(2λ²))Υ` — **the ladder is scale-invariant**, the
  smoothness ratio is the same at every rung.
* Bottom rung, `q ≍ B`: now `ln|f_ι| = (µ + δ(β/2 + η))Λ₂` and the cap is `B = L[1/3,β]`, so
  `u = ((µ + δ(β/2+η))/β)·Υ`. Here `M` itself dominates. **This is the classical GNFS norm-vs-
  factor-base bottleneck and it is the dominant descent cost at the optimum.**

### 2.2 Node cost exponents

With `f := slack·w/3`,

```
D₀   = f·a_z/β + f·δ/(2λ²)                                  (level 0: rational + one algebraic side)
D_mid= 2·f·δ/(2λ²)                                          (depth ≥ 1: two algebraic sides)
D_bot= 2f(µ + δβ/2) / (β − fδ)        ... solving η = D_bot/2 self-consistently
D    = max(D₀, D_mid, D_bot),      η = D/2
```

A node is entered once and retried until success, so its cost is `L[1/3,D]` (not the box size
`L[1/3,2η]`); `2η ≥ D` is only a feasibility condition. The paper's own figures agree:
the model gives `D = 0.943` for its parameters, its `T_try = L[1/3,2.05]`.

### 2.3 The three cost constraints (route A = the paper's architecture)

`M_cap` is the trials-per-phase count: `M_cap = R_tot · (acceptance)^{-1} = L[1/3, A₁]` with

```
A₁ = β + 2ρ₀ .
```

`β` is `R_tot ≍ d·π(B)`; `2ρ₀` is the probability that Lagrange–Gauss splitting of `w = z² mod N`
yields `x₁ y₁` with each a product of `r₀` primes in `(Q₀/2, Q₀]`. That probability is
`(4r₀ ln Q₀)^{-2r₀}` up to `L[1/3,o(1)]`, and `4r₀ ln Q₀ = 2n` identically, so the exponent is
`−2r₀ ln ln N = −2ρ₀ Λ₁` **exactly, for every `ρ₀`**. (Rigorous: prime counting + Prop 2.3 only.)
Let `C` be the strong-induction constant. The three binding constraints are

```
(R1)  C ≥ A₁            + 2^{-1/3}·C          M_cap × Factor(x₁), Factor(y₁)   [x₁,y₁ ≤ √N/2]
(R2)  C ≥ A₁ + D        + κ^{1/3}·C           M_cap × node retries × Factor(cofactor ≤ N^κ)
(R3)  C ≥ 3β                                  dense F₂ Gaussian elimination on R_tot columns
```
so `C = max( A₁/(1−2^{-1/3}),  (A₁+D)/(1−κ^{1/3}),  3β )`.

Side conditions: `gδ > 1` (`G^{d−J−4} > N`); `µ ≥ 1/δ` (`W^{d+1} > N`, and the NFS norm floor
`M ≳ N^{1/d}`); `a_z > 0`; `κ < 1`; AP-modulus admissibility `ln(E_{q₀}) ≤ ¼ ln z`, i.e.
`ρ₀ ≥ 5δ/4` when `g = 1/δ` (§3.2 explains the `¼`).

**Calibration.** `β=18, ρ₀=3/2, δ=1/2, g=3, µ=8, λ=3/4` gives
`a_z = 2.833`, `D₀ = 0.401`, `D_mid = 0.593`, `D_bot = 0.943`, `κ = 1/12`,
`(R1) = 101.79`, `(R2) = 38.96`, `(R3) = 54`, so `C = 101.8` versus the paper's `102.5 → 105`.
`(R1)` binds in the paper exactly as it does in the model.

---

## 3. What (GRH-D) replaces

### 3.1 Audit (also answers G4)

| paper item | purpose | under (GRH-D) |
|---|---|---|
| Lemma 3.1 Gevrey-2 cutoffs | Mellin truncation | **kept** (not Siegel-related) |
| **Lemma 3.2 explicit hybrid large sieve** | bound the number of low-conductor characters with large `P_{y₁}(χ*,it)`, and the exceptional conductor set | **deleted** — §3.2 |
| **Lemma 3.3 truncated Brun sieve** | bypass L-functions entirely for heavy low-conductor `χ` by sieving the free integer `m'₁` | **deleted** — §3.2 |
| Def 3.4 four-fold weight `(c₀∗c₁∗c₁∗c₁)/(4u₀)!` | (a) local-factor cancellation making the density independent of `m_AP`; (b) *amplification*: `|C₁| = |P|^{u₀}` makes heavy characters rare | (a) **kept** (harmless, still convenient); (b) **deleted** — a **single-fold** weight `c₀` suffices, i.e. `n = m₁p₁⋯p_{k−1}` |
| Lemma 3.5(2) `X_heavy`, `F_bad`, conductor split at `y₁^{3/5}` | Siegel-zero avoidance | **`X_heavy = F_bad = ∅`** — §3.2 |
| Lemma 3.5(4)(a) "`m_AP` free of divisors in `F_bad`" | ditto | **deleted**: *every* modulus `m_AP` in range is admissible |
| Lemma 3.6 bad-conductor geometry; `H₀, K₀, E_gcd, Q_exc, S_bad` cutoffs | excise moduli with bad divisors | **deleted** (skewness excision and the lattice-box geometry are kept) |
| Lemma 5.1 Stark's lemma + Landau–Page repulsion, `|E*_ι| ≤ 1` | one possible exceptional quadratic subfield per `K_ι` | **`E*_ι = ∅`**: a real zero of `ζ_{L_[x]}` near 1 forces, by Stark's lemma, a quadratic subfield `F_[x]` with `ζ_{F_[x]}(β)=0`; `F_[x]/Q` is **abelian**, so `ζ_{F} = ζ·L(s,χ_D)` and (GRH-D) forbids it. Consequence: `dim_{F₂}(E₁×E₂) = 0`, **one** kernel vector suffices instead of three, `R_tot = D_row + 1` |
| Prop 2.6(5)(ii) effective Chebotarev on `L_[x]/K_ι` | kill all other obstruction classes | **unchanged and still needed.** `L_[x] = K_ι(√x)` has degree `2d` and is in general **non-abelian**, so (GRH-D) says nothing about `ζ_{L_[x]}`. The paper uses the Siegel-robust Lagarias–Odlyzko–Weinberger form, which is unconditional, so nothing breaks — but **this is the one place where a non-abelian Dedekind zeta appears, and it is not discharged** |
| the `x_ch` scale `κ_ch > 2δ/3` | `c_St(2d)! ln|Δ_{L_[x]}| ≪ ln x_ch` | **kept**: Stark's lemma is the bridge from abelian GRH to `ζ_{L_[x]}`, and its `(2d)!` is what forces `ln x_ch ≫ L[1/3,2δ/3]`. Not binding on `c` |
| Lemma 5.2 3-adic Hensel square root; Lemma 5.3 blind Dixon fruitfulness | obstacles (iii), (iv) | **unchanged, unconditional** |
| §4 Laplace ensemble, mod-`N` decoupling, path telescoping | obstacle (ii) | **unchanged in structure**; must be re-run at new parameters (**GAP**, §6) |

So: **§5's square certification does *not* need non-abelian GRH.** It needs Stark + unconditional
effective Chebotarev, and (GRH-D) upgrades "at most one exceptional quadratic field per `K_ι`"
to "none". That answers the brief's warning: no part of §5 has to be left untouched.

### 3.2 The one-line replacement for the Siegel machinery

Let `y ≥ 2`, `I(y) = (y/2, y] ∩ Z`, `P(y) = {p prime : y/2 < p ≤ y}`, and
`w_{y,k}(n) = (1/k!)·#{(m₁,p₁,…,p_{k−1}) ∈ I(y)×P(y)^{k−1} : m₁p₁⋯p_{k−1} = n}`.

The paper's whole §3 apparatus is in service of controlling, for each primitive `χ*` mod `r`
dividing the progression modulus, the prime polynomial `P_y(χ*, it) = Σ_{p ∈ P(y)} χ*(p) p^{−it}`.
Under **(GRH-D)**, for every non-principal `χ` mod `r` and every real `t`, the explicit formula gives

```
Σ_{p ≤ x} χ(p) p^{−it}  =  O( √x · log²( r·x·(1+|t|) ) )              (GRH-D)
```

hence `|P_y(χ*,it)| = O(√y log²(ry(1+|t|))) ≤ y^{−2/5}|P(y)|` for `y ≥ y₀`, **uniformly in `r` and
`t`**. Therefore `X_heavy(y) = ∅` and `F_bad(y,u₀) = ∅`: *no* character is heavy and *no*
conductor is exceptional. Lemma 3.2 (hybrid large sieve), Lemma 3.3 (Brun), the conductor split
at `y₁^{3/5}`, and the three/four-fold amplification all become unnecessary; only the principal
character survives and delivers the main term directly.

**GAP (G-a):** I have not written out the resulting lemma. The target statement is

> **Lemma A (GRH short-interval AP asymptotic — GAP).** Assume (GRH-D). Let `(y,k)` be admissible,
> `X ≍ y^k`, `H ≥ X/Δ` with `Δ = exp(O((ln ln N)²))`, `m ≤ X^{1/4−ε}`, `z₀` with
> `gcd(z₀,m) ≤ y^{3/10}`. Then
> `Σ_{n ≡ z₀ (m), n ∈ (X, X+H]} w_{y,k}(n) = (H/m)·ν(X;y,k)·(1 + O(exp(−c(ln ln N)²)))`,
> with `ν(X;y,k) ≍ Z_P(y)^{k−1}/k!` independent of `m`.

Assessment: this is a *strict simplification* of a proof the paper already carries out (its
Lemma 3.5), with the hard half excised. That is the strongest thing I can say without writing it.

Two things (GRH-D) does **not** buy, both checked:

* **Modulus range.** Bounding each character individually gives error `≈ m·X^{1/2+ε}` against main
  term `≈ (X/(mΔ))ν`, so `m ≤ X^{1/4−ε}`. The paper's unconditional `Q_AP ≍ X^{1/2}y^{−1/16}` is
  *better*, because its large sieve averages over characters instead of bounding each. GRH gives
  no improvement here; `X^{1/2}` is the natural ceiling either way. I use the safe `X^{1/4}` in the
  optimisation (it is not binding: at the optimum `ln E_{q₀}/ln z = 0.089`).
* **The Dickman density.** Next subsection. This is the important one.

### 3.3 (GRH-D) does not recover the Dickman density: the factor-2 theorem

The weight `w_{y,k}` detects integers all of whose prime factors lie in one dyadic block `(y/2,y]`
(bar one free factor `m₁`). Its density at `X = y^k` is, from Lemma 3.5(3),
`ν ≍ Z_P(y)^{k−1}/k!` with `Z_P(y) = Σ_{p∈P(y)} 1/p ≍ (ln 2)/ln y`, so with `u := ln X/ln y ≍ k`,

```
ln ν = −u·( ln ln y + ln u ) + O(u) .
```

In the `L[1/3]` regime `y = L[1/3,β]` and `u = cΥ`, so `ln ln y = (1/3)ln n + O(ln ln n)` and
`ln u = (1/3)ln n + O(ln ln n)`: **the two terms are equal**, and

```
ln ν = −(2/3)·c·Λ₁·(1+o(1))        versus       ln ρ(u) = −(1/3)·c·Λ₁·(1+o(1)).
```

Exactly a factor 2. The Dickman gain comes from prime factors spread over *all* scales down to 2
(`ρ(u) = exp(−u ln u − u ln ln u + u + …)`, and `ln ln u ≍ ln ln n ≪ ln n`); any weight whose
support is confined to one dyadic block — or to any block of fixed multiplicative width — pays
`ln ln y` where Dickman pays `ln ln u`. Widening the block to `(y^{1−θ}, y]` for constant `θ` does
not help: all `ln p ≍ ln y`, and the slice-volume corrections are `exp(O(u)) = L[1/3,o(1)]`.

Recovering the Dickman exponent would require counting *all* `y`-smooth numbers in a long-but-not-
complete interval inside an AP of modulus `X^{Ω(1)}` with `y = X^{o(1)}` — i.e. `Ψ(X,y;q,a)` for
`q = X^{Ω(1)}`, `u → ∞`. Published results on smooth numbers in progressions need `q` small
relative to `y`; the character-sum route requires cancellation in `Σ_{n y-smooth} χ(n)`, which
(GRH-D) does not supply for `q = X^{Ω(1)}`. I therefore assert only that I see no route from
(GRH-D) to the Dickman exponent here, not that none exists.

**So `w = 2` is forced, and the factor 2 is a property of the rigorous method, not of Siegel zeros.**

**Consequence (clean, and the sharpest single statement in this report).** Run the skeleton on the
plain GNFS shape: no recursion, no special-`q` descent; `d = δΥ`, `g₀,g₁ ≍ N^{1/d} = L[2/3,1/δ]`,
sieve box `a,b ≤ L[1/3,η]`, rational norm `|ag₁−bg₀| ≍ L[2/3,1/δ]·L[1/3,η]`, algebraic norm
`|f(a,b)| ≍ L[2/3,1/δ + δη]`, relations needed `π(B) = L[1/3,β]`, cost `max(L[1/3,2η], L[1/3,2β])`.
The joint density exponent is `|d| = (w/3)(2/δ + δη)/β` and the relation condition is
`2η − |d| ≥ β`. Balancing sieving against linear algebra sets `2η = 2β`, i.e. `η = β`, whence
`β² = (w/3)(2/δ + δβ)`; minimising the bracket over `δ` gives `δ = √(2/β)` and bracket `= 2√(2β)`,
so `β² = (2w/3)√(2β)`, i.e. `β⁴ = (4w²/9)·2β`, i.e. `β³ = 8w²/9` and

```
c = 2β = (64 w² / 9)^{1/3} :      w = 1  →  1.92300 = (64/9)^{1/3}     (textbook GNFS)
                                  w = 2  →  3.05257 = (256/9)^{1/3} = 2^{2/3}(64/9)^{1/3}.
```

The `w=1` row reproduces the GNFS constant to five digits — an independent check of the density
bookkeeping. The `w=2` row says: **the GNFS/NFS sieve shape, with smoothness certified by a
dyadic-block convolution weight, bottoms out at `(256/9)^{1/3} ≈ 3.053` instead of
`(64/9)^{1/3} ≈ 1.923`, and GRH does not move it.** Closing that gap needs a provable smooth-number
asymptotic of full Dickman strength in arithmetic progressions, which is not a GRH question.

I state this for the GNFS *shape*, not for all algorithms, because it is an optimisation over one
architecture rather than a barrier proof. **The matching barrier statement is the obvious next
step and I have not done it:** R2-A's Theorem C1 derives `c ≥ (8/9)^{1/3}` in model `M_r` from the
Dickman axiom `N2_r`; replacing `N2_r` by the dyadic-weight density should carry the same proof
through to `c ≥ 2^{2/3}(8/9)^{1/3} = 1.5266` for every *rigorous* algorithm in `M_r`. **GAP**, and
offered only as the natural conjecture, not as a result.

---

## 4. The constant

`scripts/grh_opt2.py`, nested grid refinement (11 passes), `out/grh_opt3.log`. Route A = the
paper's architecture (recursive factoring of both the `√N` smooth-ratio cofactors and the
`N^κ` descent cofactors), with every Siegel-zero item from §3.1 removed and all seven parameters
re-optimised.

| `w` | `slack` | `s_W = µ−g` | `c` | `β` | `ρ₀` | `δ` | `κ` | `D` | which constraint binds |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 1.6 | 4.9 | **20.96** | 3.143 | 0.591 | 0.192 | 0.081 | 7.55 | (R1) = (R2) |
| 2 | 1.6 | 2.0 | 18.21 | 2.585 | 0.586 | 0.242 | 0.103 | 5.91 | (R1) = (R2) |
| 2 | 1.6 | 0.0 | 15.56 | 2.060 | 0.575 | 0.315 | 0.137 | 4.33 | (R1) = (R2) |
| 2 | 1.0 | 4.9 | 17.10 | 2.484 | 0.522 | 0.188 | 0.090 | 5.90 | (R1) = (R2) |
| 2 | 1.0 | 0.0 | 12.73 | 1.597 | 0.515 | 0.319 | 0.155 | 3.27 | (R1) = (R2) |
| 1 | 1.0 | 0.0 | 9.65 | 1.141 | 0.425 | 0.297 | 0.175 | 2.26 | (R1) = (R2) |

**The claimed constant is the first row**, because it is the only row that assumes nothing about
the paper's analytic constants beyond what the paper itself proves: `slack = 1.6` is the
inefficiency the paper actually exhibits, and `s_W = 4.9` is the ensemble height overhead the
paper actually uses. The paper adds `≈ 2.5 %` headroom when going from `103.71` to `105`; doing
the same here:

> **Under (GRH-D) [announced 2026-11-20, Lean-formalized, not yet refereed], and modulo the GAPs
> of §6, the paper's machine runs in worst-case expected time `L_N[1/3, 22]` with deterministic
> workspace `L_N[1/3, 7]`, for `β = 3.14, ρ₀ = 0.59, δ = 0.19, g = 5.20, µ = 10.10, λ = 3/4`.**

A factor `105/22 = 4.8` off the paper's constant. If the §3–§4 analytic constants are also
optimised (`slack = 1`, `s_W = 0`), the same skeleton gives `c = 12.73`.

**Workspace.** This improves much more than the time constant, because space *recurses by max*,
not by product: `S(N) ≤ L[1/3,2β] + S(√N)`, and since `2β < C_s` strictly, any `C_s > 2β` closes
the induction (this is exactly how the paper gets `38` from `37.4`). So `C_s = 2β + ε ≈ 6.3`,
quoted as `7`, against the paper's `40`.

**Robustness (computed, not estimated — `scripts/grh_margin.py`, `out/grh_margin.log`).** The
optimum is a balance point of (R1) and (R2); (R3) is slack by a factor `2.2`. The one modelling
choice that could matter is the box margin: §2.2 sets `2η = D`, i.e. one expected survivor per
node, whereas Lemma 4.3's slope-bin and second-moment conditions need *many* survivors at level 0
(the paper takes `2η = 4` against `D₀ = 0.40`, and states `|R_{q₀}| ≥ L[1/3,3.80]`). Re-optimising
with `2η = D + m₀` for a survivor margin `m₀`:

| `m₀` | 0 | 0.2 | 0.5 | 1 | 2 | **4 (paper-sized)** | 8 |
|---|---|---|---|---|---|---|---|
| `c` | 20.96 | 20.98 | 21.00 | 21.04 | 21.12 | **21.26** | 21.53 |

A paper-sized margin costs `1.4 %`; the quoted `22` absorbs `m₀` up to `8`. The reason the
sensitivity is so weak is that `η` enters only through the `δη/β` term of `D_bot`, and the
optimiser compensates by lowering `δ`.

---

## 5. Where the loss sits — intrinsic versus removable

Total `21` against the heuristic `1.92`. Decomposition, in order of size:

### 5.1 The recursion multiplier `1/(1 − 2^{-1/3}) = 4.8473` — **INTRINSIC** (to this architecture)

`c = 4.8473·(β + 2ρ₀)` whenever (R1) binds, which it does everywhere in the table. Origin:
relation generation is *blinded Dixon* — a random `z`, `w = z² mod N`, and Lagrange–Gauss
reduction of `L_w = {(x,y) : x ≡ wy}`. That lattice has determinant `N`, so the shortest vector
has `x₁ y₁ ≍ N`, and the descent needs the *factorisations* of `x₁` and `y₁` into primes of size
`Q₀ = L[2/3,·]`. Three observations:

* The only way to factor a `√N`-sized integer into `L[2/3,·]`-sized primes within `L[1/3,·]` is to
  call the algorithm itself. Trial division to `Q₀` is `L[2/3,·]`; Pollard–Strassen is `Q₀^{1/2}`;
  rigorous Dixon/Lenstra–Pomerance on `x₁` is `L_{x₁}[1/2,·] = L_N[1/2,·]`; ECM's `L_p[1/2,√2]`
  would cost only `L_N[1/3,0.67]` but is **heuristic**.
* Balanced is *optimal*, not merely what the algorithm happens to produce. Costs add, so exponents
  take a **max**: `C ≥ A₁ + (max_i a_i)^{1/3}C` where `Σ a_i = 1` over the cofactors. Since
  `max_i a_i ≥ 1/2` always, the best possible multiplier is `1/(1−2^{-1/3})`, attained at the
  balanced split that Lagrange–Gauss gives for free. Skewing the lattice to get `x₁ ≈ N^{1−ε}`
  makes it strictly worse.
* **Removable only by changing the relation-generation mechanism.** It is the price of rigorous
  *fruitfulness* (Lemma 5.3 needs `w = z²` with `z` known and sealed) plus rigorous relation
  generation. Pre-choosing `x₁, y₁` as products of known primes would require extracting a square
  root mod `N` — as hard as factoring. I see no way around it inside blinded Dixon.

The single most valuable thing this calculation identifies: **a rigorous, `p`-sensitive smoothness
test would remove this multiplier entirely.** Suppose

> **(HST) — GAP, NOT VERIFIED.** There is a Las Vegas algorithm which, given `n` and `y`, returns
> the complete factorisation of `n` if `n` is `y`-smooth and "not smooth" otherwise, in expected
> time `L_y[1/2, √2+o(1)]·(log n)^{O(1)}`.

Then with `ln y = YΛ₂` the test costs `L_N[1/3, 2√(Y/3)]`, both recursive calls disappear, and the
same skeleton gives `c = 10.90` (conservative row) or `6.02` (`slack=1, s_W=0`) —
`out/grh_opt3.log`, route B. **(HST) is the Lenstra–Pila–Pomerance hyperelliptic smoothness test
(and the engine of the rigorous `L_N[1/2,1]` bound of Lenstra–Pomerance 1992).** I attempted to
verify its exact statement and constant and **failed**: the two primary PDFs returned 404 and no
search tool was available. Only `L_N[1/2,1+o(1)]` rigorous expected time for Lenstra–Pomerance
could be confirmed, secondhand. **So route B is reported as conditional on (HST) and is not part of
the claim.** It is the highest-value next check in this direction: if (HST) holds as stated, `c`
drops to about `11` and the rest of the analysis is unchanged. It is also worth asking why the
paper, which is scrupulous about citations, did not use it.

### 5.2 The rigorous-weight factor 2 — **INTRINSIC** (to rigorous smoothness detection)

Costs `(256/9)^{1/3}/(64/9)^{1/3} = 2^{2/3} = 1.587` in the GNFS-shaped comparison, and in the full
architecture moving `w` from 2 to 1 takes `12.73 → 9.65` (a factor `1.32`). Not a Siegel-zero
artefact, not removable by GRH (§3.3). Removable only by a full-Dickman-strength `Ψ(x,y;q,a)`.

### 5.3 The ensemble height overhead `s_W = µ − g = 4.9` — **REMOVABLE**, worth `20.96 → 15.56`

`M = L[2/3,8]` while `G = L[2/3,3]`, so the polynomial's own height, not the sieve region, sets the
norm size at the bottom rung — `D_bot ∝ µ/β` is the dominant descent cost at the optimum
(`D_bot = 7.55` against `D_mid = 0.36`). The NFS floor is `µ ≥ 1/δ = g` (base-`m` expansion attains
it). The paper's gap traces to one explicit inequality chain in Lemma 2.8(2) with an unexplained
`L[2/3,3.9]` margin, in a paper that says it chose "transparent explicit constants rather than
optimizing them". **GAP (G-b):** re-prove Lemma 4.2(2)–(4) (layer-cake sampler, mod-`N` decoupling,
Laplace sub-averaging) with `W = G·(ln N)^{O(1)}` rather than `W = G·L[2/3,4.9]`. The structural
requirement is only `ε_lip = (d+1)Λ₀Δ/W ≤ 1/2` with `Δ ≳ G·poly(d)`, which `s_W = o(1)` satisfies;
but the second-moment unions may genuinely need room, so I did **not** fold this into the claim.
Worth `5.4` units — the largest removable item.

### 5.4 The lemma-level slack `1.6` — **REMOVABLE**, worth `20.96 → 17.10`

Pure constant-chasing in the GRH versions of Lemmas 3.5/4.3/4.4.

### 5.5 Two-sided smoothness at every descent node — **PARTLY REMOVABLE**, small

`D_mid` and `D_bot` both carry a factor 2 because the two-polynomial cancellation
`1 ≡ c_{1,d}c_{2,d}^{-1}φ₁(γ₁(a))φ₂(γ₂(a))^{-1}` needs `f₁(a)` *and* `f₂(a)` smooth, trading the
rational side away. At the bottom rung, where `ln|f_ι| = µΛ₂` and `ln|ag₁−bg₀| ≈ gΛ₂`, using the
rational side instead would replace `2µ` by `µ+g = 2µ − s_W`. Worth something only while `s_W > 0`,
and it changes the telescoping structure, so **GAP** and not claimed.

### 5.6 Not a loss: `2ρ₀`, the descent tree, the two-ring resultant constraint

* `2ρ₀ = 1.18` at the optimum (paper: `3`). Already near its floor: `ρ₀` is squeezed between
  `a_z > 0`, the AP-modulus condition `ρ₀ ≥ 5δ/4`, and `κ = δ/(4ρ₀) < 1` in (R2).
* The descent tree is **free** at this resolution: branching `≈ 0.17Υ ≤ log N`, depth `≤ J/2 ≈
  0.58 ln ln N`, tree size `≤ exp(O((ln ln N)²)) = L[1/3,o(1)]`. `λ` turns out to be irrelevant:
  `D_bot`, which dominates, has no `λ` in it.
* Linear algebra is slack by `2.2×` even with dense Gaussian elimination (`3β`); Wiedemann's `2β`
  is not needed.
* **The R2-A barrier is untouched and unreachable.** It gives `c ≥ (8/9)^{1/3} = 0.96` from the
  Dickman heuristic alone, never using GRH, so GRH cannot weaken it (G3's sharp point). The gap
  between the barrier and what is provable here is `21/0.96 ≈ 22×`; between the barrier and the
  rigorous-weight floor, `3.05/0.96 ≈ 3.2×`.

---

## 6. GAP ledger

Ordered by how much of the claim rests on each.

* **GAP (G-a) — Lemma A (§3.2).** The GRH short-interval AP asymptotic for the single-fold weight
  `w_{y,k}`. *Assessment:* a strict excision from the paper's existing Lemma 3.5 proof; the GRH
  input is the standard explicit-formula bound. Highest confidence of the gaps, but unwritten.
* **GAP (G-c) — Lemmas 4.3, 4.4, 4.6 at the new parameters.** Level-0 rational smoothing, local
  second-moment concentration across all descent levels, and path telescoping must be re-run at
  `β=3.14, ρ₀=0.59, δ=0.19, g=5.20, µ=10.10`. Two specific things to check:
  (i) the AP-modulus admissibility `ln m ≤ ¼ ln X_node` at *every* depth — the paper verifies
  `ln m₁ ≤ 0.51Λ₂`, `ln m₂ ≤ 0.85Λ₂` against `ln Q_AP ≈ 1.05Λ₂` at its parameters; I verified only
  level 0 at mine (`0.089 ≤ 0.25`, comfortable), **not depth ≥ 1**;
  (ii) the per-node failure probability `exp(−c(ln ln N)²)` must beat the tree size
  `exp(O((ln ln N)²))` — the paper has `25` against `1`; the margin at `λ = 3/4` is ample but the
  constant depends on `Λ₀` and hence on the ensemble, i.e. on (G-b).
* **GAP (G-d) — `ParamsValid` and `Lemma 2.8` at the new parameters.** `d = 0.19Υ` must still be
  odd and `≥ 9`, `r₀ ≥ 10`, `J ≥ 4`, `G^{d−J−4} > N` with `g = 1/δ·(1+o(1))`, `Q₀^{r₀} ≤ √N/2`.
  All are asymptotically fine but the effective threshold `N₀` changes and was not recomputed.
* **GAP (G-b) — §5.3.** `µ = g + o(1)` in Lemma 4.2. *Deliberately not used in the claim*; listed
  because it is the largest removable loss.
* **GAP (HST) — §5.1.** The hyperelliptic smoothness test statement and constant. *Not used in the
  claim.* Reference verification failed (404s, no search tool).
* **GAP (model) — `slack` as a uniform multiplier.** Modelling lemma inefficiency as one factor on
  every density exponent, calibrated at `1.6` from a single data point (Lemma 4.3's `0.17` against
  the clean `0.105`), is crude. The true inefficiency may differ by level. This is the weakest
  modelling assumption behind the specific number `21`.
* **GAP (not re-audited) — Lemma 5.1(3) cost.** The paper bounds character sampling by
  `L[1/3,7]`; under (GRH-D) with `κ_ch ≈ 2δ/3 + ε = 0.13` it should be far smaller, and it is in
  any case non-binding (`7 ≪ 21`). Not re-derived.

Finally, the hypothesis itself: **(GRH-D) is an announced, Lean-formalized, unrefereed claim.**
Everything in §3–§5 is conditional on it surviving review, except §3.3's factor-2 statement and
the GNFS calibration, which use no hypothesis beyond the Dickman heuristic.

---

## 7. CLAIMED RESULTS

Exactly these, no more.

**C1 (calibrated cost skeleton — established).** `scripts/grh_opt.py`/`grh_opt2.py` implement a
seven-parameter model of the paper's §6 cost accounting. Fed the paper's own parameters it returns
`c = 101.8` against the paper's `103.71`. Fed the GNFS shape it returns `(64/9)^{1/3} = 1.92300`
with Dickman density. Both are checks, not claims about new mathematics.

**C2 (factor-2 theorem — claimed, with proof in §3.3, no GRH used).** Any smoothness-detection
weight supported on integers whose prime factors lie in a single block `(y^{1−θ}, y]` of fixed
multiplicative width has, in the `L[1/3]` regime, density exponent exactly **twice** Dickman's:
`ln ν = −(2/3)cΛ₁` where `ln ρ(u) = −(1/3)cΛ₁`, `u = cΥ`. Consequently the GNFS-shaped optimum
under such a weight is `c = (256/9)^{1/3} = 3.0526 = 2^{2/3}(64/9)^{1/3}`, and **no algorithm in
this method family — with or without GRH — can reach the heuristic `(64/9)^{1/3} = 1.9230`.**
GRH for Dirichlet L-functions does not help, because the obstruction is the unavailability of
`Ψ(x,y;q,a)` for `q = x^{Ω(1)}`, `y = x^{o(1)}`, not the existence of Siegel zeros.

**C3 (GRH discharge audit — claimed, §3.1; this is G4).** Under (GRH-D) [announced 2026-11-20,
Lean-formalized, not refereed]: Lemma 3.2, Lemma 3.3, the conductor split at `y₁^{3/5}`, the
amplification in Def 3.4, the sets `X_heavy`, `F_bad`, `Q_exc`, `S_bad`, the cutoffs `H₀, K₀,
E_gcd`, the bad-conductor-geometry part of Lemma 3.6 (its skewness excision and lattice-box
geometry are kept), and the Stark/Landau–Page repulsion step of Lemma 5.1
all become unnecessary — by the single bound `Σ_{p≤x}χ(p)p^{−it} = O(√x log²(rx(1+|t|)))`, which
makes every non-principal character light and every conductor admissible. Lemma 5.1's exceptional
set becomes empty (`dim_{F₂}(E₁×E₂) = 0`, one kernel vector instead of three), because Stark's
lemma routes any real zero of `ζ_{L_[x]}` into a **quadratic**, hence abelian, subfield.
**The one place a non-abelian Dedekind zeta appears is Prop 2.6(5)(ii), effective Chebotarev on
`L_[x]/K_ι` (degree `2d`, generically non-abelian); it is *not* discharged by (GRH-D), but it is
used in the unconditional Siegel-robust form, so nothing in §5 has to be left as a gap.**
GRH also does **not** extend the admissible AP-modulus range beyond `X^{1/2}`.

**C4 (the constant — claimed conditionally).** Assume (GRH-D) and the GAPs of §6 (chiefly: the
GRH version of Lemma 3.5, and the re-derivation of Lemmas 4.3/4.4/4.6 and `ParamsValid` at the new
parameters). Then the machine obtained from the paper's `M` (Definition 6.1) by (i) the §3.1 deletions,
(ii) the single-fold weight of §3.2, (iii) one kernel vector instead of three in Step 4, and
(iv) the parameter values `β = 3.14, ρ₀ = 0.59, δ = 0.19, g = 5.20, µ = 10.10, λ = 3/4`,
has worst-case expected running time `L_N[1/3, 22]` (computed `20.96`) and worst-case
deterministic workspace `L_N[1/3, 7]` (computed `6.3`). With the paper's analytic constants also
optimised (`slack → 1`, `µ − g → 0`) the same skeleton gives `L_N[1/3, 12.73]`.
**This is a parameter-optimisation result on top of an audited cost skeleton, not a re-proof of
the underlying lemmas.** I did not re-prove them.

**C5 (loss decomposition — claimed, §5).**
*Intrinsic:* (a) the recursion multiplier `1/(1−2^{-1/3}) = 4.8473`, forced because blinded-Dixon
relation generation must factor two `≈√N` cofactors into `L[2/3,·]`-sized primes, and because
`max_i a_i ≥ 1/2` when `Σ a_i = 1` so the balanced split is optimal; (b) the factor-2 weight loss
of C2. Together these put a floor of `≈ 9.65` on the paper's architecture even with all constants
optimised and the Dickman density granted.
*Removable:* (c) the ensemble height overhead `µ − g = 4.9`, worth `5.4` units (largest single
item); (d) lemma-level slack, worth `3.9`; (e) two-sided node smoothness, small.
*Not a loss:* the descent tree (`L[1/3,o(1)]`, and the ladder ratio `λ` does not even enter the
binding constraint), the smooth-ratio acceptance `2ρ₀ = 1.18`, linear algebra (slack by `2.2×`).

**C6 (the (HST) lever — flagged, NOT claimed).** If a rigorous `p`-sensitive smoothness test with
expected time `L_y[1/2,√2+o(1)]` exists (the Lenstra–Pila–Pomerance hyperelliptic test), the
recursion multiplier of C5(a) disappears and the same skeleton gives `c ≈ 10.9` conservatively,
`6.02` with optimised constants. **I could not verify the statement or the constant** (primary
sources 404, no search tool); only Lenstra–Pomerance's rigorous `L_N[1/2,1+o(1)]` was confirmed,
secondhand. This is the highest-value next check in direction G1.

**C7 (what this does not touch).** The R2-A many-ring sieve barrier (`c ≥ (8/9)^{1/3} = 0.9615`)
uses only the Dickman smoothness heuristic and never GRH, so nothing here weakens it, and nothing
here approaches it. The provable-versus-barrier gap is `21/0.96 ≈ 22×`; the method-family floor
versus barrier gap is `3.05/0.96 ≈ 3.2×`. No construction with `α < 1/3` is offered or suggested.
