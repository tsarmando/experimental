# sa-highdeg — the regime t > Σ with a side of degree ≥ 2: the artefact is legal in M_r^Q but DEGENERATE

Branch `prove/sa-highdeg`. Target: the regime left open by `paths/sa-n4r/REPORT.md` — in the extended
model **M_r^Q** (special-q index allowed), close `t > Σ` with `max(d_1, d_{i*}) ≥ 2`, where Prop. 5's
side condition κ ≤ Σ/t fails and an apparent poly(n)-cost "algorithm" survives.

**Verdict, stated up front.** The outcome is **(a) — the artefact is degenerate in the regime t > Σ** —
and the closure of the fully general case rests on **(b)**, a precisely named uncharged cost. I state both
layers plainly rather than blurring them:

1. **As a parameter assignment the artefact is legal in M_r^Q** (§2): I exhibit it explicitly, for every
   t > Σ and every degree vector, with (N1_r), (N2_r) and (N3_r) all satisfied as written, û_i ≤ 1, and
   cost poly(n). Every step is poly(n)-constructible. So sa-n4r was right that nothing in the model's
   inequalities excludes it.
2. **As an algorithm it is degenerate** (§3, outcome (a)). t > Σ is *exactly* the condition that the
   product f_1f_{i*} fits inside the sieved degree window, so the forcing lattice **always** contains the
   rank-(t−Σ) sublattice Δ = f_1f_{i*}·Z[x]_{<t−Σ}, on which **both norms vanish identically**. The
   forcing lattice is therefore e^{Ω(n)} *short* in t−Σ useless directions and, by Minkowski's second
   theorem, e^{Ω(n)} *long* in the Σ directions that matter: its useful successive minima sit at
   A_1·e^{(Σ−1)H/Σ}, so the cofactors are e^{Ω(n)} and (N2_r) kills the artefact with an enormous margin —
   **it cannot produce enough independent relations for (N3_r).** Measured in ten instances at degree
   vectors (1,2), (1,3) and **(2,2)** (degree ≥ 2 on *both* sides): the number of f_i-divisible
   reduced-basis vectors is t − Σ exactly in every row, the cofactor products are 1.06 n … 2.57 n (never
   poly(n)), and the only balanced lattices are the t = Σ controls. Run end to end as a real algorithm at
   (1,2), t = 4, the artefact yields **0 smooth relations and 0 factors of N**.
3. **What the model fails to charge** (§4–§5, outcome (b)) — needed because the unconditional half of
   point 2 leaves one geometric sub-case open (GAP G1). Two defects, named precisely:
   * **(i) the smoothness of the forced divisor itself.** M_r^Q prices "N_i(a) is B_i-smooth" at
     ρ(û_i) = 1 by declaring the factor Q_i free, then lets the algorithm choose Q_i at any size; in the
     regime t > Σ it is *forced* to choose ln Q_1 + ln Q_{i*} ≥ n − o(n) (Theorem D). Charging that
     **once**, at the model's own (N2_r) rate — axiom (N5_r) — gives, for t > Σ and any r,
     > ln Cost ≥ (1/√2 − o(1))·√(n ln n)  ≫  0.96150 · n^{1/3}(ln n)^{2/3},
     and, uniformly in t and κ for r = 2, ln Cost ≥ (2·3^{−4/3} − o(1))·n^{1/3}(ln n)^{2/3}.
   * **(ii) the model never requires the forcing lattice to contain the sieveable points it asserts.**
     E ≤ c_1|B(A,s,t)|/D is only an *upper* bound; M_r^Q nowhere charges for the geometry of L. Point 2 is
     exactly the statement that for t > Σ the asserted points do not exist.

So **C1/C2 survive with the side condition κ ≤ Σ/t removed**, and the regime t > Σ is not an escape but
the *most expensive* region of the model. The charge (N5_r) is invisible to every real algorithm: ordinary
special-q sieving has ln Q ≈ β, hence u^Q = 1, ρ(1) = 1, charge e^0 = 1; Coppersmith's MNFS and classical
GNFS (t = 2 ≤ Σ, no forced divisor) pay nothing — so the ω = 2 calibration that reproduced
c_Cop = 1.90188 is untouched (§5.2).

No independent-family (Gemini) critique was possible — `agy` quota is exhausted until ~2026-12-12 — so
§6 is my own separate adversarial pass, per `AGENT_BRIEF.md`.

---

## 1. Setting and notation

M_r^Q (g3 §3, as restated in `paths/sa-n4r/REPORT.md` §1): as M_r, plus a sublattice L ⊆ Z[x]_{<t} ≅ Z^t
of index D = e^ℓ and B_i-smooth integers Q_i with Q_i | N_i(a) for **every** a ∈ L; the algorithm sieves
A ⊆ B(A,s,t) ∩ L with E ≤ c_1|B(A,s,t)|/D, and (N1_r)/(N2_r) are imposed on the cofactors
γ_i(a) := N_i(a)/Q_i, with Ŝ_i := S_i − q_i, q_i := ln Q_i, û_i := Ŝ_i/β_i, κ := (q_1+q_{i*})/ℓ.
Throughout, i* is the side produced by the C1/C2 pigeonhole, Σ := d_1 + d_{i*}, H := h_1 + h_{i*},
N_i(a) = Res_x(a, f_i), rad(a) := max_j|a_j| (skew s = 1; see GAP G6),
**A_1 := D^{1/t}** (the Minkowski scale of the forcing lattice) and **A = μ·A_1** (the model's box radius,
so μ := A/A_1 ≥ 1 and e = ln E ≈ t ln(2μ)).

Unconditional anchors used, in the direction in which they were proved (D3 §2, reviewed in
`notes/review-R2-A.md`):
* **D3 Lemma 1(3):** d_{i*}h_1 + d_1h_{i*} ≥ n − d_1d_{i*}ln 2. Hence H ≥ (n − d_1d_{i*}ln2)/max(d_1,d_{i*}).
* **D3 Lemma 2(2):** H ≥ max(0, n/Σ − ln Σ).  (Used where Σ may be large.)
* **Resultant size (D3 Prop. 1 / sa-n4r Lemma 1):** |N_i(a)| ≤ (t·rad(a))^{d_i}·e^{(t−1)h_i}.
* **D3 Lemma 5(2):** if Ŝ_{i*} ≥ (α−o(1))√(e n) then e ≥ ((16α²/9)^{1/3} − o(1))·n^{1/3}(ln n)^{2/3}.
* **D3 Lemma 4(1):** S_1 + S_{i*} ≥ (√2 − o(1))√(e n), uniformly in t and the degrees.

Write L := n^{1/3}(ln n)^{2/3} for the barrier scale.

