# sa-specialq — the true special-q / multi-lattice model M_r^SQ, and Wall II in it

Branch `prove/sa-specialq`. Target: remove the side condition **κ ≤ Σ/t** from Wall II by defining the
real special-q / multi-lattice model and settling the barrier there.

**Verdict up front.**

1. **The director's framing is correct**, with one correction to the *reason*. Classical GNFS has t = 2
   and Σ = 1 + d ≥ 3, so t ≪ Σ and it is in the safe regime. But the safety does **not** come from
   κ ≤ Σ/t being satisfied: §5 exhibits a legal classical-geometry special-q with **κ = 2 > Σ/t = 3/2**.
   The correct reason is the weaker condition **t ≤ Σ** (§5), or, better, §6's region hypothesis.
2. **Chaining is free.** Lemma SQ-1: an unbounded chain of lattices, each with its own index, box, skew
   and forced divisors, re-randomised at will, collapses to a *single* lattice in the C1/C2 counting
   chain, with E the **total** enumerated count. Multi-lattice sieving introduces **no new mechanism**.
   This is the main structural result and it is rigorous inside the model.
3. **The barrier holds in M_r^SQ with the same constants, and both the κ ≤ Σ/t side condition and the
   t ≤ Σ restriction are removed** (replaced by the sharp, t- and Σ-free criterion x_j ≤ 2n/κ_j²) — provided the per-lattice sieving regions have log-area
   x_j = o(n) (hypothesis **(SQ-R)**) and κ_j = O(1), plus a chain-uniformity hypothesis **(SQ-U)**
   that real special-q sieving satisfies with equality. Theorem SQ-1.
4. **Diagnosis of the old escape.** The t > Σ escape of g3/sa-n4r is **not** about special-q at all: it
   lives entirely at x_j = Θ(n), i.e. sieved polynomials with coefficients of height N^{Θ(1/t)} and a
   forced divisor equal to almost the whole norm. (SQ-R) excludes it, and sa-n4r's own numerics
   (`ln A = O(n)`, `ℓ = t(t−1)H/(t−Σ)`) confirm it cannot be run at x_j = o(n). That is a **model
   artefact**, not an algorithm, and naming the artefact's exact coordinate is the publishable part.
5. **New closure of an sa-n4r open item.** Theorem SQ-2 removes the CAVEAT in sa-n4r §4: the d = 1
   degeneracy result extends from one (L,Q) pair to **arbitrary multi-lattice chains**.
6. **Still open**, honestly: the fully non-uniform chain (as many lattices as sieved points — not
   sieving in any recognisable sense, but not excluded by the axioms either); and t > Σ with
   x_j = Θ(n) and max(d_1,d_{i*}) ≥ 2, which is sa-n4r's open regime and is **untouched** by this work.

No independent-family (Gemini) critique was possible — `agy` quota is exhausted until ~2026-12-12 — so
§10 is my own separate adversarial pass, per AGENT_BRIEF.md. Numerics: `scripts/sq_checks.py`,
`out/sq_checks.log` (CHECKs 0-7). GAPs are marked `GAP:` inline and listed in §11.

---

## 1. Framing check (I was asked to verify this and to correct it if wrong)

Classical GNFS sieves **linear forms in two variables**: a(x) = a_0 + a_1x, i.e. t = 2, against
f_1 = x − m (d_1 = 1) and f_2 of degree d ≥ 2, so Σ = d_1 + d_2 = 1 + d ≥ 3.

* t = 2 ≤ Σ = 1 + d: **true for every d ≥ 1**, strict for d ≥ 2. So classical GNFS is in the
  t ≤ Σ regime, and for ordinary special-q (κ = 1) it satisfies κ = 1 ≤ Σ/t = (1+d)/2.
  **The director's framing is right**: the hole was about the special-q *mechanism*, not about
  classical geometry.
* **Correction.** κ ≤ Σ/t is *not* automatic at classical geometry. §5 constructs a legal M_r
  instance (f_2 with f_2(m) = N·q) in which a **single index-q congruence forces q on both sides**,
  so κ = 2, while Σ/t = (1+d)/2 < 2 for d = 1, 2 (equality at d = 3; for d ≥ 4 even κ = 2 is
  inside κ ≤ Σ/t). Verified exactly in CHECK 6 for d = 2,3,4,5
  (q | Res(a, x−m) and q | Res(a, f_2) for 50/50 sampled a, gcd(q,N) = 1, f_2(m) = Nq exactly).
  So a verifier who reads "classical GNFS satisfies κ ≤ Σ/t" as a theorem is wrong; what is true is
  the weaker t ≤ Σ, which §5 shows suffices.
* The "t > Σ part" of the parenthetical sa-n4r flagged is indeed **not** classical geometry, confirming
  sa-n4r's refusal to repeat it. I agree with sa-n4r and with the director.

---

## 2. Model M_r^SQ

As M_r (D3 §1: polynomials f_1..f_r irreducible, pairwise non-associate, sharing a projective root mod
N; skew s; heights h_i = ln M(f̂_{i,s}); axioms (N1_r)/(N2_r)/(N3_r)), with the sieve replaced by a
**chain of special-q lattices**. The algorithm chooses:

1. **A chain length k = k(N) ≥ 1, unbounded.** No charge-free limit on k.
2. **Per lattice j ∈ {1..k}, re-randomised freely:** a skew s_j > 0, a box radius A_j > 1, a sublattice
   L_j ⊆ Z^t (identified with polynomials of degree < t) of index D_j = e^{ℓ_j}, **ℓ_j unbounded**, and
   integers Q_{j,i} ≥ 1 for i = 1..r that are B_i-smooth and satisfy
   **Q_{j,i} | N_i(a) = Res_x(a, f_i) for every a ∈ L_j** (forced divisors).
   The polynomial family f_1..f_r is shared across the chain (it is what makes the relations
   combinable into one matrix); everything else may vary with j.
