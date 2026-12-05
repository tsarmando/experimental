# sa-n4r — Can the t > Σ forced-divisor artefact be excluded in general? (axiom (N4_r))

Branch `prove/sa-n4r`. Target: close the defect recorded in `notes/spotcheck-sa-grh-g3.md` —
prove a general axiom (N4_r), or a theorem making one unnecessary, so that Theorems C1/C2 hold in the
extended model M_r^Q **without** the side condition κ ≤ Σ/t.

**Verdict, stated up front: I cannot close it in general, and I believe the suggested line of attack
cannot be made to work.** What I can do, and did:

1. prove an unconditional *payment bound* (Theorem 1) that kills the specific "take ℓ as large as the
   cofactors allow" step in g3 §3 — the forced divisor can never exceed the Minkowski minimum of the
   norm on L — but show numerically that the bound it leaves is **below the model's own (N1_r) slack**,
   so it does not restore C1/C2;
2. **find and fix an error in g3's Proposition 6**: its Minkowski-second-theorem count is invalid
   whenever λ₁ of the relevant determinant-N lattice is ≤ the cofactor bound, and the adversary can
   force λ₁ = 1 inside M_r. So even the t = 3 case was not actually refuted as written;
3. **replace it with a correct and strictly more general theorem** (Theorems 2+3): for
   d₁ = d_{i\*} = 1 and **every** t, a single-lattice M_r^Q artefact is degenerate — closed by an
   elementary determinant dichotomy plus a proportional-family argument, no Minkowski needed;
4. **show that no such obstruction exists for max(d₁, d_{i\*}) ≥ 2**: the pair (N₁(a), N_{i\*}(a)) is
   confined to a determinant-N sublattice of Z² *only* in the all-degrees-1 case; as soon as one side
   has degree ≥ 2 the pairs generate all of Z² (verified for (1,2), (1,3), (2,2) at t = 3…7). There is
   therefore no lattice/Minkowski route, and the obstruction that closes d = 1 is *specific to degree 1*
   for a structural reason (§5);
5. characterise exactly the surviving regime and say what (N4_r) would still have to supply.

No independent-family (Gemini) critique was possible — `agy` quota is exhausted — so §7 is my own
separate adversarial pass, per the brief.

---

## 1. The model and the defect, restated

**M_r^Q** (g3 §3): as M_r, plus a sublattice L ⊆ Z^t (polynomials of degree < t) of index D = e^ℓ and
B_i-smooth integers Q_i with Q_i | N_i(a) for **every** a ∈ L; the algorithm sieves A ⊆ B(A,s,t) ∩ L with
E ≤ c₁|B(A,s,t)|/D, and (N1_r)/(N2_r) are imposed on the *cofactors* γ_i(a) := N_i(a)/Q_i, with
Ŝ_i := S_i − ln Q_i and û_i := Ŝ_i/β_i.

**Prop. 5** (g3, re-derived and accepted): with Σ = d₁ + d_{i\*}, κ := (ln Q₁ + ln Q_{i\*})/ℓ,

> Ŝ₁ + Ŝ_{i\*} ≥ [Σe/t + (t−1)(h₁+h_{i\*})] + ℓ(Σ/t − κ) − O(Σ) − Σ·η_A,

so κ ≤ Σ/t ⇒ C1/C2 hold verbatim. For t > Σ with κ = 1 the ℓ-coefficient is negative and the bound was
claimed to degenerate without limit.

**(N4_r) candidate**, as it would have to read: *the relation matrix produced by the sieve has
≥ Σ_i π(B_i) distinct rows (equivalently, rank ≥ Σ_iπ(B_i) − O(1)).* g3 already noted this alone is not
enough; §6 below makes that precise.

---

## 2. Theorem 1 — unconditional payment bound (all t, all degree vectors)