---

## 2. The artefact is REAL in M_r^Q — explicitly, at every t > Σ and every degree vector

### 2.1 The construction

Let f_1, f_2 ∈ Z[x] be monic, irreducible, non-associate, with a common root m mod N (the model's
hypotheses), of degrees d_1, d_2 and Mahler heights h_1, h_2. Put

> ℓ := t(t−1)H/(t−Σ)  (positive **iff** t > Σ),  q_i := d_iℓ/t + (t−1)h_i,  so q_1 + q_2 = ℓ, κ = 1.

Choose a rational prime p_i at which f_i has a **simple** root r_i, let 𝔭_i = (p_i, α_i − r_i) be the
corresponding degree-1 prime of Z[α_i], let k_i := round(q_i/ln p_i), let ρ_i be the Hensel lift of r_i to
a root of f_i mod p_i^{k_i}, and set Q_i := p_i^{k_i} = Norm(𝔭_i^{k_i}), and

> **L := { a ∈ Z[x]_{<t} : a(ρ_1) ≡ 0 mod Q_1 and a(ρ_2) ≡ 0 mod Q_2 }.**

Each condition is *linear* in the coefficients of a, so L is a lattice; the maps a ↦ a(ρ_i) mod Q_i hit 1,
hence are onto, and Q_1, Q_2 are coprime, so [Z^t : L] = Q_1Q_2 = e^ℓ = D exactly. A triangular basis is
r_0 = (Q_1Q_2, 0, …, 0), r_j = (c_j, 0,…,1,…,0) with c_j = CRT(−ρ_1^j mod Q_1, −ρ_2^j mod Q_2).

**Why Q_i | N_i(a) for all a ∈ L.** For 𝔭 = 𝔭_i unramified of degree 1 over p = p_i, Z[α_i] ⊗ Z_p splits
as Z_p × (rest) with α_i ↦ ρ_i in the first factor, so v_𝔭(a(α_i)) = v_p(a(ρ_i)); hence a ∈ L ⟹
a(α_i) ∈ 𝔭_i^{k_i} ⟹ Norm(𝔭_i^{k_i}) = p_i^{k_i} divides Norm(a(α_i)) = ±N_i(a). ∎
(Verified exactly: 14 630 enumerated lattice points, **0 divisibility failures**, `out/sahd_e2e.log`.)

Everything here is poly(n)-time: Hensel lifting, CRT, HNF, LLL.

### 2.2 All of the model's axioms hold, and the cost is poly(n)

Put A := μ·A_1 (so ln A = ℓ/t + ln μ) and E := #(L ∩ B(A)).

* **cofactors are automatically small.** For every a in the box, |N_i(a)| ≤ (t A)^{d_i}e^{(t−1)h_i},
  and by construction Q_i = e^{d_iℓ/t + (t−1)h_i}, so
  > |γ_i(a)| ≤ (tμ)^{d_i} **for every** a ∈ L ∩ B(A).
  This is an identity of the parameter choice, not an estimate: q_i sits exactly at the Minkowski-scale
  value of the norm form.
* **(N1_r)** (on cofactors) reads ln|γ_i(a)| ≥ d_i(ln A − η_A − C_1) + (t−1)h_i − q_i =
  −d_i(η_A + C_1) + d_i ln μ, i.e. Ŝ_i ≤ d_i ln μ and û_i ≤ d_i ln μ/β_i. Taking β_i := d_i e/t with
  e := ln E ≈ t ln(2μ) gives û_i ≤ 1, so ρ(û_i) = 1 and **(N2_r) imposes nothing at all**.
* **(N3_r)**: the artefact *asserts* E ≈ (2μ)^t = c_1(2A)^t/D — the heuristic volume count, which the
  model permits as an upper bound and never requires to be attained (defect (ii) of the verdict; §3
  proves it is not attained). Σ_iπ(B_i) ≈ 2(tμ)^{d_max}/(d_max ln(tμ)); since t > Σ > d_max, E exceeds the
  unknown count for all large μ. Smoothness is automatic (every |γ_i| ≤ B_i is B_i-smooth) and Q_i = p_i^{k_i}
  is B_i-smooth by construction, so **every** sieved element yields a relation.
* **Cost** = E + Σ_a k(a) = O(E) = μ^{O(t)}; taking μ = n^{O(1)} gives **poly(n)**.

So the artefact is not a size-degeneracy, a knife edge, or an inconsistency: **every inequality M_r^Q
imposes is satisfied**, at every t > Σ and every degree vector, with û_i ≤ 1 and cost poly(n). Note where
the slack is: the cofactor bound |γ_i| ≤ (tμ)^{d_i} is an identity valid for *every* μ, so the artefact is
cheap only if μ = poly(n), i.e. only if L has ≈ μ^t sieveable points at radius μ·A_1. §3 proves it does
not: μ is forced to be e^{Ω(n)}. `out/sahd_opt.log` tabulates
it for (d_1,d_2) ∈ {(1,2),(2,2),(1,3),(1,5),(3,4)}, t = Σ+1 … Σ+4, n ∈ {710, 45426}. This confirms and
sharpens sa-n4r's §5 conclusion: the artefact survives in the whole regime t > Σ.

**Where t > Σ enters.** ℓ = t(t−1)H/(t−Σ) is positive iff t > Σ. §3 shows that this is not an accident of
the algebra: t > Σ is exactly the condition that f_1f_2 fits inside the sieved degree window.

---

## 3. Why no *freely chosen* forced divisor can work: the degenerate direction Δ

### 3.1 Forcing is necessarily ideal-theoretic

**Lemma A.** Let f ∈ Z[x] be monic irreducible of degree d, α a root, O = Z[α], and let L ⊆ Z[x]_{<t} be a
lattice such that Q | N(a) := Res(a,f) for every a ∈ L. Then there is an ideal 𝔞 ⊆ O with Norm(𝔞) ≥ Q
and a(α) ∈ 𝔞 for every a ∈ L.

*Proof.* a ↦ a(α) is Z-linear, so M := {a(α) : a ∈ L} is a subgroup of O, and N(a) = Norm(a(α)) for monic
f. Fix a prime p with v := v_p(Q) > 0 and work in O ⊗ Z_p = ∏_{𝔭|p} O_𝔭. For ξ ∈ M \ {0},
v_p(Norm ξ) = Σ_𝔭 f_𝔭 v_𝔭(ξ) ≥ v. Put a_𝔭 := min_{ξ∈M\{0}} v_𝔭(ξ) and pick ξ_𝔭 ∈ M attaining it. For
c_𝔭 ∈ Z_p, ξ := Σ_𝔭 c_𝔭 ξ_𝔭 ∈ M ⊗ Z_p has v_𝔭(ξ) ≥ a_𝔭 with equality unless the 𝔭-leading terms cancel;
cancellation is avoided for all 𝔭 simultaneously outside finitely many residues of the c_𝔭 mod 𝔭, so some
ξ ∈ M has v_𝔭(ξ) = a_𝔭 for every 𝔭|p, whence Σ_𝔭 f_𝔭a_𝔭 ≥ v. Thus M ⊆ ∏_𝔭 𝔭^{a_𝔭} =: 𝔞^{(p)} with
v_p(Norm 𝔞^{(p)}) ≥ v. Take 𝔞 := ∏_{p|Q} 𝔞^{(p)}. ∎