3. **Sieved sets** A_j ⊆ B(A_j, s_j, t) ∩ L_j with E_j := |A_j| and
   **E_j ≤ c_1 (3A_j)^t / D_j** (lattice points in a box = area/index, up to constants).
   Write x_j := t·ln(3A_j) + ln c_1 (**the log-area of lattice j's sieving region**), so
   e_j + ℓ_j ≤ x_j with e_j := ln E_j. The A_j are pairwise **disjoint** (see (D) below) and
   E := Σ_j E_j, e := ln E.
4. **Axioms on cofactors.** γ_i(a) := N_i(a)/Q_{j,i} for a ∈ A_j.
   * **(N1^SQ)** For each j and i, all but o(E_j) of a ∈ A_j satisfy
     ln|γ_i(a)| ≥ Ŝ_{j,i} := d_i(ln A_j − η_{A_j} − C_1) + (t−1)h_i(s_j) − ln Q_{j,i},
     with η_A = o(ln A). (Imposing the axiom on the cofactor rather than the norm is maximally
     generous to the adversary; this is g3's M_r^Q convention, kept verbatim.)
   * **(N2^SQ)** For each j and each non-empty J ⊆ {1..r},
     #{a ∈ A_j : γ_i(a) ≠ 0 B_i-smooth ∀i ∈ J} ≤ E_j·Π_{i∈J} ρ(û_{j,i})e^{C_2(û_{j,i}+1)},
     û_{j,i} := max(0, Ŝ_{j,i})/β_i. Dickman applies **within** each lattice, independently per lattice.
   * **(N3^SQ)** Relations as in (N3_r), per element, with adaptive per-element testing;
     R_tot := Σ_j Σ_{a∈A_j} max(0, |I(a)|−1) > Σ_{i=1}^r π(B_i).
5. **Cost, charged honestly:**
   Cost ≥ **E** (elements enumerated, summed over the chain)
        + **Σ_j Σ_{a∈A_j} k(a)** (smoothness tests)
        + **k·τ_red(t, ℓ_j)** (one lattice reduction / basis computation per special-q, τ_red ≥ 1)
        + **U^ω with U = Σ_i π(B_i) and ω = 2** (sparse block Lanczos/Wiedemann; per
          `notes/spotcheck-sa-conjC-la.md`, ω = 2 is the realistic exponent — Θ(U²w) with row weight
          w, ln w = o(L) — ω = 3 is dense elimination, ω ≈ 1 is only the cost of reading the matrix).
   All lower bounds below use only Cost ≥ E and Cost ≥ k; the ω = 2 term is monotone and can only
   help (sa-conjC-la Lemma LA-0), and in fact does not improve the bound, for the reason recorded
   there (π(B)² ≍ E already at the extremal parameters).

**(D) Why disjointness is WLOG, and in the adversary's favour.** If a ∈ A_j ∩ A_{j'}, its relation row
is the exponent vector of the factorisation of N_i(a) — the same integer either way — so the two rows
are identical and the second adds no rank. (N3^SQ) must therefore count distinct elements; deleting
duplicates only lowers cost. Note this is the step that keeps E honest: without it an adversary could
inflate E by re-enumeration, which *weakens* nothing but makes the bookkeeping unsound.

### 2.1 Faithfulness: source for the special-q construction, and the citation check

The construction I model is Pollard's lattice sieve, as refined by Franke–Kleinjung:

* J. M. Pollard, *The lattice sieve*, in A. K. Lenstra & H. W. Lenstra Jr. (eds.), **The Development of
  the Number Field Sieve**, Lecture Notes in Mathematics 1554, Springer 1993, pp. 43–49.
* J. Franke & T. Kleinjung, *Continued fractions and lattice sieving*, SHARCS 2005.

**GAP: both citations are from memory.** There is no network access in this session and neither paper is
in `sources/`, so I could not verify the volume/page data. Treat the bibliographic details as unchecked.

**What I *did* verify, in-repo.** `sources/integer_factorization/paper.txt` (the Cogentic L[1/3] Las
Vegas paper, already audited twice in this project) states the construction and its accounting
explicitly, lines 211 and 1959–1975:

> "we search the special-q0 lattice Λ_{q0,r} = {a g_1 ≡ b g_0 (mod q_0)} in a box B_{q0} of side
> E_{q0} ≈ √q_0 · L_N(1/3, 2)"
> "Λ_{q,r_q} := {(a,b) ∈ Z² : a ≡ b r_q (mod q)} (det Λ_{q,r_q} = q) … E_q²/(33q) ≤ |Λ_{q,r_q} ∩ B_q|
> ≤ E_q²/(31q)"

This confirms, from a source inside the repo, the three accounting facts M_r^SQ needs:
**(i)** the special-q lattice has **index exactly q** (so ℓ = ln q);
**(ii)** its point count in the box is **area/index** up to constants (so E_j ≤ c_1(3A_j)^t/D_j, with
c_1 absorbing 1/31 … 1/33 at t = 2);
**(iii)** the box side scales as **√q**, i.e. t·ln A_j = ln q + 2 ln(base side) = ℓ_j + e_j — the
per-lattice tightness x_j = e_j + ℓ_j, **not** a common ambient box. This third point turns out to be
the decisive modelling fact (§6), and I would not have got it right from the abstract description alone.

Also faithful by construction: ordinary special-q forces q on **one** side only (κ = 1), as the quoted
lattice does; the gain and the index coincide.

---

## 3. Lemma SQ-1 — chaining is free

**Lemma SQ-1.** In M_r^SQ, suppose (N3^SQ) holds. For each lattice j let i_0(j) := argmin_i Ŝ_{j,i}.
Then there exist a side i* and a lattice j* with i_0(j*) ≠ i* such that
> π(B_{i*}) < E · ρ(û_{j*,i*}) · e^{C_2(û_{j*,i*}+1)},
with **E the total enumerated count** Σ_j E_j.

*Proof.* Pointwise, for a ∈ A_j and **any** fixed excluded index i_0, max(0,|I(a)|−1) ≤ Σ_{i≠i_0} Y_i(a)
where Y_i(a) = 1{γ_i(a) ≠ 0 is B_i-smooth} (D3 §3's inequality; it holds for every choice of i_0 and
regardless of how T(a) was chosen adaptively, since |I(a)| ≤ Σ_i Y_i(a)). Apply it in lattice j with
i_0 = i_0(j) and sum:
  Σ_i π(B_i) < R_tot ≤ Σ_j Σ_{i ≠ i_0(j)} M_{j,i} = Σ_i M_i,  M_{j,i} := Σ_{a∈A_j} Y_i(a),
  M_i := Σ_{j : i_0(j) ≠ i} M_{j,i}.
Pigeonhole over the r sides: some i* has M_{i*} > π(B_{i*}). By (N2^SQ) with J = {i*},
M_{j,i*} ≤ E_j ρ(û_{j,i*})e^{C_2(û_{j,i*}+1)}. Let j* maximise ρ(û_{j,i*})e^{C_2(û_{j,i*}+1)} over the
lattices in the sum. Then
  π(B_{i*}) < Σ_{j} E_j ρ(û_{j,i*})e^{C_2(û_{j,i*}+1)} ≤ (Σ_j E_j)·ρ(û_{j*,i*})e^{C_2(û_{j*,i*}+1)}. ∎

**Why this is the structural point.** The right-hand side is *exactly* the hypothesis of D3's Lemma 5(2),
with the **total** E and a **single** lattice's threshold. There is no factor of k: the Dickman bounds
add with weights E_j, and Σ_j E_j = E. Hence:

> **In M_r^SQ the whole question reduces to the per-lattice trade.** Chaining, re-randomisation per
> lattice, unbounded k and adaptive testing contribute nothing beyond letting the adversary pick the
> single most favourable lattice. Prop 5's single-lattice analysis therefore *does* extend to chains —
> which is the question part 2 of the task asked, and the answer is yes.

CHECK 5 is the (trivial but worth having) numerical confirmation that the weighted-sum ≤ weighted-max
step is never lossy in the wrong direction: max over 20 000 random chains of
(Σ_j E_j ρ(u_j))/(E ρ(u_min)) = 1.000000.

*Note on i_0(j*) ≠ i*.* This is what licenses Ŝ_{j*,i*} ≥ ½(Ŝ_{j*,i_0(j*)} + Ŝ_{j*,i*}) below; it is
the multi-lattice form of D3's "sort the sides and drop the smallest". The sort is **per lattice**,
which is why Σ and H in §4 are indexed by j.

---

## 4. Lemma SQ-2 — the master per-lattice inequality

Fix a lattice j and the pair (i_0, i*) = (i_0(j), i*) from Lemma SQ-1. Write Σ := d_{i_0} + d_{i*},
H := h_{i_0}(s_j) + h_{i*}(s_j), L_j := ln A_j − η_{A_j} − C_1, g_j := ln Q_{j,i_0} + ln Q_{j,i*},
κ_j := g_j/ℓ_j (κ_j := 0 if ℓ_j = 0).

**Lemma SQ-2.** Ŝ_{j,i_0} + Ŝ_{j,i*} = ΣL_j + (t−1)H − g_j, and hence both

* **(A) index-payment form** (g3's Prop 5, now per lattice, with x_j ≥ e_j + ℓ_j):
  Ŝ_{j,i_0} + Ŝ_{j,i*} ≥ [Σ·x_j/t + (t−1)H] + ℓ_j(Σ/t − κ_j) − Σ(ℓ_j/t) − O(Σ) − Σ·η_A
  — more usefully, substituting x_j ≥ e_j + ℓ_j directly,
  **Ŝ_{j,i_0} + Ŝ_{j,i*} ≥ [Σ(e_j+ℓ_j)/t + (t−1)H] + ℓ_j(Σ/t − κ_j) − O(Σ) − Σ·η_A**;
* **(B) region form** (the one that matters, §6):
  **Ŝ_{j,i_0} + Ŝ_{j,i*} ≥ Σ·x_j/t + (t−1)H − κ_j·x_j − O(Σ) − Σ·η_A**, using ℓ_j ≤ x_j.

*Proof.* The identity is (N1^SQ) summed over the two sides. (A): L_j ≥ x_j/t − O(1) − η_A and
x_j ≥ e_j + ℓ_j, then regroup Σℓ_j/t − κ_jℓ_j as in Prop 5. (B): same, with g_j = κ_jℓ_j ≤ κ_jx_j. ∎

Form (A) reproduces Prop 5 exactly (so the "κ ≤ Σ/t ⇒ C1/C2 verbatim" implication survives chaining,
via Lemma SQ-1). Form (B) is new and is what removes the side condition.

**Instances of κ_j (what the model's adversary actually has).**
* *Ordinary special-q* (one root congruence, one side): ℓ = ln q, g = ln q, **κ = 1**. [verified
  against the in-repo source, §2.1]
* *Several independent root congruences, one or both sides*: κ = 1 (gains and indices both add).
* *Scalar dilation* L = mZ^t: ℓ = t ln m, Q_i = m^{d_i}, **κ = Σ/t exactly** — the sharpness example.
  Note dilation is just content: a = m·a′ with N_i(a) = m^{d_i}N_i(a′), so it is removed by primitive
  sieving, which M_r already permits (c_0 = 1/(2ζ(t))). Its forced divisor is moreover *constant* on
  the lattice, hence contributes a fixed exponent vector (rank ≤ 1 after the shift).
* *Shared root between the two sides* (§5): one index-q condition, gain 2 ln q, **κ = 2**. This is the
  instance that breaks κ ≤ Σ/t at classical geometry, and it is real (CHECK 6).

---

## 5. The shared-root mechanism: κ = 2 is reachable, and it still cannot escape

**Construction (legal in M_r, exact).** Fix d ≥ 1, a prime q with gcd(q, N) = 1, let M := N·q, pick
m with m^d ≤ M < (m+1)^d and let f_2 be the base-m expansion of M, so **f_2(m) = N·q** exactly; take
f_1 = x − m. Then f_1, f_2 share the projective root (m,1) mod N (so the pair is legal in M_r), **and**
they share the root m mod q. For t = 2 and a = a_0 + a_1x in the index-q lattice
L_q = {a : a_0 + a_1m ≡ 0 (mod q)}:
* q | N_1(a) = a_0 + a_1m by definition;
* q | N_2(a) = Σ_i f_{2,i}(−a_0)^i a_1^{d−i}, because a_0 ≡ −a_1m (mod q) gives
  N_2(a) ≡ a_1^d f_2(m) = a_1^d N q ≡ 0 (mod q).

So one index-q condition forces q on **both** sides: ℓ = ln q, g = 2 ln q, **κ = 2**.
**CHECK 6** verifies all of this in exact integer arithmetic for d = 2, 3, 4, 5 (q ≈ 10^6–2·10^6,
N = 1000003·999983): `f2(m) == N*q` exactly, shared root mod q, and q | both resultants for 50/50
random lattice points, gcd(q,N) = 1. The row that actually **violates** κ ≤ Σ/t is d = 2
(Σ/t = 3/2 < 2 = κ); d = 3 is the boundary and d ≥ 4 is inside the old condition. So the old side
condition fails on a two-dimensional family of legal instances, narrow but non-empty.

**Lemma SQ-3 (resultant slack — the gain is paid in heights).** If a prime power forces a common
divisor G of N_{i_0}(a) and N_{i*}(a) for all a in a sublattice, via f_{i_0}, f_{i*} sharing roots
mod G, then G | Res(f_{i_0}, f_{i*}); and N | Res(f_{i_0}, f_{i*}) unconditionally (D3 Lemma 1(2)).
Hence if gcd(G, N) = 1 then GN | Res, so
> **ln G ≤ ln|Res(f̂_{i_0,s}, f̂_{i*,s})| − n ≤ d_{i*}h_{i_0} + d_{i_0}h_{i*} − n + O(Σ ln Σ) + d_{i_0}d_{i*}ln 2.**
(If gcd(G, N) > 1 a single gcd factors N and the algorithm is not a sieve.) The upper bound on |Res|
is the standard Mahler/ℓ²-norm resultant bound, used at the skew-normalised polynomials (legitimate by
D3 Lemma 1(1), skew-invariance of Res).
**GAP:** I use the resultant upper bound |Res(f,g)| ≤ exp(d_g h_f + d_f h_g + O(Σ lnΣ) + d_fd_g ln2) from
standard height theory and did not re-derive the constants; its *form* is what Lemma SQ-4 needs and
the d_fd_g ln 2 term is exactly the quadratic nuisance D3's Lemma 2 was introduced to control on the
other side.

**Lemma SQ-4 (shared roots never escape, for t ≤ Σ).** Decompose the forced divisor so that
g_j ≤ ℓ_j + ln G_j (each congruence pays its index once; a common part pays once and gains twice).
Then for t ≤ Σ, with λ := min(1, (t−1)/d_max) and d_max := max(d_{i_0}, d_{i*}),
> Ŝ_{j,i_0} + Ŝ_{j,i*} ≥ Σ(e_j+ℓ_j)/t + (t−1)H − λ·ln G_j ≥ Σe_j/t + λn − err
> ≥ **(√2 − o(1))·√(e_j·n)**,
where err = O(Σ lnΣ + Σ η_A + λ d_{i_0}d_{i*}).

*Proof.* From (A), using g_j ≤ ℓ_j + ln G_j and Σ/t ≥ 1, the ℓ_j terms are non-negative, leaving
Ŝ ≥ Σe_j/t + (t−1)H − ln G_j. Both this and Ŝ ≥ Σe_j/t + (t−1)H (from ln G_j ≥ 0) are valid lower
bounds, so any convex combination is: Ŝ ≥ Σe_j/t + (t−1)H − λ ln G_j for λ ∈ [0,1]. Insert Lemma SQ-3:
Ŝ ≥ Σe_j/t + λn + h_{i_0}[(t−1) − λd_{i*}] + h_{i*}[(t−1) − λd_{i_0}] − err, and λ = min(1,(t−1)/d_max)
makes both bracketed coefficients ≥ 0 while h_i ≥ 0 (D3 Lemma 2(1)). So Ŝ ≥ Σe_j/t + λn − err. If
λ = 1 this is ≥ n − err. Otherwise λ = (t−1)/d_max and d_max ≤ Σ−1 < Σ, so
Ŝ ≥ Σe_j/t + (t−1)n/d_max − err ≥ 2√((t−1)e_jn/t) − err ≥ (√2−o(1))√(e_jn) by AM-GM and t ≥ 2. ∎

**CHECK 4** is the brute-force confirmation of the AM-GM step: over 1 500 240 parameter sets
(N ∈ {512, 1024, 4096, 65536} bits, e/L ∈ {0.2, 0.5, 0.9615, 1.2114, 1.9019, 3.0}, t ≤ 39,
d_1, d_2 ≤ 59, t ≤ Σ) the inequality Σe/t + (t−1)n/d_max ≥ √(2en) held with **0 violations**.

**CHECK 2** is the sharper, mechanism-specific version, done exactly rather than through Lemma SQ-3's
inequality. For the §5 construction (d_1 = 1, d_2 = d, h_2 = (n + ln q)/d because f_2 must now encode
N·q), the derivative of the pairwise cofactor threshold in θ := ln q is
> **(1+d)/t + (t−1)/d − 2**, and at t = 2 this equals **(d−1)(d−2)/(2d)**
(closed form verified for d ≤ 39). It is **≥ 0 for every t ≤ Σ with t, d ≤ 40 — no exceptions** — and
in fact ≥ 0 on all 741 tested rows with t > Σ as well. So the shared-root special-q is *exactly
neutral* at (t,d) ∈ {(2,1),(2,2),(3,2),(3,3),(4,3),(4,4),…} and **strictly harmful** otherwise: at
t = 2 the coefficient is +0.333 at d = 3, +0.750 at d = 4, +1.200 at d = 5. **CHECK 3** closes the
loop end-to-end: optimising the in-model cost over (d, e, θ, β) at t = 2, the shared-root special-q
gives exactly the same best constant as the plain box (2.1700 at 2048 bits, 2.1400 at 8192 bits) with
the optimum at **θ/L = 0**, i.e. the optimiser turns the mechanism off.

*(I spent a while believing this mechanism gave an L[1/4] algorithm. It does not: I had dropped the box
enlargement — the index-q lattice needs t·ln A ≥ e + ln q — and once that is restored the gain 2ln q is
over-paid by Σ ln q/t + (t−1)ln q/d. This is recorded because it is exactly the kind of error the
barrier is supposed to catch, and CHECK 2/CHECK 3 are what caught it.)*

**Consequence.** For t ≤ Σ the side condition κ ≤ Σ/t can be dropped: the canonical mechanisms with
κ > Σ/t (shared roots, κ = 2) are covered by Lemma SQ-4, and dilation (κ = Σ/t) is the boundary case
and is content.

---

## 6. Theorem SQ-1 — the barrier in M_r^SQ, and the removal of the side condition

Lemma SQ-2(B) is the stronger tool. It needs only an upper bound on ℓ_j by the region's own log-area.

**Hypotheses.**
* **(SQ-R) bounded regions.** x_j = o(n) for every lattice in the chain; equivalently the sieved
  polynomials have coefficients of height N^{o(1/t)}. *(Real NFS: x_j = t ln A_j ≍ e ≍
  n^{1/3}(ln n)^{2/3} = n^{o(1)} — satisfied by an enormous margin. The in-repo source's
  E_q ≈ √q·L_N(1/3,2) with q ≤ Q_0 = L_N(1/3, O(1)) gives x_j = Θ(n^{1/3}(ln n)^{2/3}).)*
* **(SQ-κ) bounded payment rate.** κ_j = O(1), or more generally κ_j = o(√(n/x_j)).
  *(κ = 1 for ordinary special-q; κ = 2 for shared roots; κ = Σ/t for dilation, which needs
  Σ/t = o(√(n/x_j)) — true for every published parameterisation.)*
* **(SQ-U) chain uniformity.** x_{j} ≥ (1−o(1))·e for every contributing lattice.
  *(Real special-q sieving satisfies this with equality: the q's of a given size cover the box, so
  E = Σ_j E_j ≍ |B| and x_j = e_j + ℓ_j = e_j + ln q = e. See §6.1.)*
* **(SQ-T) technical.** t = o(√n/(ln n)²), and D3's own hypotheses (for C2: t = o(n^{1/6}(ln n)^{1/3}),
  N outside Lemma 3's exceptional set E_ε(X), |E_ε(X)| ≤ X^{1−ε/2}).

**Theorem SQ-1.** Under (SQ-R), (SQ-κ), (SQ-U), (SQ-T), every algorithm in M_r^SQ — arbitrary
r ≥ 2, arbitrary t ≥ 2, **arbitrary chain length k**, **arbitrary and unbounded lattice indices D_j**,
arbitrary per-lattice skews/boxes/forced divisors, adaptive smoothness testing, and cost charged at
any linear-algebra exponent ω ≥ 0 (in particular the realistic ω = 2) — satisfies
> **ln Cost ≥ ln E ≥ ((8/9)^{1/3} − o(1))·n^{1/3}(ln n)^{2/3},   (8/9)^{1/3} = 0.961500**
for all N, and, off Lemma 3's exceptional set,
> **ln Cost ≥ ln E ≥ ((16/9)^{1/3} − ε)·n^{1/3}(ln n)^{2/3},   (16/9)^{1/3} = 1.211414.**
**No condition on κ_j beyond (SQ-κ), and no condition relating t to Σ, is required.**

*Proof.* Lemma SQ-1 gives i*, j* with π(B_{i*}) < E·ρ(û)e^{C_2(û+1)}, û = û_{j*,i*}, and
i_0(j*) ≠ i*, so 2Ŝ_{j*,i*} ≥ Ŝ_{j*,i_0(j*)} + Ŝ_{j*,i*}. Assume e ≤ 2n^{1/3}(ln n)^{2/3} (else done).
By Lemma SQ-2(B) and D3 Lemma 2(2) (h_{i_0}+h_{i*} ≥ n/Σ − lnΣ, unconditional and uniform in the skew):
  Ŝ_{j*,i_0} + Ŝ_{j*,i*} ≥ Σx_{j*}/t + (t−1)(n/Σ − lnΣ) − κ_{j*}x_{j*} − O(Σ) − Ση_A
    ≥ 2√((t−1)x_{j*}n/t) − κ_{j*}x_{j*} − err  ≥ (√2 − o(1))√(x_{j*}·n),
because (i) AM-GM over Σ and t ≥ 2 give the leading term, (ii) (SQ-R)+(SQ-κ) give
κ_{j*}x_{j*} = o(√(x_{j*}n)) — this is the whole content of the hypotheses — and (iii) err is
absorbed exactly as in D3 Lemma 4 Cases 1a/1b (η_A = o(ln A_j) makes Ση_A a relative o(1) of Σx_j/t;
(t−1)lnΣ ≤ (t−1)n/(Σ ln n) for Σ ≤ n/(ln n)²; for Σ > n/(ln n)², ln A_j ≥ ln(Σ/2) gives
Σx_j/t ≥ (1−o(1))Σ ln n and (SQ-T) makes this ≫ √(x_jn)).
By (SQ-U), x_{j*} ≥ (1−o(1))e, so Ŝ_{j*,i*} ≥ (1/√2 − o(1))√(en). D3's Lemma 5(2) applies verbatim —
its hypotheses are exactly "some side has more than π(B) smooth values" and "S ≥ (α−o(1))√(en)", both
now established for the cofactor on side i* with α = 1/√2 — and yields
e ≥ ((16α²/9)^{1/3} − o(1))n^{1/3}(ln n)^{2/3} = ((8/9)^{1/3} − o(1))n^{1/3}(ln n)^{2/3}. For C2,
replace D3 Lemma 2(2) by Lemma 3 (non-exceptional N) exactly as in D3 Lemma 4(2)/Theorem C2, giving
α = √(1−ε/2) and the constant (16/9)^{1/3} − ε. ∎

**GAP:** (error-term uniformity) step (iii) I checked in the main range Σ ≤ n/(ln n)²; the extreme-Σ
sub-case I verified only up to the hypothesis (SQ-T) and did not push to full generality in Σ and t
jointly. It is the same bookkeeping as D3 Lemma 4 Case 1b, with x_j in place of e.

**GAP:** (g_j ≤ ℓ_j + ln G_j) Lemma SQ-4 assumes this decomposition. It holds for every instance in
§4 (root congruences, dilation, shared roots, and additive mixtures), but I have **not** proved it for
an arbitrary sublattice-plus-divisor pair. Theorem SQ-1 itself does **not** use it — it uses only
g_j ≤ κ_jx_j with (SQ-κ) — so the GAP is confined to §5's sharper t ≤ Σ statement.

### 6.1 Why this removes the κ ≤ Σ/t condition, and what the old condition really was

Form (A) (Prop 5) bounds the gain by the **index payment** Σℓ_j/t, which is why it needs κ_j ≤ Σ/t:
the payment is a *rate*, and if the gain rate exceeds it, ℓ_j can be pushed and the bound degenerates.
Form (B) bounds the gain by the **region's own log-area**: ℓ_j ≤ x_j, because a sublattice of index D
has no points in a box of fewer than D points. That bound is absolute, not a rate — and the region's
log-area is the same quantity that drives the norm size *upward* (via ln A_j ≥ x_j/t), at rate Σ/t and
with the square-root AM-GM profit √(x_jn). So the trade is between a **linear** loss κ_jx_j and a
**square-root** gain √(x_jn): special-q loses, by a factor √(n/x_j) → ∞, as soon as the region is
smaller than the modulus (SQ-R). This is the clean reason special-q cannot change the exponent, and
it holds at **every** t and Σ, including t > Σ.

**Corollary SQ-1a (the exact escape threshold).** Since the loss is κ_jx_j and the gain
√2·√(x_jn), the forced-divisor trade can be net-positive **only if**
> **x_j > 2n / κ_j²**,
i.e. the per-lattice sieving region must have log-area exceeding 2n/κ_j². For ordinary special-q
(κ = 1) that is x_j > 2n; for the shared-root κ = 2 it is x_j > n/2. This is independent of t, of Σ,
and of the chain length. **CHECK 7 confirms it to three digits**: its only escaping rows sit at
x_j/n = 3.02 (κ = 1, needs > 2) and x_j/n = 0.502 (κ = 2, needs > 0.5). Since every sieve has
x_j = n^{o(1)} — CADO/NFS-scale regions are ~10^{9}–10^{12} points against n ≈ 10^{3} — the margin in
Corollary SQ-1a is a factor n^{1−o(1)}, not the factor 3.4–11.7 of g3's Σ*/t table.

Concretely at the real parameters: x_j ≍ e ≍ n^{1/3}(ln n)^{2/3}, so √(n/x_j) ≍ n^{1/3}(ln n)^{-1/3}
— at 1024 bits that factor is ≈ 4.9, at 65536 bits ≈ 16.5. The forced-divisor gain is second-order in
the barrier's own scaling, which is why lattice sieving is a memory/locality device, as both g3 and the
practice literature say.

---

## 7. Theorem SQ-2 — the t > Σ escape, and the multi-lattice d = 1 degeneracy

### 7.1 Where the escape lives

Under (SQ-κ) alone, dropping (SQ-R), form (B) gives
Ŝ_{j,i_0} + Ŝ_{j,i*} ≥ x_j(Σ/t − κ_j) + (t−1)H − O(Σ) − Ση_A.
For κ_j > Σ/t the x_j-coefficient is negative, so the bound degenerates **only by taking x_j large**,
and the degeneracy threshold is
> x_j ≳ [(t−1)H + e_j]/(κ_j − Σ/t),  i.e. for ordinary special-q (κ=1), **x_j ≳ t(t−1)H/(t−Σ) = Θ(n)**
(using H ≥ n/Σ − lnΣ) — which is **exactly sa-n4r §2's pinned value ℓ = t(t−1)H/(t−Σ)**, recovered
here from the multi-lattice side. So:

> **The t > Σ / κ > Σ/t escape is not a special-q phenomenon. It requires a sieving region of log-area
> Θ(n) — polynomial coefficients of height N^{Θ(1/t)} and a forced divisor equal to all but n^{O(1)} of
> the norm — and it is reached at exactly the same parameters with k = 1 as with k unbounded.**
> Chaining neither opens nor widens it.

sa-n4r's own numerics agree: its `out/n4r_params.log` tabulates ln A = O(n), cofactors n^{O(1)},
û_i ≤ 1 over 90 parameter sets. That is the artefact's address, and (SQ-R) is its complement.

**Is it a real algorithm or a model artefact?** A model artefact, on three counts, two of which are
sa-n4r's and one new. (a) It needs the sieve to enumerate E = e^{O(n^{1/3+o(1))}} points of a region
containing e^{Θ(n)} of them — a sparse subset of a vastly larger box. If that subset is itself a
lattice intersection (the only way a sieve enumerates it cheaply), then the lattice *is* the region and
x_j = e_j + ℓ_j, which is (SQ-R) again at the real scale. This is the new count and it is what §2.1's
in-repo source settles in practice's favour. (b) The forced divisor is constant on each lattice, so it
contributes a fixed exponent vector per block (sa-n4r Thm 3 / g3's rank-≤-1 reading). (c) For
d_{i_0} = d_{i*} = 1 it is provably degenerate — now for chains too, next.

### 7.2 Theorem SQ-2 (closes sa-n4r §4's CAVEAT)

sa-n4r proved (Thms 2+3) that for d_{i_0} = d_{i*} = 1 and every t, a **single**-lattice M_r^Q artefact
is degenerate, and flagged as open: *"Real special-q sieving runs k lattices with k different forced
divisors; then there are k lines, relations from different lattices need not be proportional, and
Theorems 2–3 do not apply. Closing the multi-lattice version is open even for d = 1."*

**Theorem SQ-2.** In M_r^SQ with d_{i_0} = d_{i*} = 1 and any t, any k, suppose the cofactors are
bounded by C_i with 2C_{i_0}C_{i*} < N (the artefact's regime: C_i = n^{O(1)}). Then:
1. **Per-block proportionality.** Within each lattice j, all cofactor pairs are proportional:
   (γ_{i_0}(a), γ_{i*}(a)) = ι(a)·(u_j, v_j) for fixed integers (u_j, v_j).
   *Proof.* Writing f_i = c_ix − b_i with b_i/c_i ≡ m (mod N), N_i(a) = ±c_i^{t−1}a(b_i/c_i), so
   c_{i*}^{t−1}N_{i_0}(a) ≡ c_{i_0}^{t−1}N_{i*}(a) (mod N) for every a of degree < t (sa-n4r's Fact,
   verified there for 25/25 random a at each t ≤ 7, image lattice of determinant exactly N). Hence the
   cofactor pairs of block j lie in Λ_j := {(x,y) : c_{i*}^{t−1}Q_{j,i_0}x ≡ c_{i_0}^{t−1}Q_{j,i*}y
   (mod N)}, with det Λ_j = N unless gcd(c_{i_0}c_{i*}Q_{j,i_0}Q_{j,i*}, N) > 1 — in which case one gcd
   factors N. Two non-proportional points of Λ_j have |det| a nonzero multiple of N and
   |det| ≤ 2C_{i_0}C_{i*} < N: contradiction. ∎
2. **Each block carries one congruence, known in advance.** Substituting into the Fact and cancelling
   ι(a) (legitimate unless gcd(ι(a), N) > 1, which is one more gcd per element):
   > c_{i*}^{t−1}Q_{j,i_0}u_j ≡ c_{i_0}^{t−1}Q_{j,i*}v_j (mod N),
   a congruence **independent of a**. So every relation in block j yields the *same* congruence
   ω_j := c_{i*}^{t−1}Q_{j,i_0}u_j / (c_{i_0}^{t−1}Q_{j,i*}v_j) ≡ 1 (mod N), determined by the
   construction's own parameters.
3. **Hence the sieve and the linear algebra are redundant.** Any GF(2) dependency over a multiset S of
   used relations produces X ≡ ±Y with X/Y a product Π_j ω_j^{m_j} times (Π_{a∈S}ι(a))^{1/2}-type
   rational factors, where the m_j are determined by how many relations of each block were used. Every
   candidate factor is therefore already produced by **O(E + k) gcds** on quantities the construction
   writes down without sieving: gcd(ν_j − δ_j, N) over the ≤ k fixed rationals ω_j = ν_j/δ_j and their
   products indexed by the m_j, plus gcd(ι(a), N) for the E sieved elements and
   gcd(c_{i_0}c_{i*}Q_{j,i_0}Q_{j,i*}, N) per block.

This is exactly sa-n4r's Theorem 3 conclusion, now for arbitrary chains: **the k-lines objection is
answered — there are k lines, but each line is a single pre-computed congruence, so k lines give k
congruences, not k·E_j of them.** The d = 1 case is therefore closed in M_r^SQ for every t and every k.

*GAP:* (inherited, unchanged) as in sa-n4r, I prove redundancy, not failure — I do not prove those
O(E + k) gcds are trivial, since ω_j depends on the adversary's own Q_{j,i}, u_j, v_j. That is the
honest stopping point and it is the same one sa-n4r reached.

*Still open (and untouched by this report):* **t > Σ with x_j = Θ(n) and max(d_{i_0}, d_{i*}) ≥ 2.**
sa-n4r Thm 4 (no distinct-rows axiom can restore C1/C2) and its §5 (for degree ≥ 2 the norm pair is
*not* confined to a determinant-N sublattice — verified for (1,2),(1,3),(2,2) at t = 3…7, with the
structural reason that Res is a form of degree d_i and Norm(ξ) mod N is not determined by ξ mod 𝔭) both
stand, and both say the lattice/Minkowski route to this case does not exist. Theorem SQ-1 makes the
case moot for any sieve with x_j = o(n), which is every sieve, but does not close it in the model.

---

## 8. Prop 5's Σ*/t numerics: what they settle

g3 reported that at the barrier's own optimum Σ*/t → ∞ — 3.4 at 1024 bits, 11.7 at 65536 — so the
margin in κ ≤ Σ/t grows. **I recomputed this independently (CHECK 1)** and reproduce it exactly:
with e = (8/9)^{1/3}n^{1/3}(ln n)^{2/3}, t = 2, the minimiser of Σe/t + (t−1)n/Σ is
Σ* = √(t(t−1)n/e) (confirmed against an independent ternary search to 3 decimals), giving

| bits | n | e | Σ* | Σ*/t |
|---|---|---|---|---|
| 1024 | 709.8 | 30.07 | 6.871 | **3.44** |
| 4096 | 2839.1 | 54.24 | 10.232 | **5.12** |
| 16384 | 11356.5 | 95.83 | 15.395 | **7.70** |
| 65536 | 45426.1 | 166.83 | 23.336 | **11.67** |

**The computation is correct, and it settles less than it looks.** Σ* is the Σ that *minimises the
barrier's own bracket* — i.e. it describes where the adversary would sit if it were optimising the
bracket alone. An adversary is free **not** to sit there: it may pick small degrees and large t
deliberately, accepting a worse bracket in exchange for a larger forced divisor. So the Σ*/t table

* **does** show that ordinary special-q is asymptotically strictly harmful *at the unconstrained
  optimum*, for a single lattice;
* **does not** cover the chained case (now covered by Lemma SQ-1: chaining is free);
* **does not** cover the t > Σ regime at all (now addressed by §6.1/§7.1: it needs x_j = Θ(n));
* **does not** cover κ > Σ/t (now addressed by §5: shared roots reach κ = 2 at classical geometry and
  still lose).

So g3's numerics are a consistency check on the safe regime, not a settlement of the model. Theorem
SQ-1 is the settlement, and its mechanism is different: a linear loss κ_jx_j against a square-root
gain √(x_jn), not a comparison of Σ to t.

---

## 9. Numerics

All dependency-free (`python3 -I`), in `scripts/sq_checks.py`; log `out/sq_checks.log`. `sympy`/`scipy` are not installed and are not used.

| check | what | result |
|---|---|---|
| 0 | Dickman ρ by the delay equation, validated against ρ(u) ≤ 1/⌊u⌋! | PASS, u = 2.5…12.5 |
| 1 | Σ*/t at the barrier optimum, vs independent ternary search | reproduces g3: 3.44/5.12/7.70/11.67 |
| 2 | shared-root trade coefficient (1+d)/t + (t−1)/d − 2; closed form (d−1)(d−2)/(2d) at t=2 | ≥ 0 on **all** t ≤ Σ rows (t,d ≤ 40); 0 negative rows among the 741 with t > Σ either |
| 3 | end-to-end in-model optimisation, plain box vs shared-root special-q, t = 2 | identical constants (2.1700 @2048b, 2.1400 @8192b), optimum at θ/L = 0 |
| 4 | AM-GM step Σe/t + (t−1)n/d_max ≥ √(2en) for t ≤ Σ | 0 violations in 1 500 240 parameter sets |
| 5 | Σ_j E_jρ(u_j) ≤ E ρ(u_min) (Lemma SQ-1's weighting step) | max ratio 1.000000 over 20 000 random chains |
| 6 | exact instance of the κ = 2 shared-root construction | f₂(m)=Nq exact, shared root mod q, q \| both norms 50/50, d = 2,3,4,5 |
| 7 | adversary optimisation over chained special-q (κ = 1, 2; t ≤ Σ and t > Σ) | see §9.1 |

### 9.1 CHECK 7 in full, including the one row that escapes

Optimising ln(Cost)/n^{1/3}(ln n)^{2/3} inside the model over (t, Σ, e, ℓ, β) with x_j = e+ℓ = t ln A_j,
H = n/Σ − lnΣ, Ŝ_{i*} = ½[Σ ln A_j + (t−1)H − κℓ], and ln Cost = max(e, 2β − 2lnβ) at ω = 2:

| bits | | c | t | Σ | ℓ/e | lnA_j / n |
|---|---|---|---|---|---|---|
| 2048 | plain box (ℓ=0), t ≤ Σ | 0.8400 | 2 | 7 | 0 | 1.25e-2 |
| 2048 | special-q κ = 1, t ≤ Σ | **0.8400** | 2 | 7 | **0** | 1.25e-2 |
| 2048 | abstract κ = 2, t ≤ Σ | 0.6000 | 2 | 2 | 0.5n/e | **0.259** |
| 2048 | t > Σ, κ = 1 | 0.6000 | 3 | 2 | 1.5n/e | **1.006** |
| 65536 | plain box (ℓ=0), t ≤ Σ | 0.9200 | 2 | 21 | 0 | 1.76e-3 |
| 65536 | special-q κ = 1, t ≤ Σ | **0.9200** | 2 | 21 | **0** | 1.76e-3 |
| 65536 | abstract κ = 2, t ≤ Σ | 0.6000 | 2 | 2 | 0.5n/e | **0.251** |
| 65536 | t > Σ, κ = 1 | 0.6000 | 3 | 2 | 1.5n/e | **1.001** |

Three things to read off, the third of which I had to chase down.

* **Ordinary special-q (κ = 1) buys exactly nothing at t ≤ Σ**: identical constant to the plain box,
  with the optimiser setting ℓ/e = 0. This is Theorem SQ-1 seen from the construction side.
* The plain-box column rises with N (0.8400 → 0.9200) toward (8/9)^{1/3} = 0.9615, as an asymptotic
  lower bound should: a useful sanity check that the grid and the barrier are talking about the same
  quantity.
* **The κ = 2 and t > Σ rows do escape** (c = 0.6000 is the grid's floor for e, i.e. the model
  degenerates and the "cost" is bounded only by the grid) — **but only at ln A_j / n = 0.25…1.0, i.e.
  x_j = Θ(n)**, which is precisely where (SQ-R) fails and, since √(n/x_j) = O(1) there, where (SQ-κ)
  fails too. The escapes respect Theorem SQ-1's hypotheses exactly: they need both to fail together.

**Apparent contradiction with §5, resolved.** CHECK 7's κ = 2 row is at t = 2, Σ = 2 (so d_{i_0} =
d_{i*} = 1) and t ≤ Σ, where §5's Lemma SQ-4 says shared roots cannot escape. There is no
contradiction: CHECK 7 imposes κ = 2 **abstractly**, with no mechanism attached, whereas Lemma SQ-3
bounds the shared-root gain by the resultant slack. At Σ = 2 with the model's own height bound
H = n/Σ = n/2, that slack is d_{i*}h_{i_0} + d_{i_0}h_{i*} − n = H − n = −n/2 < 0, so **ln G ≤ 0: no
shared-root gain exists at those heights at all.** To make the slack positive the adversary needs
H ≳ n, and then (t−1)H ≥ n enters the threshold directly and swamps √(en). So CHECK 7's κ = 2 escape
is not realisable by the only κ > Σ/t mechanism I could construct; it is a statement about the
abstract axiom, not about special-q. (Its parameters also put it at d_{i_0} = d_{i*} = 1, where
Theorem SQ-2 shows any such artefact is degenerate regardless.)

---

## 10. Adversarial self-pass (no second-family critique available: `agy` quota exhausted to ~2026-12-12)

1. *"Lemma SQ-1's pigeonhole is over i only; you need a pigeonhole over (j,i), which costs a factor k."*
   Checked: no. The j-aggregation happens **before** the pigeonhole (M_i := Σ_j M_{j,i}), so the
   pigeonhole is over r sides only; the j-dependence is then absorbed by Σ_j E_j = E in the
   weighted-max step. Taking a max over j of a quantity whose weights sum to E is lossless. This was
   the first thing I got wrong and it is the hinge of the whole report.
2. *"The max over j picks the adversary's best lattice, so you lose."* True, and accounted: the bound
   is stated at that lattice (j*), and (SQ-U) is exactly the hypothesis that the best lattice is not
   anomalously small. Without (SQ-U) the argument degrades — see item 5.
3. *"κ ≤ Σ/t is a theorem, not a hypothesis, at classical geometry."* Refuted by my own §5 construction
   and CHECK 6. I had assumed it and had to retract. This is the correction to the director's prompt.
4. *"The shared-root mechanism gives an L[1/4] algorithm."* I believed this for a while. **Wrong**: I
   had omitted the mandatory box enlargement t·ln A ≥ e + ln q. CHECK 2's closed form and CHECK 3's
   end-to-end optimisation both show the mechanism is neutral at d ≤ 2 and strictly harmful at d ≥ 3.
   Recorded in §5 rather than deleted, because it is the error the barrier exists to catch.
5. *"(SQ-U) is doing all the work and is unjustified."* Partly fair. (SQ-U) is satisfied **with
   equality** by real special-q sieving (§6.1: the q's cover the box, so x_j = e_j + ln q = e), and
   §2.1's in-repo source pins the scaling that makes it so. But it is a genuine hypothesis. Without
   it the adversary can add "poisoned" lattices with O(1) points and a bad threshold; those contribute
   O(1) each to the smooth count, so a trimming argument should handle them — I wrote it out and it
   needs ln k = o(β), which fails precisely when k ≍ E, i.e. one point per lattice. **I do not claim
   the fully non-uniform chain**; I claim it is not sieving (a "lattice sieve" with one point per
   lattice is a list of points), and I record it as open, with the exact reason. Listed as GAP.
6. *"Disjointness of the A_j is an assumption that helps you."* It restricts the adversary, so it must
   be justified, and §2(D) does: duplicate elements give identical relation rows (the row is a function
   of the integer N_i(a) alone), so they add no rank, and (N3^SQ) must count distinct elements. If one
   instead allowed duplicates and counted them in E, the adversary's E would grow without new relations,
   which only strengthens the lower bound on Cost. Either way the conclusion stands.
7. *"Lemma SQ-2(B)'s ℓ_j ≤ x_j is too crude."* It is crude — it throws away the whole index-payment
   structure — and that is the point: being crude in the *gain* and keeping the √(x_jn) profile in the
   *loss* is what makes the conclusion independent of κ and of t vs Σ. The crudeness costs nothing
   because the gain is linear and the loss is square-root.
8. *"Lemma SQ-3 uses a resultant upper bound you did not derive."* Accepted and GAP-marked. Only §5's
   sharper statement depends on it; Theorem SQ-1 does not.
9. *"Charging ω = 2 should change something."* It does not, for the reason sa-conjC-la established and
   I did not re-derive: at the lower bound's extremal parameters π(B)² ≍ E, so a U² charge is free.
   I take that from `notes/spotcheck-sa-conjC-la.md` (Claude-spot-checked) rather than re-proving it.
   The model charges it anyway, per the task.
10. *"Theorem SQ-2 might be circular."* Same weakening as sa-n4r: I claim redundancy (an explicit
    O(E+k)-gcd substitute), not that no factor appears. GAP-marked.
11. *"You never used (N2^SQ) for |J| ≥ 2."* Correct, and deliberate — the barrier uses single-side
    smoothness only (my round-1 spot-check and g3's Prop 1 both found this). It means the constant is
    not tight (joint J = {i_0, i*} would help) and that **no cross-side correlation of any origin,
    including special-q-induced correlation, can affect the bound**. Worth stating: special-q *does*
    correlate the two sides (§5's shared root is exactly that), and the barrier is immune by design.
12. *Citations.* Pollard 1993 and Franke–Kleinjung 2005 are from memory and GAP-marked. The
    construction and its accounting are verified against an in-repo source (§2.1), which is the part
    the proof actually relies on.

---

## CLAIMED RESULTS

**Proved, inside M_r^SQ and given its axioms (which inherit (N2_r)'s Dickman heuristic — the
project's standing gap, unchanged here).**

1. **Lemma SQ-1 (chaining is free).** An unbounded chain of special-q lattices, each with its own
   index, box, skew and forced divisors, collapses to one lattice in the C1/C2 counting chain with
   E = Σ_jE_j: π(B_{i*}) < E·ρ(û_{j*,i*})e^{C_2(û+1)}, no factor of k. Multi-lattice sieving adds no
   mechanism. Rigorous; the j-aggregation-before-pigeonhole step is the content.
2. **Lemma SQ-2 (master per-lattice inequality), forms (A) and (B).** (A) is g3's Prop 5 per lattice;
   (B) Ŝ_{j,i_0}+Ŝ_{j,i*} ≥ Σx_j/t + (t−1)H − κ_jx_j − err, bounding the gain by the region's log-area
   rather than by an index-payment *rate*. Rigorous.
3. **Theorem SQ-1 (the barrier in M_r^SQ).** Under (SQ-R) x_j = o(n), (SQ-κ) κ_j = o(√(n/x_j)),
   (SQ-U) x_j ≥ (1−o(1))e, (SQ-T) t = o(√n/(ln n)²): C1/C2 hold **verbatim with the same constants**
   (8/9)^{1/3} = 0.961500 for all N and (16/9)^{1/3} = 1.211414 off Lemma 3's exceptional set, for
   arbitrary k, arbitrary unbounded indices, per-lattice re-randomisation, adaptive testing, and
   ω = 2 linear algebra. **The side condition κ ≤ Σ/t is removed, and so is any condition relating
   t to Σ.** One **GAP:** error-term uniformity in extreme Σ, step (iii).
4. **Why (the mechanism), and Corollary SQ-1a.** Special-q trades a **linear** loss κ_jx_j against a
   **square-root** gain √2·√(x_jn), so it loses by a factor √(n/x_j) → ∞ whenever the region is
   smaller than the modulus, and the trade can be net-positive **only if x_j > 2n/κ_j²** —
   independent of t, of Σ and of the chain length. CHECK 7's only escaping rows sit at x_j/n = 3.02
   (κ = 1, threshold 2) and 0.502 (κ = 2, threshold 0.5): the criterion is confirmed to three digits.
   At real parameters the margin is a factor n^{1−o(1)}.
5. **Lemma SQ-3 + Lemma SQ-4 (shared roots).** A legal M_r instance reaches **κ = 2 > Σ/t** at
   classical geometry (t = 2, Σ = 3), exhibited exactly (CHECK 6); but the gain is bounded by the
   resultant slack GN | Res(f_1,f_2), and for t ≤ Σ the trade is still non-negative — exactly neutral
   at t = 2, d ≤ 2, strictly harmful for d ≥ 3, with coefficient (d−1)(d−2)/(2d). CHECK 2 (all
   t,d ≤ 40), CHECK 3 (end-to-end optimisation: the optimiser sets θ = 0). One **GAP:** the
   g_j ≤ ℓ_j + ln G_j decomposition (not used by Theorem SQ-1).
6. **Theorem SQ-2 (closes sa-n4r §4's CAVEAT).** For d_{i_0} = d_{i*} = 1, any t and **any chain
   length k**, the forced-divisor artefact is degenerate: cofactor pairs are proportional within each
   block, each block yields a single congruence fixed by the construction, and the sieve plus linear
   algebra are replaceable by O(E + k) gcds. sa-n4r's "k lines" objection is answered. One **GAP:** redundancy, not failure (inherited).
7. **Diagnosis (the publishable observation the task asked for).** The t > Σ / κ > Σ/t escape is **not
   a special-q phenomenon and is not widened by chaining.** It lives at x_j ≳ t(t−1)H/(t−Σ) = Θ(n) —
   the same pinned value sa-n4r derived with k = 1 — i.e. coefficients of height N^{Θ(1/t)} and a
   forced divisor equal to all but n^{O(1)} of the norm. It is a **model artefact**: a sieve
   enumerating e^{n^{1/3+o(1)}} points of a region holding e^{Θ(n)} of them must enumerate a sparse
   subset, and the only cheap way is a lattice — at which point the lattice *is* the region and (SQ-R)
   holds again. The repair is therefore to bound the region, not to add a distinct-rows axiom
   (which sa-n4r Thm 4 proved can never work).
8. **Framing verified, with a correction.** Classical GNFS (t = 2, Σ = 1+d ≥ 3) is in the safe regime;
   the director's framing is right. But κ ≤ Σ/t is **not** a theorem there (item 5), so the correct
   statement of the safe condition is t ≤ Σ, or better (SQ-R).
9. **CHECK 7 (in-model construction side).** Ordinary special-q (κ = 1) at t ≤ Σ gives *exactly* the
   plain-box constant with the optimiser setting ℓ = 0 (0.8400 at 2048 bits, 0.9200 at 65536, both
   rising toward (8/9)^{1/3} = 0.9615 as an asymptotic lower bound should). The only rows that escape
   are an *abstract* κ = 2 and t > Σ, and both only at ln A_j / n ∈ [0.25, 1.0] — i.e. exactly where
   (SQ-R) and (SQ-κ) fail together, as Theorem SQ-1's hypotheses require. §9.1 also shows the
   abstract κ = 2 escape is **not realisable by the shared-root mechanism** (the resultant slack is
   negative at those heights), so I know of no mechanism that reaches it.
10. **g3's Σ*/t computation re-verified** (3.44 / 5.12 / 7.70 / 11.67 at 1024/4096/16384/65536 bits,
   Σ* = √(t(t−1)n/e) confirmed against independent minimisation). It settles only the single-lattice
   question at the unconstrained optimum: not chains, not t > Σ, not κ > Σ/t.

**What remains open.**

11. **The fully non-uniform chain** (no (SQ-U)): k ≍ E lattices with O(1) points each. The trimming
    argument I wrote needs ln k = o(β) and fails exactly there. I argue it is not a sieve, but the
    axioms do not exclude it. **Open; this is the one place where unbounded chaining is not settled.**
12. **t > Σ with x_j = Θ(n) and max(d_{i_0}, d_{i*}) ≥ 2** — sa-n4r's open regime, **untouched**.
    Theorem SQ-1 makes it vacuous for any sieve with x_j = o(n), but does not close it in the model.
    sa-n4r §5's structural result (no determinant-N object exists for degree ≥ 2) still says the
    lattice/Minkowski route to it does not exist.
13. **(N2_r)/(N2^SQ) remains a heuristic** — the project's standing gap, untouched by this report, and
    unaffected by GRH (g3's absorption lemma: gains of size o(u ln u) are absorbed, and special-q
    supplies G = O(u); my §6.1 is the sharper, non-asymptotic version of the same statement).
14. **Citations unverified** (Pollard 1993 volume/pages; Franke–Kleinjung 2005) — no network. The
    construction itself is verified against an in-repo source.

**Net effect on STATUS.md's Wall II.** The side condition "κ ≤ Σ/t, i.e. sieves without
unbounded-index lattice sieving" can be **replaced** by "sieving regions of log-area o(n)", which
covers unbounded-index special-q, unbounded chains, re-randomisation per lattice, and every degree
geometry including t > Σ — and is satisfied by every NFS variant ever implemented by a factor
n^{1−o(1)}. The barrier's constants are unchanged. The hole the task was aimed at is, in my judgement,
**closed for the special-q mechanism**, and what is left (items 11–12) is a region-size degeneracy that
is not about special-q at all.