**Lemma 1 (resultant size).** For a ∈ Z[x] of degree ≤ t−1 and f_i of degree d_i,
|N_i(a)| ≤ (t·max_j|â_j|)^{d_i} · e^{(t−1)h_i}, where â is the skew-normalised coefficient vector and
h_i = ln M(f̂_{i,s}).
*Proof.* N_i(a) = |l̂_i|^{t−1}∏_u|â_s(β_u)| (the identity in D3 Prop. 1) and
|â_s(β_u)| ≤ t·max_j|â_j|·max(1,|β_u|)^{t−1}; multiply out and use
|l̂_i|∏_u max(1,|β_u|) = e^{h_i}. ∎ *(Numerically stress-tested: `scripts/n4r_resbound.py`,
600 random (f,a), worst |Res|/bound = 0.734.)*

**Theorem 1.** Assume (†): L contains a nonzero a\* with skew-box radius ≤ D^{1/t} and f_i ∤ a\*. Then
> ln Q_i ≤ d_i(ℓ/t + ln t) + (t−1)h_i,  i.e. κ ≤ Σ/t + (t−1)(h₁+h_{i\*})/ℓ + O(Σ ln t)/ℓ.
>
> Consequently, in M_r^Q, **for every t and every (d₁,…,d_r)**,
> Ŝ₁ + Ŝ_{i\*} ≥ Σ(e/t − η_A − C₁ − ln t).

*Proof.* The skew box B(A′,s,t) is symmetric convex of volume 2^tA′^t (the skew factors multiply to 1),
so Minkowski's first theorem gives a nonzero lattice point once A′ ≥ D^{1/t}. Take a\* as in (†); then
N_i(a\*) ≠ 0 and Q_i | N_i(a\*), so Q_i ≤ |N_i(a\*)| and Lemma 1 applies with max_j|â_j| ≤ D^{1/t}.
Substituting into Prop. 5 and cancelling (t−1)(h₁+h_{i\*}) and Σℓ/t gives the display. ∎

*GAP:* hypothesis (†). It fails only if **every** vector of L of radius ≤ D^{1/t} is divisible by f_i.
{a : f_i | a, deg a < t} has rank t − d_i < t, so a Minkowski-second-theorem argument gives a suitable
vector of radius ≤ λ_{t−d_i+1}; bounding λ_{t−d_i+1} by D^{1/t} needs the minima to be within a constant
factor of balanced. I did not prove the fully degenerate sub-case.