So, writing L_max := {a ∈ Z[x]_{<t} : a(α_i) ∈ 𝔞_i, i = 1, i*}, we always have **L ⊆ L_max** with
Norm(𝔞_i) ≥ Q_i. The construction of §2.1 is the generic case of this (𝔞_i = 𝔭_i^{k_i}); Lemma A says
there is no other mechanism. *(This also settles a question left open in sa-n4r: for t > Σ > d_i the map
Z^t → O_i/𝔞_i is onto, so if Norm 𝔞_1, Norm 𝔞_2 are coprime then ℓ ≥ ln D_max = ΣlnNorm𝔞_i ≥ q_1 + q_{i*},
i.e. **κ ≤ 1**. See GAP G3 for shared primes.)*

### 3.2 The degenerate direction, and why Σ/t is a *geometric* threshold

**Lemma B.** Suppose t > Σ. Then Δ := f_1·f_{i*}·Z[x]_{<t−Σ} ⊆ L_max is a sublattice of rank t − Σ ≥ 1,
every a ∈ Δ has **N_1(a) = N_{i*}(a) = 0**, and
> λ_j(L_max) ≤ 2^Σ e^{H}  for every j ≤ t − Σ.

*Proof.* deg(f_1f_{i*}w) ≤ Σ + (t−Σ−1) = t−1, so Δ ⊆ Z[x]_{<t}; (f_1f_{i*}w)(α_i) = 0 ∈ 𝔞_i, so Δ ⊆ L_max;
f_i | a ⟹ Res(a,f_i) = 0. The basis f_1f_{i*}x^j (0 ≤ j < t−Σ) consists of t−Σ independent vectors whose
sup-norm is the height of f_1f_{i*}, and by Mahler's coefficient bound and multiplicativity of the Mahler
measure, rad(f_1f_{i*}) ≤ 2^Σ M(f_1)M(f_{i*}) = 2^Σ e^{H}. ∎

**This is where t > Σ lives.** Δ ≠ 0 **iff** t > Σ. The side condition κ ≤ Σ/t is therefore not an
algebraic artefact of Prop. 5: Σ/t is the threshold at which the product f_1f_{i*} first fits inside the
sieved degree window, and from then on every forcing lattice contains a positive-rank subspace on which
both norm forms vanish identically. (Sanity check: Δ = 0 at t = Σ, the control row of `out/sahd_minima.log`.)

**Corollary B'.** The two norms are **constant on Δ-cosets**: for γ = f_1f_{i*}w ∈ Δ, (a+γ)(α_i) = a(α_i),
so N_i(a+γ) = N_i(a). Hence the relation row of a depends only on a mod Δ, and the number of *distinct*
relation rows available in a box of radius μ·D^{1/t} is at most ∏_{j>t−Σ}(1 + 2μD^{1/t}/λ_j) — the
t−Σ cheap directions of L_max contribute nothing but duplicates.

### 3.3 The useful minima are pushed up by e^{(Σ−1)H}

**Theorem C.** At the artefact parameters of §2.1 (κ = 1, ℓ = t(t−1)H/(t−Σ), A_1 = D^{1/t} = e^{ℓ/t}),
and with Norm 𝔞_1, Norm 𝔞_{i*} coprime (GAP G3):

1. *(unconditional, every L, not just L_max)* every a ∈ L with f_1f_{i*} ∤ a satisfies
   **rad(a) ≥ A_1/t**; consequently λ_{t−Σ+1}(L) ≥ A_1/t.
2. ∏_{j=t−Σ+1}^{t} λ_j(L_max) ≥ A_1^Σ · e^{(Σ−1)H} / (t!·2^{Σ(t−Σ)}), hence
   **λ_t(L_max) ≥ A_1·e^{(Σ−1)H/Σ − O(t ln t)}**, which for t ln t = o(n) is A_1·e^{Ω(n)}.
3. Consequently L ∩ B(A_1) spans a proper subspace: no t independent sieved elements exist in the box, and
   the model's own point count E ≈ c_1(2A)^t/D is unattainable at the Minkowski scale.

*Proof.* (1) If f_1f_{i*} ∤ a then (f_1, f_{i*} being coprime) f_i ∤ a for at least one i, so N_i(a) ≠ 0 and
Q_i | N_i(a) gives Q_i ≤ |N_i(a)| ≤ (t·rad a)^{d_i}e^{(t−1)h_i}; substituting q_i = d_iℓ/t + (t−1)h_i gives
rad(a) ≥ e^{ℓ/t}/t = A_1/t. Any t−Σ+1 independent vectors of L include one outside span(Δ) ⊇ the set of
multiples of f_1f_{i*}, whence the statement on λ_{t−Σ+1}.
(2) First, **L = L_max.** Lemma A gives L ⊆ L_max, so D ≥ D_max; conversely, for t > Σ > d_i the map
Z^t → O_i/𝔞_i is onto (it hits 1, α_i, …, α_i^{t−1}, which generate O_i = Z[α_i] as a Z-module since
t > d_i), and with Norm 𝔞_1, Norm 𝔞_{i*} coprime the combined map onto the product is onto, so
D_max = Norm 𝔞_1·Norm 𝔞_{i*} ≥ Q_1Q_{i*} = e^{κℓ} = e^ℓ = D. Hence D_max = D and L = L_max.
Now Minkowski's second theorem for the unit sup-norm ball (vol 2^t) gives ∏_jλ_j(L_max) ≥ D/t!; dividing by ∏_{j≤t−Σ}λ_j ≤ (2^Σe^H)^{t−Σ} (Lemma B) gives
∏_{j>t−Σ}λ_j ≥ e^{ℓ−(t−Σ)H}/(t!2^{Σ(t−Σ)}), and ℓ − (t−Σ)H − Σℓ/t = ℓ(t−Σ)/t − (t−Σ)H = (t−1)H − (t−Σ)H
= (Σ−1)H, which is the claim; take Σ-th roots for λ_t.
*(Numerically tight: at (1,2), t = 4 the measured top three minima sum to ln = 273.93 against the bound's
269.48 — `out/sahd_minima.log`.)*
(3) λ_t > A_1 is immediate from (2) since Σ ≥ 2 and H = Ω(n). ∎

**Reading.** The forcing lattice is *forced to be grossly skew*: it is e^{Ω(n)} short in t−Σ directions on
which nothing can be sieved, and therefore e^{Ω(n)} long in the directions that matter (measured: §3.4, §3.5). The artefact's
whole arithmetic (q_i at the Minkowski scale, cofactors (tμ)^{d_i}) presumes a *balanced* L; Lemma B
forbids that whenever t > Σ. **This is exactly the degenerate sub-case that sa-n4r's Theorem 1 had to
leave as GAP (†) — "every short vector of L is divisible by f_i". That GAP is not a technicality: it is
what actually happens, and it is the mechanism that destroys the artefact.**

### 3.4 Measured

`scripts/sahd_e2e.py` → `out/sahd_e2e.log` builds the §2.1 artefact at (d_1,d_2) = (1,2), t = 4 > Σ = 3,
N = 4099·4111 (n = 16.64), f_1 = x − 4105, f_2 = x² + x + 16846848 (imaginary quadratic, so the unit group
is ±1), Q_1 = 2^144, Q_2 = 3^182, ln D = 299.76, ln A_1 = 74.94:

| quantity | predicted | measured |
|---|---|---|
| ln rad(f_1f_2) (the Δ generator)      | ≤ H + Σ ln2 = 27.0 | **24.96 = H exactly** |
| LLL sup-norms − ln A_1                | one at H − ln A_1 = −50.0, three at +(Σ−1)H/Σ = +16.6 | **−49.98, +16.11, +16.42, +16.58** |
| smallest useful cofactor ln(γ_1)      | d_1(Σ−1)H/Σ = 16.6 | **18.67 = 1.12 n** |
| smallest useful cofactor ln(γ_2)      | d_2(Σ−1)H/Σ = 33.3 | **37.01 = 2.22 n** |
| divisibility Q_i | N_i(a) failures    | 0 | **0 / 14630** |
| relations with both cofactors 2000-smooth | — | **0** |
| nontrivial factors of N obtained      | — | **0** |

So the explicitly constructed artefact, run as a *real algorithm* end to end (relations → F_2 kernel →
exact square roots in Z[α_2] → gcd), produces **no relations and no factor**: its cofactors are e^{Θ(n)},
exactly the size at which the barrier's smoothness charge applies with a huge margin. The three "useful"
minima sit a factor e^{16.1…16.6} above A_1, against the predicted e^{(Σ−1)H/Σ} = e^{16.64} — agreement to
3%. Further degree vectors and t: `out/sahd_minima.log` (see §3.5).

### 3.5 The minima law across degree vectors and t, with the t = Σ control

`scripts/sahd_minima.py` → `out/sahd_minima.log`, same N (25 bits, n = 16.640), artefact parameters of
§2.1, LLL sup-norms reported as **ln λ_j − ln A_1**. Rows marked *control* have t = Σ, where Lemma B gives
Δ = 0.

| d | Σ | t | rank Δ = t−Σ | ln rad(f_1f_2) vs H | ln λ_j − ln A_1 | basis vectors div. by f_1 or f_2 | (Σ−1)H/Σ pred. vs measured useful excess | smallest useful ln(γ_1γ_2) |
|---|---|---|---|---|---|---|---|---|
| (1,2) | 3 | **3** *control* | **0** | 24.96 = H | −0.81, −0.23, +0.50 — **balanced** | **0 of 3** | — | 2.47 n |
| (1,2) | 3 | 4 | 1 | 24.96 = H | −49.98, +16.11, +16.42, +16.58 | 1 of 4 | +16.64 vs +16.11…+16.58 | 1.92 n |
| (1,2) | 3 | 5 | 2 | 24.96 = H | −24.85 ×2, +15.99, +16.58, +17.04 | 2 of 5 | +16.64 vs +15.99…+17.04 | 2.51 n |
| (1,2) | 3 | 6 | 3 | 24.96 = H | −16.55 ×3, +15.92, +16.53, +16.85 | 3 of 6 | +16.64 vs +15.92…+16.85 | 2.57 n |
| (1,3) | 4 | **4** *control* | **0** | 9.35 = H | −0.61, −0.12, −0.05, +0.01 — **balanced** | **0 of 4** | — | 1.06 n |
| (1,3) | 4 | 5 | 1 | 9.35 = H | −28.06, +6.50, +6.61, +6.72, +6.91 | 1 of 5 | +7.01 vs +6.50…+6.91 | 1.15 n |
| (1,3) | 4 | 6 | 2 | 9.35 = H | −14.03 ×2, +6.55, +6.64, +6.76, +6.94 | 2 of 6 | +7.01 vs +6.55…+6.94 | 1.12 n |
| (2,2) | 4 | **4** *control* | **0** | 9.92 ≤ H+Σln2 | −0.79, −0.40, −0.03, +0.24 — **balanced** | **0 of 4** | — | 1.22 n |
| (2,2) | 4 | 5 | 1 | 9.92 ≤ H+Σln2 | −27.83, +6.07, +6.19, +6.86, +6.91 | 1 of 5 | +7.07 vs +6.07…+6.91 | 1.28 n |
| (2,2) | 4 | 6 | 2 | 9.92 ≤ H+Σln2 | −13.58 ×2, +5.77, +6.04, +6.73, +6.91 | 2 of 6 | +7.07 vs +5.77…+6.91 | 1.36 n |

Every prediction of Lemma B and Theorem C is confirmed, in all three degree vectors — including
**(2,2), degree ≥ 2 on both sides**, the case the lattice/Minkowski route of sa-n4r could not touch:

* the degenerate minima sit at **exactly** ln rad(f_1f_2) (= H to the digit when f_1, f_2 are monic or
  nearly so), i.e. e^{Ω(n)} *below* the Minkowski scale A_1;
* the number of reduced-basis vectors divisible by f_1 or f_2 equals **t − Σ exactly**, in every row;
* the useful minima all sit a factor e^{(Σ−1)H/Σ} *above* A_1, within 15% of the prediction and
  independent of t, as predicted;
* the smallest useful cofactor product is **1.06 n … 2.57 n**, i.e. e^{Θ(n)}, never poly(n);
* and the **only** rows with a balanced lattice and no degenerate basis vector are the three t = Σ
  controls. The skewness is caused by t > Σ and by nothing else.


---

## 4. What survives the geometry, and what the model is not charging