**What Theorem 1 does.** It refutes the mechanism asserted in g3 §3 ("the adversary takes ℓ as large as
the cofactors allow"): the forced divisor cannot exceed the Minkowski minimum of the norm on L, so ℓ is
*pinned*, not free. Setting ln Q_i at its maximum and ℓ = ln Q₁ + ln Q_{i\*} (κ = 1, the honest value for
root-congruence lattices) gives the unique consistent value
> ℓ = t(t−1)H/(t−Σ), H := h₁+h_{i\*},  positive **iff t > Σ**,
recovering Prop. 5's threshold as an identity rather than a case distinction. In particular there is **no
L[0] artefact with unbounded ℓ and O(1) cofactors**: with E = e^e sieved points the cofactors are
≥ e^{d_i(e/t − η_A)}, not O(1). The artefact in g3 §3 ("ℓ = 6n + 2e, cofactors O(1)") is therefore
**not consistent**, and that specific construction is dead.

**What Theorem 1 does not do.** The residual Σ(e/t − η_A − …) is **negative throughout the artefact's own
parameter range**, because the model's (N1_r) slack η_A = o(ln A) (= √(ln A) in D3 Prop. 1) with
ln A ≈ ℓ/t ≈ n/Σ swamps e/t ≈ n^{1/3}(ln n)^{2/3}/t. Computed in `out/n4r_params.log`: the residual is
−80 … −1478 nats over N ∈ {1024, 4096, 65536} bits, t ∈ {3,…,12}, (d₁,d₂) ∈ {(1,1),(1,2),(2,2),(1,5),(3,4)}.
Restating (N1_r) with "all but a constant fraction" (which is all C1/C2 needs) would give η_A = O(1), but
the residual Σe/t is still o(β) once t ≫ Σ, so this repair does not rescue the barrier either.

**The corrected artefact.** With ℓ = t(t−1)H/(t−Σ) the model still admits, for every t > Σ and every
degree vector, a poly(n)-cost "algorithm": L-points in a box of radius μD^{1/t} number ≈ μ^t = E and have
cofactors ≈ μ^{d_i}, so ln γ_i = d_i e/t and **û_i = d_i e/(t β_i) ≤ 1**, i.e. ρ(û_i) = 1 and (N2_r)
imposes nothing; with E = B = n^{O(1)} (forced only by E > Σ_iπ(B_i), i.e. e ≳ β) the cost is poly(n).
`out/n4r_params.log` tabulates ℓ/n, ln Q_i/n, ln A/n, ln γ_i, û_i for 90 parameter sets: û_i ≤ 1 and
ln A = O(n) in **every** row. So the artefact survives Theorem 1 in the whole regime t > Σ.

---

## 3. g3's Proposition 6 is wrong as written

Prop. 6 (t = 3, d₁ = d₂ = 1) argues: the cofactor pairs lie in Λ = {(x,y) : x ≡ κ₀y mod N},
det Λ = N, and "by Minkowski's second theorem the number of nonzero points of Λ in [−C,C]² is
O(C²/N + 1)", hence O(1) pairs for C ≪ √N.

**That count is false in general.** The number of points of a planar lattice in a box of radius C is
≍ (1 + C/λ₁)(1 + C/λ₂); when λ₁(Λ) ≪ C the count is ≍ C/λ₁ ≫ 1, not O(1). Prop. 6 needs the extra
hypothesis **λ₁(Λ) > C**.

**And the adversary can violate it inside M_r.** Take f₁ = x − m and f₂ = x − (m+N): both linear,
irreducible, non-associate, sharing the projective root (m,1) mod N, Res = −N. Then κ₀ = 1, so
(1,1) ∈ Λ and λ₁(Λ) = 1: the box [−C,C]² contains ≈ 2C points of Λ. Verified in
`out/n4r_deg1.log` §(3) for t = 3,5,7,12. The price is h₂ = O(n) instead of O(n/2), which the artefact
does not care about (its cofactor size d_ie/t is independent of H). More generally the adversary needs
only vQ₁ ≡ uQ_{i\*}·(c₁/c_{i\*})^{t−1} mod N for some small u,v.

`out/n4r_deg1.log` §(2) also shows that for the *generic* construction (f₁,f₂ the two LLL-short vectors
of {(b,c) : b ≡ cm mod N}) one indeed gets λ₁(Λ) ≈ √N at every t ∈ {2,…,12}, so Prop. 6's conclusion is
*usually* right — but its proof does not establish it, and the exceptional case is reachable.

---

## 4. Theorems 2 + 3 — the d₁ = d_{i\*} = 1 case, closed for every t

**Fact (verified, all t).** If d₁ = d_{i\*} = 1, write f_i = c_ix − b_i. Then
N_i(a) = Res(a,f_i) = ±c_i^{t−1}a(b_i/c_i) and b_i/c_i ≡ m mod N, so
> c_{i\*}^{t−1} N₁(a) ≡ c₁^{t−1} N_{i\*}(a) (mod N) for every a of degree < t.
`out/n4r_imagelattice.log` §(a): holds for 25/25 random a at each t ∈ {2,…,7} with the + sign, and the
lattice generated by the observed pairs has determinant exactly N at every t.

So all cofactor pairs (γ₁(a), γ_{i\*}(a)) lie in the **fixed** lattice
Λ = {(x,y) : c_{i\*}^{t−1}Q₁x ≡ c₁^{t−1}Q_{i\*}y mod N}, and det Λ = N unless
gcd(c₁c_{i\*}Q₁Q_{i\*}, N) > 1 — in which case a single gcd factors N outright.

**Theorem 2 (dichotomy; elementary, replaces the Minkowski step).** Let C_i bound |γ_i(a)| over the
sieved set. If two cofactor pairs are not proportional, then their 2×2 determinant is a nonzero multiple
of det Λ = N, and it is ≤ 2C₁C_{i\*}. Hence
> **either** ln C₁ + ln C_{i\*} ≥ n − ln 2, **or** all cofactor pairs lie on a single line Z·(u,v).

*Proof.* v,w ∈ Λ independent ⇒ [Λ : ⟨v,w⟩] = |det(v,w)|/det Λ ∈ Z_{≥1}; and
|det(v,w)| ≤ |v₁w₂| + |v₂w₁| ≤ 2C₁C_{i\*}. ∎ (Numerically checked on 366 independent pairs,
`out/n4r_deg1.log` §(4): |det| is a multiple of N in every case.)

The first horn is enormously stronger than the barrier needs (cofactors of size e^{n/2}, versus the
artefact's e^{d_ie/t} = n^{O(1)}). So the artefact must take the second horn.

**Theorem 3 (proportional families carry no information).** Suppose every cofactor pair is j(a)·(u,v).
Then for any subset S used in the linear algebra,
∏_{a∈S}N₁(a) = ±Q₁^{|S|}u^{|S|}∏_{a∈S}j(a) and ∏_{a∈S}N_{i\*}(a) = ±Q_{i\*}^{|S|}v^{|S|}∏_{a∈S}j(a).
The two square conditions coincide (for |S| even, both say ∏j(a) is a square), and the square roots
satisfy y/x = ±(Q_{i\*}v/(Q₁u))^{|S|/2} **exactly in Q**. Combining with the Fact, the congruence produced
is X² ≡ Y² with Y = ω^{|S|/2}X for a fixed rational ω = Q_{i\*}vc₁^{t−1}/(Q₁uc_{i\*}^{t−1}) determined by the
construction. Writing ω^{|S|/2} = ν/δ in lowest terms, gcd(X−Y,N) divides
gcd(X,N)·gcd(ν−δ,N), and
* gcd(ν−δ,N) ranges over a family of ≤ E candidates indexed by |S| only — computable from the
  construction's own parameters with **no sieving and no linear algebra**;
* gcd(X,N) > 1 requires gcd(Q₁u c_{i\*},N) > 1 or gcd(j(a),N) > 1 for some sieved a — each detectable by
  O(E) gcds.

So the sieve and the linear algebra contribute nothing: every factor the construction can produce is
already produced by O(E) gcd computations. ∎

**Corollary (the result I can claim).** In single-lattice M_r^Q with d₁ = d_{i\*} = 1 and **any** t, there
is no relation-based artefact: either the cofactors are of size e^{Ω(n)} (so û_i = Ω(n/β_i) and the
barrier applies with huge margin), or the relation system is degenerate in the sense of Theorem 3.
This strictly generalises g3's Prop. 6 from t = 3 to all t and removes its invalid Minkowski step.

*GAP:* Theorem 3 shows the construction reduces to a fixed poly-size family of gcds; I do **not** prove
those gcds fail (they involve the adversary's own u,v,Q_i, which may depend on N). That is the same
"it is not an algorithm" step as in g3 Prop. 6 and I regard it as the honest stopping point.

*CAVEAT (important, and not in g3).* Theorems 2–3 use that Q₁,Q_{i\*} and hence Λ are the **same for all
sieved elements** — the definition of M_r^Q. Real special-q sieving runs k lattices with k different
forced divisors; then there are k lines, relations from different lattices need not be proportional, and
**Theorems 2–3 do not apply.** Closing the multi-lattice version is open even for d = 1.

---

## 5. For max(d₁, d_{i\*}) ≥ 2 the obstruction does not exist

`scripts/n4r_imagelattice.py` tests directly whether (N₁(a), N_{i\*}(a)) is confined to a sublattice of Z²
of determinant ≥ N. With N = 999985999949 (40 bits, p·q), non-degenerate polynomials (irreducibility and
N | Res checked), 40 random a per row:

| degrees | t | det(lattice generated by the pairs) |
|---|---|---|
| (1,1) | 2,3,4,5,6 | **N** (exactly, every t) |
| (1,2) | 3,4,5,6 | 1 |
| (1,3) | 3,4,5,6 | 1 |
| (2,2) | 3,5,6,7 | 1 |

(Two earlier runs were discarded as degenerate: f₂ = 7f₁, and the reducible x²−100.)

**Structural reason.** The only tie between the two sides is the reduction map φ_i : Z[α_i] → Z/N,
α_i ↦ m, under which a(α_i) ↦ a(m) mod N. For d_i = 1 the norm *is* the element, so N_i(a) mod N is
determined by a(m) and the two norms satisfy a linear congruence; the map a ↦ (N₁,N_{i\*}) is moreover
**linear**, so its image is a lattice. For d_i ≥ 2, N_i(a) = ±lc_i^{t−1}·Norm_{K_i/Q}(a(α_i)) involves all
conjugates, and Norm(ξ) mod N is *not* determined by ξ mod 𝔭 (𝔭 = (N, α_i − m)) because σ(𝔭) ≠ 𝔭; and
a ↦ N_i(a) is a form of degree d_i, so there is no image lattice at all. Both ingredients of Theorems 2–3
are therefore specific to degree 1. Attack line 1 of the brief ("generalise the Minkowski argument")
cannot be carried out: there is nothing of determinant N to apply Minkowski to.

**Attack line 2 also fails: the artefact is not size-degenerate.** The "useful" region does contain the
required number of points with simultaneously small norms and large index. `out/n4r_params.log` solves
the full system (q_i = d_iℓ/t + (t−1)h_i, ℓ = q₁+q₂, h₁+h₂ = n/Σ − lnΣ) and checks consistency
(κ = 1 to machine precision in all 90 rows): for every t > Σ and every degree vector tested, ln A = O(n),
cofactors = n^{O(1)}, û_i ≤ 1. Point counts match: L-points in a box of radius μD^{1/t} number ≈ μ^t = E
with cofactors ≈ μ^{d_i} — consistent, not a knife edge (there is an open window of ℓ, not a single value).

---

## 6. What (N4_r) can and cannot give, in general

Add (N4_r) in its strongest reasonable form: *the sieve must produce > Σ_iπ(B_i) **distinct** relation
rows.* A relation row is determined by the pair (N₁(a), N_{i\*}(a)) = (Q₁γ₁, Q_{i\*}γ_{i\*}), so the number of
distinct rows is at most (2C₁+1)(2C_{i\*}+1). Hence, unconditionally and for all degrees,
> **Theorem 4.** ln C₁ + ln C_{i\*} ≥ ln(Σ_iπ(B_i)) − ln 4 = β_{max} − ln β_{max} − O(1).

This is exactly g3's "even (N4_r) only gives Ŝ ≳ β" — it yields û₁ + û_{i\*} ≥ 1 − o(1), i.e. ρ(û) ≍ 1,
and Lemma 5's chain degenerates to e > ln π(B). It cannot restore C1/C2, which need û → ∞.

Worse, Theorem 4 bounds the **maximum** cofactor, while (N2_r) consumes a uniform **lower** bound Ŝ_i
valid for all but o(E) elements. Converting "some element has a large cofactor" into "most elements do"
is precisely the missing level-set/determinant estimate — how many lattice points can lie in a thin shell
|N_i| ≤ X — i.e. the same Diophantine ingredient missing from R2-A's Proposition D. **So I confirm g3's
own diagnosis: the congruence-escape and the Prop.-D cusp gap are one missing ingredient, and it is not
supplied by Minkowski.**

---

## 7. Adversarial self-pass (no second-family critique available: `agy` quota exhausted)

1. *"Theorem 1 needs a nonzero short vector with f_i ∤ a\*."* Accepted; stated as hypothesis (†) and
   GAP-marked. Not load-bearing for the negative conclusion.
2. *"Lemma 1's constant t^{d_i} is sloppy."* It is only inside an O(Σ ln t), which Prop. 5 already
   absorbs; and the sign of the final conclusion does not depend on it (the residual is dominated by η_A,
   which is larger by orders of magnitude — see the table).
3. *"Theorem 1 is being sold as killing the artefact."* Checked and corrected: it kills the *construction
   written down in g3 §3* (ℓ = 6n + 2e with O(1) cofactors — inconsistent) but **not** the artefact, which
   survives at ℓ = t(t−1)H/(t−Σ). §2 now says so explicitly and the numerics print the negative residual.
4. *"The claim that Prop. 6 is wrong may itself be wrong."* Re-checked twice. The count
   #(Λ∩[−C,C]²) ≍ (1+C/λ₁)(1+C/λ₂) is standard; Minkowski's second theorem bounds λ₁λ₂, not λ₁ from
   below. The explicit witness f₁ = x−m, f₂ = x−(m+N) is legal in M_r (checked: irreducible,
   non-associate, common projective root, N | Res) and gives λ₁ = 1 (computed). I am confident.
5. *"Theorem 3 might be circular — maybe the proportional family does factor N."* Addressed by weakening
   the claim: I assert only that the sieve and linear algebra are redundant (an explicit O(E)-gcd
   substitute), not that no factor appears. GAP-marked.
6. *"det = 1 in §5 might be an artefact of using random a instead of a ∈ L with small cofactors."* No:
   the claim being refuted is universally quantified over a, so any sample generating Z² refutes it. But
   I only refute a **lattice** obstruction — a nonlinear (variety-type) obstruction mod N is not excluded
   by this experiment. Stated.
7. *"40-bit N is tiny."* The det = 1 / det = N dichotomy is structural (linearity + Norm-vs-reduction),
   not asymptotic; the small modulus only makes the exact determinants checkable. I did not test larger N.
8. *"The multi-lattice case."* Caught during the self-pass, not before: Theorems 2–3 assume one (L, Q)
   pair. Ordinary special-q is multi-lattice. Flagged as open in §4 and in CLAIMED RESULTS.
9. *Scope check on D3 Lemma 1.* I use it only as h₁+h_{i\*} ≥ n/Σ − lnΣ (unconditional, as reviewed in
   `notes/review-R2-A.md`), in the direction it was proved. The adversary's choices in §3–§4 respect it
   (checked numerically: N | Res for every polynomial pair used).

---

## CLAIMED RESULTS

**Proved (in M_r^Q, unconditional given the model's own axioms).**
1. **Theorem 1 (payment bound), all t and all (d₁,…,d_r), modulo GAP (†):**
   ln Q_i ≤ d_i(ℓ/t + ln t) + (t−1)h_i, hence κ ≤ Σ/t + (t−1)(h₁+h_{i\*})/ℓ + O(Σ ln t)/ℓ and
   Ŝ₁+Ŝ_{i\*} ≥ Σ(e/t − η_A − C₁ − ln t). The forced divisor can never exceed the Minkowski minimum of
   the norm on L; consequently ℓ is pinned at t(t−1)H/(t−Σ) (positive iff t > Σ) and **the artefact as
   written in g3 §3 — ℓ = 6n+2e with O(1) cofactors — is inconsistent and is refuted.**
2. **g3's Proposition 6 is incorrect as written** (its lattice-point count needs λ₁(Λ) > C, which
   Minkowski's second theorem does not give), and the hypothesis is violable inside M_r by the explicit
   choice f₁ = x−m, f₂ = x−(m+N), for which λ₁(Λ) = 1 at every t. So the t = 3 case was not refuted.
3. **Theorem 2 (dichotomy) + Theorem 3 (proportional degeneracy): the d₁ = d_{i\*} = 1 case is closed for
   every t**, in single-lattice M_r^Q — either the cofactors are of size e^{n−O(1)} (barrier applies with
   huge margin) or the relation system is redundant (replaceable by O(E) gcds). This replaces and
   strictly generalises Prop. 6 with an elementary proof.
4. **Theorem 4:** (N4_r) in its distinct-rows form yields only ln C₁+ln C_{i\*} ≥ β − ln β − O(1), i.e.
   û = O(1). An (N4_r) of this kind provably **cannot** restore C1/C2.

**Negative results (this is the honest headline).**
5. **The suggested line of attack cannot work for max(d₁, d_{i\*}) ≥ 2.** The pair (N₁(a), N_{i\*}(a)) lies
   in a determinant-N sublattice of Z² **iff** both degrees are 1 (verified exactly for (1,1), (1,2),
   (1,3), (2,2) at t = 3…7; structural reason in §5: for d ≥ 2 the norm is not determined mod N by the
   reduction a ↦ a(m), and a ↦ N_i(a) is nonlinear). There is no object of determinant ≥ N for Minkowski
   to act on, so no generalisation of Prop. 6 exists along that route.
6. **The artefact is not size-degenerate** (attack line 2 fails): for every t > Σ and every degree vector
   examined, the useful region genuinely contains ≈ E lattice points with simultaneously small cofactors
   (û_i ≤ 1) and large index, with ln A = O(n). 90 parameter sets, `out/n4r_params.log`.

**Therefore: I do not claim (N4_r), and I claim it cannot be obtained this way. The barrier in M_r^Q
remains incomplete. Precise surviving regime:**
* **Covered by Prop. 5:** κ ≤ Σ/t (in particular ordinary special-q, κ = 1, whenever t ≤ Σ — which
  includes classical NFS, t = 2).
* **Closed by this report:** all t, provided d₁ = d_{i\*} = 1 **and** a single (L, Q) pair.
* **OPEN:** t > Σ with max(d₁, d_{i\*}) ≥ 2 and a single (L,Q) pair — this includes the classical NFS
  degree geometry (1, d), d ≥ 2, at t ≥ 4; **and** t > Σ with several forced divisors (real special-q),
  for every degree vector including (1,1).
* The missing ingredient is not Minkowski but a **level-set bound**: how many points of a lattice L in a
  box can have |N_i| within a factor C of its minimum. That is the same estimate missing from R2-A's
  Proposition D. Until it exists, Theorems C1/C2 should be stated **with** the side condition κ ≤ Σ/t,
  or restricted to M_r (no lattice sieving), and the barrier should be described as covering sieves of
  box type only.

**Files.** `scripts/n4rlib.py` (exact resultants/HNF/LLL, no deps), `scripts/n4r_params.py` →
`out/n4r_params.log`, `scripts/n4r_imagelattice.py` → `out/n4r_imagelattice.log`,
`scripts/n4r_deg1.py` → `out/n4r_deg1.log`, `scripts/n4r_resbound.py` → `out/n4r_resbound.log`.

**GAPs (all of them).**
* G1. Theorem 1 hypothesis (†): the degenerate case where all short vectors of L are divisible by f_i.
* G2. Theorem 3 shows the construction reduces to a fixed poly-size family of gcds; it does not prove
  those gcds fail to factor N.
* G3. §5 refutes a *lattice* obstruction for d ≥ 2; a nonlinear/variety obstruction mod N is not excluded.
* G4. Numerics are at 40 bits (exact determinants); no large-N verification.
* G5. The multi-lattice (true special-q) version of M_r^Q is not analysed at all, at any degree.
* G6. Theorem 4's conversion from max-cofactor to the uniform Ŝ_i that (N2_r) consumes is not done
  (this is the level-set gap).
* G7. No independent-family critique was possible (`agy` quota exhausted); §7 is my own pass only.