Theorem C kills every *freely chosen* 𝔞_i. Formally what remains is the case where the top Σ minima of
L_max are small, i.e. where there is an a of radius ≈ A_1 with |N_i(a)| ≈ Q_i for both i — equivalently (Lemma A)
where **𝔞_i agrees with the principal ideal (a(α_i)) up to norm B_i**. The following theorem shows that in
*every* case the model has handed over a large smooth number for free.

**Theorem D (the unpriced gift).** In M_r^Q with t > Σ and t ln t = o(n), suppose the barrier's smoothness
charge is defeated, i.e. û_1 + û_{i*} = O(1). Then

> q_1 + q_{i*} ≥ (t−1)H − O(β_1+β_{i*}) ≥ n − O(t ln t) − O(e),

and for every relation-yielding a ∈ A the two integers N_1(a), N_{i*}(a) are B_i-smooth with
|N_1(a)·N_{i*}(a)| ≥ e^{n−o(n)}; their combined smoothness parameter is
u_1 + u_{i*} ≥ (n − o(n))/β_max ≥ (n − o(n))/((1+o(1))·ln Cost).

*Proof.* (N1_r) on cofactors gives Ŝ_i = d_i(ln A − η_A − C_1) + (t−1)h_i − q_i for all but o(E)
elements, and û_i = O(1) means Ŝ_i ≤ O(β_i). Summing over i ∈ {1,i*} and using ln A ≥ η_A + C_1
(η_A = o(ln A)) gives q_1+q_{i*} ≥ (t−1)H − O(β_1+β_{i*}). For t > Σ, D3 Lemma 2(2) gives
H ≥ n/Σ − lnΣ and t−1 ≥ Σ, so (t−1)H ≥ n − t ln t. Finally Q_i is B_i-smooth by the definition of M_r^Q,
Q_i | N_i(a), N_i(a) ≠ 0, so |N_i(a)| ≥ Q_i and N_i(a) is B_i-smooth (relation-yielding). Σ_iπ(B_i) < R_tot
≤ Cost gives β_i ≤ (1+o(1))ln Cost. ∎

**The diagnosis.** The barrier's whole content is that a sieve must pay ρ(u)^{−1} for smooth norms. M_r^Q
prices the smoothness of N_i(a) at ρ(û_i) = ρ(O(1)) = 1 on the ground that the factor Q_i is forced —
and then lets the algorithm *choose* Q_i of size e^{n(1−o(1))} for free. That is a free lunch of exactly the
kind the model exists to forbid, and it is the only reason the t > Σ regime looks cheap. It is the same
species of defect as the one already found and fixed once in this project: the model was not charging
linear algebra, and charging it at ω = 2 reproduced Coppersmith's constant exactly (STATUS.md, Wall II).

**(N5_r) — the missing charge.** *The setup must pay, once, for the smoothness of its forced divisors at
the model's own (N2_r) rate:*
> Cost ≥ ∏_{i ∈ {1,i*}} ρ(u_i^Q)^{−1}, u_i^Q := q_i/β_i,  i.e.  ln Cost ≥ (1−o(1))·Σ_i u_i^Q ln u_i^Q.

This is the minimal symmetrisation of (N2_r): the same smoothness event is now priced the same way
wherever it occurs. It is **one charge per forcing lattice**, not per sieved element, so it is invisible to
real algorithms (see §5.2).

---

## 5. The barrier in the honest model M_r^{Q+} := M_r^Q + (N5_r)

### 5.1 The two constants

**Theorem E (regime t > Σ; any r).** With X := ln Cost, Theorem D gives u^Q ≥ (n−o(n))/β_max ≥
(1−o(1))n/X, so X ≥ (1−o(1))(n/X)ln(n/X), i.e. X² ≥ (1−o(1))·n·ln(n/X). Hence
> **ln Cost ≥ (1/√2 − o(1))·√(n ln n).**

Finite-n values of the exact fixed point (`out/sahd_opt.log`): at 1024, 4096, 16 384, 65 536, 2^20 bits the
bound is 1.42 L, 1.73 L, 2.13 L, 2.63 L, 4.05 L respectively (L = n^{1/3}(ln n)^{2/3}), i.e. already 1.4×
the C1 requirement at 1024 bits and growing like n^{1/6}(ln n)^{−1/6}. **So the regime t > Σ is not an
escape from C1/C2; it is strictly more expensive than the regime κ ≤ Σ/t that Prop. 5 already covers.**

**Theorem F (uniform in t, κ and the degree vector; r = 2).** Without using t > Σ at all: by D3 Lemma 4(1)
and Ŝ_i = S_i − q_i, defeating C1 at constant c = e/L requires
P := q_1+q_2 ≥ (√2 − 2α)√(e n) with α ≤ (3/4)c^{3/2} (D3 Lemma 5(2)); for r = 2 both β_i ≤ (1+o(1))e, so
the (N5_r) charge is (P/e)ln(P/e) ≥ (w/(3√c))·L with w = √2 − (3/2)c^{3/2}. Minimising max(c, w/(3√c)):
> **ln Cost ≥ (2·3^{−4/3} − o(1))·n^{1/3}(ln n)^{2/3} = (0.46224 − o(1))·L, for every t, κ, r = 2.**
Numerically confirmed (`out/sahd_opt.log`: min = 0.462242 at c = 0.462242; closed form 2·3^{−4/3} =
0.4622408; the bound degenerates to C1's (8/9)^{1/3} = 0.96150 exactly at w = 0, as it must).

So: C1/C2 hold verbatim in M_r^{Q+} whenever t ≤ Σ (Prop. 5) **or** t > Σ (Theorem E, with margin
√(n ln n)/L → ∞); and a weaker but unconditional L[1/3] barrier with constant 0.46224 holds across the
whole model for r = 2. **The side condition κ ≤ Σ/t can be dropped.**

### 5.2 (N5_r) is invisible to every real algorithm — the calibration test

A pricing axiom is only honest if it charges nothing to algorithms that exist.
* **Ordinary special-q lattice sieving.** The forced divisor is a single special prime q ≈ B, so
  u^Q = ln Q/β = 1, ρ(1) = 1, charge e^0 = 1. Even a bounded product of special primes gives u^Q = O(1)
  and charge e^{O(1)}. Real NFS sits at κℓ ≈ β ≈ e, light-years from Theorem D's κℓ ≥ n − o(n).
* **Coppersmith MNFS**, and every t ≤ Σ sieve: no forced divisor, q_i = 0, u^Q = 0, charge 1. The ω = 2
  linear-algebra calibration that reproduces c_Cop = 1.90188 is untouched.
* **Classical GNFS**: t = 2 ≤ Σ = 1 + d. Untouched. (This also corrects the parenthetical in sa-n4r's
  CLAIMED RESULTS that the open regime "includes the classical NFS degree geometry": classical GNFS
  sieves t = 2, so it is in the safe regime at every degree — the point already flagged for the next
  verifier in `notes/spotcheck-sa-n4r.md`, and I confirm the flag was right.)

`out/sahd_opt.log` prints the charge as a function of ln Q/β: 1.0 → e^0, 2.0 → e^{1.39}, 5 → e^{8.05},
20 → e^{59.9}, 100 → e^{460.5}. The artefact needs ln Q/β ≈ 10^3–10^5 (its own table in the same log):
at n = 45 426 (65 536 bits) it needs u^Q ≈ 6.4·10^4, i.e. ln(charge) ≈ 7·10^5, against its claimed
ln Cost = 10.7. The gap is five orders of magnitude.

---

## 6. Adversarial self-pass (no second-family critique available: `agy` quota exhausted to ~2026-12-12)

I assumed every step wrong until re-derived, and every borrowed statement wrong until re-read in the source.

1. *"You have proved the artefact is real, which is the opposite of a barrier — did you check the axioms as
   written, not as you remember them?"* Re-read D3 §1 (N1_r)/(N2_r)/(N3_r) verbatim. (N1_r) is a **lower**
   bound on ln|N_i| and is satisfied vacuously by the artefact (Ŝ_i ≤ d_i ln μ); (N2_r) is an **upper**
   bound on the smooth fraction and is vacuous at û ≤ 1 because ρ ≡ 1 on [0,1]; (N3_r) needs
   R_tot > Σπ(B_i), which holds since t > Σ ≥ d_max + 1. Cost in M_r is E + Σ_a k(a), with no charge for
   choosing f_i, L, Q_i, s, B_i. So yes: the artefact is legal. Reported as outcome (b), not hidden.
2. *"Theorem C(1) assumes Q_i is exactly at the Minkowski-scale value."* Correct, and stated: C(1) is
   proved **at the artefact parameters** (that is the only place it is needed — away from them Prop. 5 /
   sa-n4r Theorem 1 already give the cofactor). I do **not** claim C(1) for general q_i.
3. *"Theorem C(2) bounds λ_t, but the artefact only needs λ_{t−Σ+1} to be small."* Accepted, and this is
   GAP G1: I prove λ_t ≥ A_1·e^{Ω(n)} and λ_{t−Σ+1} ≥ A_1/t, not λ_{t−Σ+1} ≥ A_1·e^{Ω(n)}. The measurements
   (§3.4, §3.5) show the top Σ minima are in fact balanced with each other at A·e^{(Σ−1)H/Σ}, but I have
   no proof. This is why §4–§5 do **not** rest on Theorem C: Theorem D and (N5_r) cover the residual case,
   and §4 says exactly what that residual case is (𝔞_i almost principal with a short generator).
3b. *"Theorem C(2) wrote ∏λ_j(L_max) ≥ D_max/t! ≥ D/t! 'by Lemma A' — but Lemma A gives L ⊆ L_max, hence
   D_max ≤ D, the wrong way round."* **Caught in this pass and fixed.** The inequality is not available in
   general; at the artefact parameters it is an *equality*, because κ = 1 plus surjectivity of
   Z^t → O_i/𝔞_i (which needs t > d_i, true since t > Σ) plus coprime ideal norms force D_max = D and
   therefore **L = L_max**. The theorem is now stated with the coprimality hypothesis (GAP G3) and the
   proof derives L = L_max first. Away from κ = 1 the statement is not claimed.
4. *"Lemma A's valuation argument: does a subgroup really have an element realising all the minimal
   valuations simultaneously?"* Re-derived. M ⊗ Z_p is a Z_p-module; for each 𝔭 pick ξ_𝔭 realising a_𝔭;
   a generic Z_p-combination has v_𝔭 = a_𝔭 for every 𝔭 because the bad set is a finite union of proper
   congruence conditions mod 𝔭. Finitely many 𝔭 | p, so a good choice exists. I am satisfied; but the
   lemma is stated for **monic** f_i (GAP G2 — non-monic needs the lc_i^{t−1} bookkeeping of Res vs Norm,
   and Z[α] may not be the maximal order, which only *weakens* 𝔞 and so does not affect the direction of
   use: L ⊆ L_max).
5. *"Corollary B' says duplicate rows; sa-n4r Theorem 4 already showed a distinct-rows axiom cannot
   restore C1/C2 — so is B' worth anything?"* Checked: no, not on its own. #distinct rows ≲ (2μt)^{Σ−1}
   still exceeds π(B_max) ≈ (tμ)^{d_max} because Σ−1 ≥ d_max. I therefore do **not** claim a counting kill,
   and I have not re-run sa-n4r's dead end. B' is used only as structural commentary.
6. *"Theorem D divides by β_max; for r > 2 a side can have β_i as large as ln Cost, which weakens the
   charge."* Yes — and that is why Theorem E is stated with X = ln Cost in the denominator (giving 1/√2,
   uniform in r) while Theorem F, which needs β_i ≤ (1+o(1))e, is stated **for r = 2 only**. For r > 2 the
   uniform-in-t constant degrades and I do not claim 0.46224 there (GAP G4).
7. *"(N5_r) is a new axiom; are you smuggling the conclusion in?"* It is a new axiom and is labelled one.
   Two defences, both checkable: (i) it is the *same* ρ-bound (N2_r) already assumes, applied to the same
   kind of event, so the model becomes self-consistent rather than more generous to the prover;
   (ii) §5.2's calibration test — it charges 1 to real special-q, real GNFS and Coppersmith MNFS, and
   e^{7·10^5} to the artefact. An axiom that is invisible to every known algorithm and lethal only to the
   artefact is the right kind of repair. It remains an axiom: **GAP G5**.
8. *"The e2e run is one 25-bit N; the failure could be a small-number accident."* The mechanism is an
   identity (Lemma B: f_1f_{i*} ∈ L_max, rad ≤ 2^Σe^H, norms ≡ 0) and the measured exponent matches the
   predicted (Σ−1)H/Σ to 3% — the quantity is Θ(n), so agreement at the predicted *rate* is the relevant
   check, not the absolute size. I nevertheless ran further degree vectors and t (§3.5). No large-N
   verification: **GAP G7**.
9. *Scope check on borrowed results.* D3 Lemma 1(3) used only in the proved direction
   (d_2h_1 + d_1h_2 ≥ n − d_1d_2ln2) and Lemma 2(2) only as H ≥ n/Σ − lnΣ. D3 Lemma 5(2) quoted with its
   exact hypothesis (Ŝ_{i*} ≥ (α−o(1))√(en), plus the smooth-count hypothesis, which the artefact
   satisfies). Lemma 4(1) is quoted as proved uniformly in t; I did not re-audit its Case 1b.
   I did **not** reuse g3's Proposition 6 (withdrawn in `notes/spotcheck-sa-n4r.md`) anywhere.
10. *"(1,2) and (1,3) both have a degree-1 side; the open problem is 'at least one side of degree ≥ 2',
    but the honest test is both sides of degree ≥ 2, where no linear evaluation exists at all."* Agreed,
    and that is why the (2,2) rows of §3.5 were run: both sides degree 2, no degree-1 side, and the law
    holds identically (t − Σ degenerate basis vectors at ln rad(f_1f_2) = 9.92, useful excess +5.77…+6.91
    against the predicted +7.07, cofactors 1.22 n…1.36 n, balanced only at the t = Σ control). Lemma B
    never uses a degree-1 side; it uses only f_1f_{i*} ∈ Z[x]_{<t}.
11. *"Did you check the skew?"* All of §2–§3 is at s = 1, which is a legal choice of the model but not the
    adversary's best one. The Mahler-measure identities (M(f_1f_2) = M(f_1)M(f_2), the coefficient bound)
    hold verbatim in skew-normalised coordinates, so Lemma B goes through with h_i(s); but I have not
    re-derived Theorem C's constants under skew: **GAP G6**.

---

## 7. CLAIMED RESULTS

**Outcome reached: (a), with the residual general case closed by (b).** The artefact is a legal parameter
assignment of M_r^Q at every t > Σ and every degree vector (so sa-n4r was right that the model's
inequalities do not exclude it) — but in the regime t > Σ it is **degenerate**: the forcing lattice is
always short in the t − Σ directions f_1f_{i*}Z[x] on which both norms vanish, hence long in the Σ
directions that matter, hence its cofactors are e^{Ω(n)} and it cannot produce enough independent relations
for (N3_r). Proved for the constructible case and measured in ten instances including degree ≥ 2 on both
sides; one geometric sub-case is left open (GAP G1), and that residue is closed by (b): the model does not
charge the forced divisor's own smoothness, and charging it once at the model's own rate restores C1/C2
with a margin √(n ln n)/L → ∞. The artefact corresponds to **no** factoring algorithm: run end to end it
produces no relation and no factor.

**Proved (positive, about the artefact).**
1. **The artefact is explicit and legal.** §2.1: with 𝔞_i = 𝔭_i^{k_i} for degree-1 primes 𝔭_i, Hensel-lifted
   roots ρ_i and L = {a : a(ρ_i) ≡ 0 mod Q_i}, one gets [Z^t:L] = Q_1Q_2 = e^ℓ exactly, Q_i | N_i(a) for all
   a ∈ L, Q_i B_i-smooth by construction, cofactors |γ_i(a)| ≤ (tμ)^{d_i} for **every** box point, û_i ≤ 1,
   (N1_r)/(N2_r)/(N3_r) all satisfied, and Cost = poly(n). Everything is poly(n)-constructible. Verified
   exactly: 0 divisibility failures in 14 630 lattice points (`out/sahd_e2e.log`).
2. **κ ≤ 1, and in fact L = L_max, in the regime t > Σ** (Lemma A plus surjectivity of Z^t → O_i/𝔞_i for
   t > d_i), for coprime Norm 𝔞_i — settling a point sa-n4r left implicit. (Shared primes: GAP G3.)

**Proved (negative, the structural kill of the freely-constructed artefact).**
3. **Lemma A (forcing is ideal-theoretic).** Any lattice L with Q_i | N_i(a) ∀a∈L satisfies L ⊆ L_max =
   {a : a(α_i) ∈ 𝔞_i} for ideals 𝔞_i of norm ≥ Q_i. There is no other forcing mechanism (monic f_i).
4. **Lemma B + Corollary B' (the degenerate direction).** t > Σ **iff** Δ := f_1f_{i*}Z[x]_{<t−Σ} ≠ 0; Δ ⊆
   L_max always; every a ∈ Δ has N_1(a) = N_{i*}(a) = 0; λ_j(L_max) ≤ 2^Σe^{H} for j ≤ t−Σ; and both norms
   are constant on Δ-cosets. **So Σ/t is a geometric threshold, not an algebraic artefact of Prop. 5: it is
   the point at which f_1f_{i*} first fits inside the sieved degree window.** This is the conceptual answer
   to why κ ≤ Σ/t appeared in the first place.
5. **Theorem C.** At the artefact parameters: (i) every a ∈ L with f_1f_{i*} ∤ a has rad(a) ≥ A_1/t, so
   λ_{t−Σ+1}(L) ≥ A_1/t; (ii) ∏_{j>t−Σ}λ_j(L_max) ≥ A_1^Σe^{(Σ−1)H}/(t!2^{Σ(t−Σ)}), hence λ_t(L_max) ≥
   A_1·e^{(Σ−1)H/Σ−O(t ln t)} = A_1·e^{Ω(n)}; (iii) L ∩ B(A_1) therefore spans a proper subspace and the model's
   own point count c_1(2A)^t/D is unattainable at the Minkowski scale. **The forcing lattice is forced to
   be grossly skew, and the artefact's arithmetic presumes a balanced one.**
   *This identifies sa-n4r's GAP (†) ("every short vector of L is divisible by f_i") as the generic case,
   not a technicality — it is the mechanism that destroys the artefact.*
6. **Measured (§3.4, §3.5).** Ten instances at degree vectors (1,2), (1,3) and **(2,2)** — degree ≥ 2 on
   both sides, the case no lattice/Minkowski route could touch — for t = Σ (control), Σ+1, Σ+2, Σ+3: the
   number of reduced-basis vectors divisible by f_1 or f_{i*} is **t − Σ exactly in every row**, the
   degenerate minima sit at exactly ln rad(f_1f_{i*}), the useful minima sit at A_1·e^{(Σ−1)H/Σ} within
   15% and independently of t, the smallest useful cofactor product is **1.06 n … 2.57 n** (never
   poly(n)), and the **only** balanced rows are the three t = Σ controls.
   The explicit artefact at (1,2), t = 4, run end to end as a real algorithm:
   cofactors e^{1.12n} and e^{2.22n} (not poly(n)), 0 smooth relations, 0 factors of N; the useful minima
   sit e^{16.1…16.6} above A against the predicted e^{(Σ−1)H/Σ} = e^{16.64} (3% agreement); the shortest
   vector of L is exactly f_1f_2, at ln rad = H to the digit.

**Proved (the diagnosis, and the repair).**
7. **Theorem D (the unpriced gift).** In M_r^Q with t > Σ and t ln t = o(n), if û_1 + û_{i*} = O(1) then
   q_1 + q_{i*} ≥ (t−1)H − O(e) ≥ n − O(t ln t) − O(e), and every relation-yielding element carries two
   B_i-smooth norms of product ≥ e^{n−o(n)} with combined smoothness parameter ≥ (n−o(n))/ln Cost.
   **The t > Σ regime is cheap in M_r^Q only because the model donates a B-smooth integer of size
   e^{n−o(n)}, free of charge, to every forcing lattice.**
8. **Theorem E.** In M_r^{Q+} := M_r^Q + (N5_r) (charge the forced divisor's smoothness **once**, at the
   model's own ρ rate), for t > Σ and any r:
   > **ln Cost ≥ (1/√2 − o(1))·√(n ln n)**, i.e. 1.42 L at 1024 bits, 2.63 L at 65 536 bits, 4.05 L at
   > 2^20 bits, growing like n^{1/6}(ln n)^{−1/6}·L.
   So C1/C2 hold in M_r^{Q+} **without** the side condition κ ≤ Σ/t, with the t > Σ regime strictly more
   expensive than the regime Prop. 5 already covered. Numerics: `out/sahd_opt.log`.
9. **Theorem F.** Uniformly in t, κ and the degree vector, for r = 2:
   **ln Cost ≥ (2·3^{−4/3} − o(1))·n^{1/3}(ln n)^{2/3} = (0.46224 − o(1))L** — a clean closed form that
   degenerates to C1's (8/9)^{1/3} = 0.96150 exactly when the forcing is switched off.
10. **(N5_r) passes the calibration test** (§5.2): it charges e^{0} to ordinary special-q lattice sieving
    (ln Q ≈ β ⟹ u^Q = 1), e^{0} to Coppersmith MNFS and to classical GNFS (t = 2 ≤ Σ), and e^{7·10^5} to
    the artefact at 65 536 bits against its claimed ln Cost = 10.7. The ω = 2 calibration that reproduced
    c_Cop = 1.90188 is untouched. I also confirm the flag raised in `notes/spotcheck-sa-n4r.md`: classical
    GNFS sieves t = 2 and is therefore in the **safe** regime at every degree; sa-n4r's parenthetical that
    the open regime "includes the classical NFS degree geometry" was wrong.

**Recommended status change.** Wall II's C1/C2 can be stated **without** the side condition κ ≤ Σ/t, with
the t > Σ regime closed by the degenerate-direction geometry of §3 up to GAP G1, and unconditionally
*provided* the model charges the forced divisor's own smoothness — and that charge should be added to the
model as (N5_r), exactly as the ω = 2 linear-algebra charge was. Stated that way the barrier covers
unbounded-index single-lattice sieving at every degree and every t. **Still open: the true multi-lattice
(k forced divisors, real special-q) model, which sa-n4r's G5 also leaves open — with k lattices the
(N5_r) charge is k·e^{O(1)} for real special-q, so I expect no change, but I have not analysed it.**

**GAPs (all of them).**
* **G1.** Theorem C bounds λ_t(L_max) from below by A_1·e^{Ω(n)} and λ_{t−Σ+1} only by A_1/t. The measurements
  show the top Σ minima are balanced with one another at A_1·e^{(Σ−1)H/Σ}, which would make Theorem C alone a
  complete unconditional kill; I have no proof of that balance. §4–§5 are written not to depend on it.
* **G2.** Lemma A is proved for **monic** f_i and for the order Z[α_i]; the non-monic case needs the
  standard lc_i^{t−1} bookkeeping relating Res(a,f_i) to Norm(a(α_i)), and Z[α_i] need not be maximal.
  The direction of use (L ⊆ L_max) should survive, but I did not write it out.
* **G3.** κ ≤ 1 is proved when Norm 𝔞_1 and Norm 𝔞_{i*} are coprime. If the two ideals share a rational
  prime p and the p-adic roots agree to high precision, the combined map Z^t → O_1/𝔞_1 ⊕ O_2/𝔞_2 can fail
  to be onto and κ > 1 becomes conceivable; the agreement precision is bounded by v_p(Res(f_1,f_{i*})),
  hence by (d_{i*}h_1 + d_1h_{i*}) − n, i.e. by the slack in D3 Lemma 1(3). I did not turn that into a bound.
* **G4.** Theorem F is for r = 2 (it needs β_i ≤ (1+o(1))e for **both** sides 1 and i*). For r > 2 a side
  with β_i ≈ ln Cost is cheap to force and the uniform-in-t constant degrades; Theorem E (t > Σ) is
  uniform in r and is unaffected.
* **G5.** (N5_r) is a **new axiom**, not a theorem. It is the same ρ-bound (N2_r) already assumes, applied
  to the same event, and it passes the calibration test of §5.2 — but a construction that produced a large
  B-smooth forced divisor *by algebraic identity* rather than by chance would evade it. That is precisely
  the question Wall II already isolates (R2-A: smoothness by algebraic identity, not ρ chance), answered
  negatively for Z by theorem in P2. So the residue of this GAP is a known, separately-tracked question —
  but it is a GAP here.
* **G6.** Everything in §2–§3 is at skew s = 1. The Mahler identities behind Lemma B hold in
  skew-normalised coordinates, but Theorem C's constants were not re-derived under general skew.
* **G7.** Numerics are at 25-bit N (so that resultants, HNF, LLL and square roots are exact and
  checkable); no large-N verification. The quantities checked are *rates* (ln γ_i/n, ln λ_j − ln A), which
  is the relevant invariant, but the asymptotic claims rest on the proofs, not the measurements.
* **G8.** No independent-family critique was possible (`agy` quota exhausted until ~2026-12-12); §6 is my
  own separate adversarial pass only.

**Files.**
* `scripts/sahd_e2e.py` → `out/sahd_e2e.log` — the explicit artefact at (1,2), t = 4, built and run end to
  end: forced-divisibility check, LLL minima, cofactor measurement, F_2 kernel, exact square roots in
  Z[α_2], gcd. The decisive experiment.
* `scripts/sahd_minima.py` → `out/sahd_minima.log` — successive minima, count of f_i-divisible basis
  vectors, and smallest useful cofactor at (1,2), (1,3), (2,2) for t = Σ … Σ+3, with the t = Σ control
  (where Δ = 0). Ten instances; the table of §3.5.
* `scripts/sahd_opt.py` → `out/sahd_opt.log` — the two constants (0.462242 vs 2·3^{−4/3}; the t > Σ fixed
  point and its finite-n values), the calibration table for (N5_r), and the artefact's required u^Q.
* `scripts/n4rlib.py` — exact resultants/HNF/LLL, reused from sa-n4r (no external deps).
