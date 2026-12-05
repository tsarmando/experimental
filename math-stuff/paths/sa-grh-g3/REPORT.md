# sa-grh-g3 — Does Dirichlet GRH permit a factoring algorithm with α < 1/3?

**Verdict: No, and the reason is structural rather than contingent.** GRH's entire arithmetic content
for this problem is *equidistribution / lower bounds* on counts of smooth numbers (and primes) in
structured sets. The barrier of this repo needs only an *upper* bound on one such count, on one side of
the sieve. Upper bounds of exactly the required strength are unconditional theorems about integers; the
only gap in (N2_r) is the transfer of those theorems from integers to values of norm forms at lattice
points, and GRH says nothing whatever about that transfer. I prove below that every perturbation
mechanism GRH can license (congruence/AP restriction, special-q, improved root properties, cross-side
correlation) multiplies the smoothness density by at most `exp(O(u))`, which (N2_r)'s own slack
already absorbs, whereas a violation of the barrier requires a gain of `exp(Ω(u ln u))`.

**Hypothesis labelling.** Dirichlet GRH is treated as a theorem throughout, per the run's instructions:
*announced 20 Nov 2026 (Alpöge with Claude), Lean-formalized, **CLAIMED AND NOT REFEREED***. Scope:
ζ(s), all L(s,χ), hence ζ_K for **abelian** K/Q; **not** Dedekind zetas of non-abelian fields, not
Artin/automorphic L-functions (notes/grh-impact.md). Every conclusion in this report is of the form
"GRH yields no escape", so **nothing here depends on the announcement surviving review**: if the
announcement fails, the conclusions stand unchanged (and a fortiori).

Notation of runs/conjC/round_1/D3.draft.md: n = ln N, E = e^e sieved elements, t = degree bound of the
sieved polynomials a, d_i = deg f_i, Σ = d_1 + d_{i*}, h_i = ln M(f̂_{i,s}), β_i = ln B_i,
S_i = d_i(ln A − η_A − C_1) + (t−1)h_i, u_i = S_i/β_i, and L[1/3,c] = exp(c·n^{1/3}(ln n)^{2/3}).
The barrier is Theorem C1: ln Cost ≥ ((8/9)^{1/3} − o(1))·n^{1/3}(ln n)^{2/3} for every r = r(N) ≥ 2.

---

## 0. What "GRH is compatible with the axioms" can rigorously mean

This needs care, because if Dirichlet GRH is a theorem then it implies every true statement, so
"GRH ∧ N2_r" is consistent iff N2_r is true — which is not what the question is about. Three precise
readings, in increasing strength; I establish all three.

* **(R0) Proof-theoretic irrelevance.** The derivation Theorem C1 = (N1_r ∧ N2_r ∧ N3_r) ⇒ bound is a
  theorem of ordinary mathematics that nowhere mentions an L-function. Hence for any theory T,
  T ⊢ barrier whenever T ⊢ N1_r ∧ N2_r ∧ N3_r; adding GRH as an axiom cannot weaken the conclusion.
  *This is trivial, and it is the exact formal content of the repo's slogan "GRH cannot break our
  barrier".* It is also the only part that is fully rigorous without qualification.
* **(R1) No GRH-derived tool proves ¬N1_r / ¬N2_r / ¬N3_r.** The substantive claim. Proving ¬N2_r means
  exhibiting (for infinitely many N) an admissible sieved set whose smooth-norm density exceeds the
  Dickman bound *by more than the axiom's slack*. §2 quantifies the slack (Prop. 2) and shows every
  GRH-licensed mechanism falls inside it (Prop. 3, Cor. 4).
* **(R2) Direction of evidence.** GRH does not merely fail to break (N2_r); it makes it *more* secure,
  by widening the range in which the Dickman model is a theorem (Hildebrand) and by killing the only
  known analytic mechanism (character bias / exceptional zeros) that could concentrate smooth numbers
  in a residue class. §2.3.

---

## 1. (a) N1_r and N3_r: GRH-independent, and compatibility is trivial

### 1.1 N1_r (per-side norm size) — a theorem, with no analytic content

For the full skewed box A = B(A,s,t), (N1_r) is **proved** (D3 Proposition 1): all but o(E) elements
satisfy N_i(a) ≠ 0 and ln|N_i(a)| ≥ d_i(ln A − √(ln A)) + (t−1)h_i(s). I re-checked that proof's
ingredients: (i) the resultant product formula |Res(a,f_i)| = |f_{i,d_i}|^{t−1}∏_u|a(α_u)|; (ii) a
first-moment estimate E[ln⁺(A/|â_s(β_u)|)] < 1 over one extreme coordinate, by comparing a sum to
∫ln x; (iii) the identity ln M(f̂) = ln|lc| + Σ ln max(1,|β_u|); (iv) union bound + Markov. **No prime
counts, no character sums, no zeta values, no L-function appears.** So (N1_r) for boxes is a theorem,
hence implied by GRH vacuously; compatibility is immediate, and GRH can neither strengthen nor weaken it.

For **non-box** sieved sets (N1_r) is a genuine assumption (R2-A Prop. D, "cusp gap"). Its failure modes
are Diophantine: the set would have to concentrate on the small-value locus of the norm form. The
sharpest tools there — Mahler/Bean (Compositio 92, 1994), Stewart (JAMS 4, 1991), Thunder (Annals 153,
2001), Heath-Brown's determinant method — are unconditional and, to my knowledge, gain nothing from
GRH; counting lattice points near |F(x)| ≤ X is not an L-function question.
**GAP:** "GRH does not improve these Diophantine bounds" is a literature judgement, cited from memory
and **not verified** against the papers.

### 1.2 N3_r (relations, unknowns, cost) — combinatorics, plus π(x) at the crudest level

(N3_r) has three parts: the relation rule (|I(a)|−1 relations per element, via the common evaluation map
to Z/NZ — pure algebra); the unknown count Σ_i π(B_i); and Cost ≥ E + Σ_a k(a) (definitional).
The only arithmetic function in sight is π. The barrier uses it only through Rosser–Schoenfeld
π(x) > x/ln x (x ≥ 17), i.e. ln π(B) > β − ln β, an unconditional bound already tight to the
(1−o(1)) the proof needs. RH would refine π(B) to Li(B) + O(√B ln B), a relative change of
O(B^{−1/2+ε}) — invisible at the scale e^{...}. **GRH-independent; and the barrier's use of π is
insensitive to any conceivable improvement.**

Honest caveat (independent of GRH, and flagged by standing instruction 8): "relations > unknowns" is
*sufficient* for a GF(2) dependency to exist but *not necessary*, and a dependency among structured rows
can be useless. §3 shows this is exactly where the model is brittle — and that the brittleness is
algebraic, not analytic.

---

## 2. (a) N2_r: GRH leaves it untouched where it matters and strengthens it elsewhere

### 2.1 Two reductions that narrow what has to be defended

**Proposition 1 (single-side sufficiency).** The barrier uses (N2_r) *only* with J = {i*}, a singleton
(D3 Lemma 5(2)). *Proof:* inspection of the proof of C1/C2 — the pointwise bound
max(0,|I(a)|−1) ≤ Σ_{i≥2}Y_i(a) is combinatorial, the pigeonhole picks one side i* ≥ 2, and Lemma 5 is
applied to that side alone. ∎
**Consequence (sharp, and it kills a whole class of attacks):** the barrier never assumes independence
of smoothness *across* sides. Any positive correlation between N_1(a) and N_2(a) being smooth — from
primes dividing Res(f_1,f_2), from shared root patterns, from anything GRH might say about joint
distributions — is simply irrelevant to C1/C2. Only the per-side upper bound
#{a ∈ A : N_i(a) ≠ 0 is B_i-smooth} ≤ E·ρ(u_i)·e^{C_2(u_i+1)} is load-bearing.

**Proposition 2 (box reduction).** (N2_r) restricted to the *full box* A = B(A,s,t) implies (N2_r) for
every admissible sieved subset A ⊆ B(A,s,t) of the model, after replacing e^{C_2(u+1)} by
e^{C_2(u+1)+O(t)}; and that replacement does not change Theorems C1/C2 (same constants, worse o(1)).
*Proof:* S_i depends only on (A,s,t,f_i), not on the subset, so the u_i are identical for A and B. Since
Π_j A_j = A^t (the skew exponents sum to 0) and A_j ≥ 1, |B| ≤ Π_j(2A_j+1) ≤ (3A)^t, while the model
requires |A| = E ≥ c_0(2A)^t. Hence the smooth density in A is at most (|B|/E) times the bound for B,
i.e. inflated by at most c_0^{−1}(3/2)^t = e^{O(t)}. For the second half, see Prop. 3 below with
G = O(t): the model gives t·ln(2A) ≤ e − ln c_0 with ln A → ∞, so t = o(e), and D3's Lemma 5 derives
e > ½·u ln u, whence t = o(u ln u). ∎
**Consequence:** the quantifier "however the sieved set was chosen" — which looks dangerously strong, and
which is the natural place for a GRH-flavoured adversarial choice of set to live — is *tamed by the
model's own density condition E ≥ c_0(2A)^t*. What must be defended is a single concrete analytic
statement about the **full box**: the joint smoothness density of norm-form values over a skewed box.
(Correspondingly: any sieve that is *not* a constant-fraction subset of a box — in particular lattice /
special-q sieving with index → ∞ — is **outside M_r as specified**. §3 handles that properly.)

### 2.2 How much gain would a violation need? (the absorption lemma)

**Proposition 3 (absorption).** Weaken the single-side axiom to
  #{a ∈ A : N_i(a) ≠ 0 is B_i-smooth} ≤ E·ρ(u_i)·exp(C_2(u_i+1) + G_i),  G_i ≥ 0,
where G_i is the gain of any additional mechanism. If G_{i*} = o(u_{i*}·ln u_{i*}) then Theorems C1 and
C2 hold verbatim, with the same constants (8/9)^{1/3} and (16/9)^{1/3}−ε and a worse o(1).
*Proof:* In D3 Lemma 5(2), the chain π(B) < E·ρ(u)e^{C_2(u+1)+G} becomes
e > ln π(B) + ln(1/ρ(u)) − C_2(u+1) − G ≥ ln π(B) + u(ln u − C_2 − 2 − G/u) − C_2, using
ln(1/ρ(u)) > u ln u − 2u. With G = o(u ln u) we have G/u = o(ln u), so the bracket is (1−o(1))ln u.
Every later step of Lemma 5 uses only (i) e > (½−o(1))u ln u, (ii) the two-sided bounds
ε_1 n^{1/3}(ln n)^{2/3} < β < 2.1 n^{1/3}(ln n)^{2/3}, (iii) ln u ≥ (1/3−o(1))ln n, each of which
survives the substitution of (1−o(1))ln u for ln u − C_2 − 2; the final AM-GM is unchanged. ∎

**Corollary 4 (what is absorbed).** The following all give G = O(u) or O(t) = o(u ln u) and therefore
cannot break the barrier, individually or together:
1. **Cross-side correlation** of any strength (Prop. 1: not used at all).
2. **Box-to-subset density loss** (Prop. 2): G = O(t).
3. **Bounded u-shifts.** Any mechanism that replaces u by u − v with v = O(1) gives
   G = ln(ρ(u−v)/ρ(u)) = O(v·ln u) = O(ln u). Numerically (`out/g3_grh_checks.log`, CHECK 3):
   u = 40, v = 1 ⇒ G = 5.4; v = 2 ⇒ G = 10.7, against u = 40 and u ln u = 147.6.
4. **Improved root properties / polynomial selection** (Murphy's α). This shifts the *effective* log-norm
   by O(Σ_{p≤B} ln p/p) = O(ln B) = O(β), i.e. shifts u by O(1) ⇒ case 3. *GAP: the bound
   α(F) = O(ln B) is taken from the standard heuristic accounting and is **not verified** here.*
5. **Special-q / congruence restriction** with forced modulus of log-size O(β) ⇒ u-shift ≤ 1 + o(1)
   ⇒ case 3. (The unbounded version is Prop. 5, §3.)
6. **The o(E) exceptional elements** of (N1_r), and the constants c_0, C_1, C_2, η_A.

**So: breaking the barrier inside the model requires reducing the smoothness probability's exponent from
(1+o(1))·u ln u to o(u ln u) — i.e. the norms must be smooth by an *identity*, not by a distributional
anomaly.** This is the quantitative form of R2-A §3's "smooth by construction", and it is the single
sentence that answers direction G3.

### 2.3 What GRH actually says about smooth numbers, and in which direction it pushes

* **Global counts.** The upper bound Ψ(x,y) ≤ x·ρ(u)·e^{O(u)} in the relevant range is **unconditional**
  (Canfield–Erdős–Pomerance 1983; Hildebrand–Tenenbaum 1986, Trans. AMS 297, 435–444). The barrier needs
  only this shape. GRH adds nothing because there is nothing to add.
* **Where RH *does* help: the small-y range.** Hildebrand, *Integers free of large prime factors and the
  Riemann hypothesis*, Mathematika **31** (1984) 258–271: RH implies Ψ(x,y) = x ρ(u)(1+o(1)) uniformly
  for y ≥ (log x)^{2+ε}, and (in the stated form) this uniformity is *equivalent* to RH.
  *Citation checked only against secondary sources (a Cambridge-hosted paper and Gorodetsky,
  arXiv:2211.08973, which attributes the implication to Hildebrand); **the exact statement in the 1984
  paper is unverified**.* Direction of effect: **RH widens the range in which the Dickman model used by
  (N2_r) is a theorem for integers.** It makes (N2_r) more secure, never less.
* **Smooth numbers in progressions.** Granville, *Integers, without large prime factors, in arithmetic
  progressions I*, Acta Math. **170** (1993) 255–273 (and II); Soundararajan, *The distribution of
  smooth numbers in arithmetic progressions* (arXiv:0707.0299); Harper, *On a paper of K. Soundararajan
  …*; Drappeau–Granville–Shao; Pascadi (Compositio, 2025, moduli up to x^{66/107−o(1)}). The content is
  Ψ(x,y;q,a) ≈ Ψ_q(x,y)/φ(q): smooth numbers are **equidistributed** in progressions, the only bias
  being the explicit Ψ_q correction from primes dividing q. *GAP: I could not locate a clean statement
  of the **GRH-conditional** range for Ψ(x,y;q,a); the modern results in this list are unconditional and
  the GRH version, if stated, is in Granville (1993 I/II) or Soundararajan (2008). **Unverified.***
* **Why this is the wrong shape to break (N2_r).** Equidistribution is an *upper* bound on concentration.
  An algorithm that wanted anomalously high smoothness would restrict the sieve to a residue class where
  smooth numbers cluster; GRH says no such class exists beyond the Ψ_q correction, whose size is exactly
  the "forced divisor" gain bounded in Cor. 4(5) and Prop. 5. **GRH therefore closes the only known
  analytic route to violating (N2_r).**
* **The one real use of GRH is the opposite direction.** GRH supplies *lower* bounds — enough smooth
  values, enough primes in progressions, no Siegel zeros — which is what turns a heuristic algorithm into
  a provable one. That is directions G1/G4 (constants and rigour). A lower bound on a count can never
  contradict a valid upper bound on the same count. **Hence GRH's leverage on factoring is confined to
  rigour and constants, and is structurally incapable of moving α.**
* **No-Siegel-zeros, specifically.** Removing exceptional zeros removes the single analytic phenomenon
  that could make a character-defined subset behave anomalously. Under GRH the character-sum error terms
  are square-root size, i.e. the subsets an algorithm can define by characters/congruences are exactly as
  smooth as the random model says. That is (N2_r)'s content on those sets.
* **What GRH does *not* do: prove (N2_r).** The unconditional theory of smooth *polynomial values* is
  far short of what is needed — Dartyge–Martin–Tenenbaum and Martin (J. Number Theory 2002) handle low
  degree / narrow ranges, nothing like a ρ(u)-strength upper bound for values of a general norm form at
  lattice points of a skewed box. GRH gives no leverage because the obstruction is sieve-dimensional,
  not zero-location. **(N2_r) therefore remains a heuristic with or without GRH; the barrier remains
  model-conditional. GAP, and it is the project's standing gap.**

**Answer to (a), verbatim as asked.** GRH **leaves (N2_r) untouched where the barrier uses it** (the
unconditional per-side upper bound), **makes it more secure elsewhere** (Hildebrand's range; AP
equidistribution; no Siegel zeros), and **cannot violate it**: every GRH-licensed way of choosing a
sieved set yields G = O(u) + O(t), while a violation needs G = Ω(u ln u) (Prop. 3, Cor. 4). (N1_r) is a
theorem with no analytic content (§1.1); (N3_r) is combinatorics plus π at its crudest (§1.2).

---

## 3. (b) The strongest escape I can construct — and why it is not GRH's, and not an algorithm

GRH's only handle on the *choice of sieved set* is congruence restriction. M_r as specified excludes it
(Prop. 2: E ≥ c_0(2A)^t forbids index → ∞), so I extend the model and attack there. This is the one
place where I found the repo's model genuinely brittle.

**Model M_r^Q.** As M_r, but the algorithm also picks a sublattice L ⊆ Z^t of index D = e^ℓ and
B_i-smooth integers Q_i with Q_i | N_i(a) for every a ∈ L, sieves A ⊆ B(A,s,t) ∩ L with
E ≤ c_1·|B(A,s,t)|/D, and the axioms are imposed on the **cofactors** N_i(a)/Q_i, with thresholds
Ŝ_i := S_i − ln Q_i and û_i := Ŝ_i/β_i. (Charging the cofactor is maximally generous to the adversary;
ordinary NFS special-q sieving is the case ln Q = O(β).)

**Proposition 5 (forced-divisor trade-off).** In M_r^Q, with Σ = d_1 + d_{i*} and
κ := (ln Q_1 + ln Q_{i*})/ℓ,
  Ŝ_1 + Ŝ_{i*} ≥ [Σ·e/t + (t−1)(h_1+h_{i*})] + ℓ·(Σ/t − κ) − O(Σ) − Σ·η_A.
Hence **if κ ≤ Σ/t the bracket alone remains, so Lemma 4, Lemma 5 and Theorems C1/C2 hold verbatim in
M_r^Q with the same constants.**
*Proof:* E ≤ c_1(3A)^t/D forces t·ln A ≥ e + ℓ − O(t), so ln A ≥ (e+ℓ)/t − O(1). Substituting into
S_i = d_i(ln A − η_A − C_1) + (t−1)h_i and summing over i ∈ {1,i*}:
Σ_i S_i ≥ Σ(e+ℓ)/t + (t−1)Σ_i h_i − O(Σ) − Σ η_A. Subtracting Σ_i ln Q_i = κℓ and regrouping
Σℓ/t − κℓ gives the display. The bracket is precisely the quantity Lemma 4 bounds below by
(√2 − o(1))√(en) (via h_1+h_{i*} ≥ n/Σ − ln Σ and AM-GM), and nothing else in the proof of C1 refers to
ln A. ∎

**Instances (verified numerically, CHECK 2).**
* **Scalar dilation** L = m·Z^t: ℓ = t ln m, ln Q_i = d_i ln m (Res is a form of degree d_i in a's
  coefficients), so κ = Σ/t **exactly**. Dilation is exactly neutral — a sharpness example for Prop. 5.
* **Root-congruence / special-q lattices** (impose a(m_s^{(i)}) ≡ 0 mod p_s at a root of f_i mod p_s):
  each prime costs index p_s per side and yields p_s per side, so κ = 1. The no-escape condition reads
  **t ≤ Σ**.
* **At the barrier's own optimum this holds with a growing margin.** The bracket is minimised at
  Σ* = √(t(t−1)n/e), and with e ≍ n^{1/3}(ln n)^{2/3} we get Σ*/t → ∞: numerically (CHECK 1, t = 2)
  Σ*/t = 3.4 at 1024 bits, 5.1 at 4096, 7.7 at 16384, 11.7 at 65536 bits. So for ordinary special-q the
  trade is **strictly negative** — asymptotically it costs more in norm size than it buys in forced
  smoothness, which is consistent with special-q being a practical memory/locality device with no effect
  on the L-notation exponent. *(I could not find this stated in the literature; it is derived here.)*

**The complementary regime t > Σ, and its collapse.** For t > Σ with κ = 1, Prop. 5's ℓ-term is
negative-coefficient, so the adversary takes ℓ as large as the cofactors allow and the extended model's
bound degenerates. Explicitly, with t = 3, d_1 = d_2 = 1 and h_1 + h_2 = n (the true size: the lattice
{(x,y) : y ≡ xm mod N} has determinant N, so λ_1λ_2 ≍ N), setting the cofactors to O(1) gives
ℓ = 6n + 2e, ln A' ≈ 2n, ln P ≈ 3n, i.e. forced divisor P = Π_{p≤B} p with B ≍ n and
Cost ≈ E + 2π(B) = poly(n) (CHECK 4). Formally an L[0] "algorithm". It is of course not one:

**Proposition 6 (the artefact is degenerate; t = 3, d_1 = d_2 = 1).** Write f_i = c^{(i)}x − b^{(i)} with
common root m mod N, so N_i(a) ≡ (c^{(i)})^{t−1}a(m) (mod N). If Q_1 = Q_2 = P and
N_i(a) = ±P·γ_i(a), then P cancels from the congruence and every relation is equivalent to
  γ_1(a)·(c^{(2)})² ≡ ±γ_2(a)·(c^{(1)})²  (mod N),  i.e.  γ_1 ≡ ±κ_0 γ_2 (mod N) with κ_0 fixed.
If |γ_i(a)| ≤ C for all sieved a, the pairs (γ_1,γ_2) lie in the lattice Λ = {(x,y) : x ≡ κ_0 y mod N},
det Λ = N. By Minkowski's second theorem (Hermite constant 2/√3 in dimension 2), the number of nonzero
points of Λ in [−C,C]² is O(C²/N + 1). Hence for C = poly(n) ≪ √N there are **O(1)** distinct cofactor
pairs. Therefore either (i) fewer than Σ_iπ(B_i) distinct relation vectors exist, or (ii) all relation
vectors coincide, in which case the guaranteed GF(2) dependency over an even subset S yields
(γ_1(c^{(2)})²)^{|S|} ≡ (γ_2(c^{(1)})²)^{|S|}, a power of a congruence already known from one relation,
so x ≡ ±y mod N and gcd(x−y,N) is trivial. In both cases no factorization is produced. ∎

**Reading.** The "escape" is exactly the *degenerate* form of "smooth by construction": the forced smooth
part is the **same for every sieved element**, so it contributes a fixed exponent vector, i.e. rank ≤ 1,
i.e. no usable dependency. To be useful, the structurally-smooth part must **vary with the element** —
which is precisely what x^q − x = Π_{a∈F_q}(x−a) delivers in small characteristic (every element's norm
splits, differently) and what a congruence condition cannot deliver. This matches notes/review-P2.md
F1–F3 from the other side, and it sharpens R2-A §3: *below α = 1/3 one needs norms that are smooth by
identity **and** whose smooth factorization varies across the sieved set.*

**Which axiom would such a construction violate, and the mandatory Lemma 1 check.**
* It violates **neither (N2_r) nor Lemma 1.** The forced-divisor construction does not change f_i, hence
  d_2h_1 + d_1h_2 ≥ n − d_1d_2 ln 2 (D3 Lemma 1, unconditional) holds throughout; indeed Prop. 5 *uses*
  it via h_1+h_{i*} ≥ n/Σ − ln Σ. And the cofactor smoothness obeys Dickman: nothing distributional is
  claimed.
* It attacks **(N1_r)'s accounting** (the forced part means ln|N_i(a)| ≥ S_i is true but no longer
  governs the smoothness-relevant size) and **(N3_r)'s sufficiency** (count > unknowns with rank O(1)).
* **It is not GRH's.** The construction is CRT plus lattice reduction; its refutation is Minkowski. No
  L-function, conditional or not, appears on either side. GRH neither licenses it nor is needed to
  remove a hypothesis from it.

**Model consequence (independent of GRH, for the conjC round-3 agenda).** If M_r is extended to cover
lattice/special-q sieving, (N3_r) must be replaced by a **non-degeneracy axiom** — e.g.
**(N4_r)** the relation matrix has rank ≥ Σ_iπ(B_i) − O(1) — and even (N4_r) alone does not restore the
barrier in the t > Σ regime: it only gives Ŝ_1 + Ŝ_{i*} ≳ β. What restores it is a determinant /
level-set bound of exactly the type missing from R2-A's Proposition D (how many box points can share a
norm value, or lie in a thin shell |F| ≤ X). **So the congruence-escape and the Prop.-D cusp gap are the
same missing Diophantine ingredient.** *GAP: Prop. 6 is proved only for t = 3, d_1 = d_2 = 1; the general
(t, d_i) case, and the conjectured general payment bound Σ_i ln Q_i ≤ max(1, Σ/t)·ln D, are unproved.*

---

## 4. (c) Survey: does any GRH-conditional factoring result beat L[1/3]?

**Claim: none does, and today GRH-conditional factoring results are at best *equal* to unconditional
ones.** Evidence, with status labels.

| result | complexity | hypothesis | beats 1/3? |
|---|---|---|---|
| GNFS (Buhler–Lenstra–Pomerance, LNM 1554, 1993) | L[1/3, (64/9)^{1/3}] | heuristic (smoothness) | no (α = 1/3) |
| MNFS / factory (Coppersmith, J. Cryptology 6, 1993) | L[1/3, 1.9019]; amortized L[1/3,(32/9)^{1/3}] | heuristic | no |
| SNFS (special N) | L[1/3, (32/9)^{1/3}] | heuristic | no |
| Lenstra–Pomerance (JAMS 5, 1992) | L[1/2, 1] | **none** (rigorous) | no |
| Dixon (Math. Comp. 36, 1981) | L[1/2, √2] | none | no |
| Seysen (1987) + A. K. Lenstra, class-group | L[1/2, 1] | **GRH** (imaginary quadratic) | no |
| Hafner–McCurley (1989), class group | L[1/2, √2] | **GRH** | no |
| Schnorr–Lenstra (Math. Comp. 43, 1984) | L[1/2, 1] | heuristic | no |
| Shanks class group | N^{1/5} | **GRH** → now unconditional | no (and matched) |
| Harvey (Math. Comp. 2021); Harvey–Hittmeir | N^{1/5} deterministic | **none** | no |
| Cogentic 2026 (this repo, audited twice) | L[1/3, 105] Las Vegas | none, Siegel-free; **unrefereed** | no |
| arXiv:2511.10851 (Nov 2025) | deterministic N^{1/6} | a *divisor* conjecture, **not GRH** | no (α-irrelevant) |

Notes. (i) The strongest GRH-conditional factoring results in the literature are the **class-group**
methods, and they sit at α = 1/2 — worse than GNFS's heuristic 1/3. GRH there buys *provability of
smoothness/relation counts*, i.e. rigour, exactly as predicted by §2.3. (ii) Shanks' GRH-conditional
N^{1/5} is now unconditional via the announcement, and merely **equals** Harvey's unconditional N^{1/5}:
so as of today GRH does not improve even the *deterministic* exponent (consistent with
notes/grh-impact.md and with direction G2). (iii) α < 1/3 for factoring exists only outside the model:
Shor (quantum), or with side information (Coppersmith-type partial-key attacks). (iv) Prime-field DLP is
likewise stuck at L[1/3,(64/9)^{1/3}], GRH or not.
*Status: the Seysen/A.K. Lenstra L[1/2,1]-under-GRH and Hafner–McCurley lines are cited from a secondary
source (a Leiden thesis chapter located by search) and **from memory**, not verified against the
originals; arXiv:2511.10851 is cited from a search snippet, **unverified**. The negative claim "no
published GRH-conditional factoring algorithm achieves α < 1/3" is a literature search outcome, not a
theorem; I searched and found nothing, and P2 reached the same conclusion independently
(notes/review-P2.md: "no credible heuristic L[α<1/3] for general factoring or prime-field DLP").*

### 4.1 Does GRH affect the small-characteristic DLP analogue that *does* break the barrier?

**No, in both directions.** The quasi-polynomial DLP algorithm in fixed characteristic is
**unconditional**: Kleinjung–Wesolowski, *Discrete logarithms in quasi-polynomial time in finite fields
of fixed characteristic*, J. Amer. Math. Soc. **35** (2022) 581–624 (arXiv:1906.10668), expected time
(pn)^{2log₂ n + O(1)} for all p, n. The earlier steps show where the conditionality was and that it was
never analytic: BGJT (2014) was heuristic; Granger–Kleinjung–Zumbrägel (Trans. AMS, 2018) was
conditional on the **existence of irreducible polynomials of a certain shape** — an algebraic conjecture
about F_q[x], not an L-function hypothesis. GRH is neither used nor needed anywhere in this line.

The enabler is the identity x^q − x = Π_{a∈F_q}(x−a) (P2's F1): the norms split **by identity**, with
probability ≈ 1 instead of ρ(u) — exactly the G = Ω(u ln u) violation of (N2_r) that Prop. 3 says is
required, plus a violation of (N3_r) via descent over a polynomial-size factor base. Over Z, each
enabler fails at the level of a theorem (P2's F1–F3), and no hypothesis about zeros of L-functions can
supply an algebraic identity. **GRH is thus irrelevant to the one known barrier break, and the break's
mechanism is of a kind GRH cannot provide.**

---

## 5. Numerics

`scripts/g3_grh_checks.py` → `out/g3_grh_checks.log` (pure arithmetic/optimisation; no GRH input).
CHECK 0: numerical Dickman ρ, validated against ρ(u) ≤ 1/⌊u⌋! for u = 2..12. CHECK 1: Σ*/t at the
barrier's optimum (3.44 → 11.67 over 1024 → 65536 bits, t = 2) — the margin in Prop. 5's condition
t ≤ Σ. CHECK 2: κ = Σ/t exactly for dilation lattices and κ = 1 for root-congruence lattices, over
t ∈ {2,3,4,6} and (d_1,d_2) ∈ {(1,1),(1,5),(3,4)}; the no-escape condition fails only at t > Σ.
CHECK 3: ln(ρ(u−v)/ρ(u)) against u and u ln u, confirming that bounded u-shifts give G = O(ln u) and
that G ≳ u requires v ≳ u/ln u. CHECK 4: the t = 3 artefact's consistent exponents (ln A' = 2n,
ln P = 3n, cofactor 0) and the Minkowski collapse (needs ~2n/ln n coprime pairs with |γ_1γ_2| ≤ poly(n)
in a lattice of determinant N).

## 6. Adversarial self-pass (no second opinion available: `agy` quota exhausted)

Objections I raised against my own draft, and what I did about them:
1. *"GRH is a theorem, so 'compatible with N2_r' is vacuous."* **Accepted** — restructured as §0 (R0/R1/R2)
   so that the claim being proved is the non-vacuous one.
2. *"Prop. 2's box reduction loses e^{O(t)}, and t is unbounded in Theorem C1."* **Accepted and fixed**:
   t = o(e) from the model's own E ≥ c_0(2A)^t with ln A → ∞, and e > ½u ln u from D3 Lemma 5, so
   t = o(u ln u) and Prop. 3 absorbs it. Without this, Prop. 2 would be unsound for large t.
3. *"The forced-divisor idea breaks the barrier."* **Half-accepted**: it does break the *extended* model
   M_r^Q in the regime t > Σ (Prop. 5 is silent there), and I report that as a real defect of the model
   rather than hiding it. It does not break M_r (Prop. 2) and does not yield an algorithm (Prop. 6).
4. *"Prop. 6 proves degeneracy only for one family."* **Accepted, labelled GAP.** I do not claim the
   general case.
5. *"Lemma 4 uses h_1+h_2 ≥ n/Σ − ln Σ, which is not tight for Σ = 2 (truth ≍ n)."* Correct, and
   harmless: a lower bound used as a lower bound. I used the *true* value n in the CHECK 4 artefact so as
   not to flatter my own refutation.
6. *"Maybe GRH helps by improving root properties / finding good polynomials fast."* Addressed as
   Cor. 4(4): O(1) u-shift, absorbed; GRH speeds the *search*, not the achievable shift.
7. *"The citations are soft."* Correct; every one is labelled, and the three load-bearing external facts
   (Hildebrand's RH range, Granville-type AP equidistribution, Kleinjung–Wesolowski unconditionality) are
   each marked with their verification status. Only the last is solidly confirmed (AMS listing + arXiv).

---

## CLAIMED RESULTS

Proved here, inside the stated models, with no GAP unless marked:

1. **(Prop. 1)** Theorems C1/C2 of the barrier use (N2_r) only for singleton J = {i*}. Hence the barrier
   assumes **no independence or decorrelation across sides**, and any cross-side correlation — of any
   origin, GRH-licensed or not — cannot affect it. *Proved (by inspection of D3 §3).*
2. **(Prop. 2)** (N2_r) for the full skewed box implies (N2_r) for every sieved set admissible in M_r,
   at a cost of e^{O(t)} in the slack, which does not change C1/C2. The axiom's alarming "however the
   sieved set was chosen" is therefore *equivalent* to one concrete statement about full boxes — and
   lattice/special-q sieving with index → ∞ lies **outside** M_r as specified. *Proved.*
3. **(Prop. 3, absorption)** C1/C2 survive any extra multiplicative gain exp(G) in the smoothness
   density provided G = o(u ln u). Consequently **a violation of the barrier requires the smoothness
   probability to improve from exp(−(1+o(1))u ln u) to exp(−o(u ln u))** — a structural (identity-based)
   change, not a distributional anomaly. *Proved.*
4. **(Cor. 4)** Every mechanism GRH can license is absorbed: cross-side correlation (G irrelevant),
   box-to-subset density (O(t)), bounded u-shifts from congruence/AP restriction or special-q (O(ln u)),
   improved root properties (O(ln u)), model constants. *Proved, modulo the α(F) = O(ln B) accounting
   (GAP, item 4 of Cor. 4).*
5. **Answer to (a).** Dirichlet GRH is compatible with all three axioms, and gives no escape inside M_r:
   (N1_r) is a theorem with no analytic content and is GRH-independent; (N3_r) is combinatorics plus
   π(x) at a precision where even RH's refinement is invisible; (N2_r) is *untouched* where the barrier
   uses it (the unconditional Ψ(x,y) ≤ xρ(u)e^{O(u)} shape), *strengthened* elsewhere (Hildebrand's
   RH-widened range; AP equidistribution; no Siegel zeros kills the only analytic concentration
   mechanism), and **cannot be violated by any equidistribution-type statement** by (3)+(4).
   Structural reason: **GRH supplies lower bounds on counts in structured sets; the barrier needs only an
   upper bound; and the required upper bound is already unconditional for integers.** GRH's leverage on
   factoring is confined to rigour and constants (directions G1/G4) and is incapable of moving α.
6. **Answer to (b).** No GRH-licensed violation exists. The strongest escape I could build is
   congruence/lattice sieving with a forced smooth divisor. **(Prop. 5)** it is strictly harmful whenever
   the forced part is paid at rate κ ≤ Σ/t — exact equality for dilation lattices, κ = 1 for special-q,
   and at the barrier's own optimum Σ/t → ∞ (3.4 → 11.7 over 1024 → 65536 bits). In the complementary
   regime t > Σ the extended model admits a formal poly(n) artefact, which **(Prop. 6)** is not an
   algorithm: the forced part cancels from the congruence, and Minkowski's theorem on the determinant-N
   lattice {x ≡ κ_0 y mod N} caps the usable relations at O(1), so the guaranteed dependency gives
   x ≡ ±y mod N. **D3's Lemma 1 (N | Res(f_1,f_2) ⇒ d_2h_1 + d_1h_2 ≥ n − d_1d_2 ln 2) is respected
   throughout and is in fact used in the refutation.** The construction is CRT + lattice reduction and
   its refutation is Minkowski: **GRH appears nowhere.**
7. **New model defect found (GRH-independent, for conjC round 3).** M_r does not cover lattice sieving;
   extending it requires replacing the count-only (N3_r) with a non-degeneracy axiom (N4_r), and even
   (N4_r) does not restore the barrier for t > Σ. What does is a norm-form level-set / thin-shell count —
   **the same missing Diophantine ingredient as R2-A's Proposition D cusp gap.**
8. **Answer to (c).** No published factoring algorithm conditional on GRH (or any Riemann-type
   hypothesis) reaches α < 1/3; the strongest GRH-conditional factoring results are class-group methods
   at α = 1/2 (Seysen/A. K. Lenstra L[1/2,1]; Hafner–McCurley L[1/2,√2]), and GRH's N^{1/5} class-group
   deterministic bound is now merely equal to Harvey's unconditional N^{1/5}. **GRH-conditional
   factoring is today no better than unconditional factoring at any exponent.** *(Literature-search
   outcome, not a theorem; citations partly unverified — see §4.)*
9. **Answer to (c), DLP part.** GRH is irrelevant to the small-characteristic break in both directions:
   Kleinjung–Wesolowski (JAMS 35, 2022, 581–624) is **unconditional** quasi-polynomial, and the
   hypothesis it removed (GKZ, Trans. AMS 2018) was an algebraic existence conjecture about irreducible
   polynomials, not an L-function hypothesis. The enabler x^q − x = Π(x−a) is exactly the
   G = Ω(u ln u) identity-based violation of (N2_r) that item 3 says is necessary — and no statement
   about zeros of L-functions can supply an algebraic identity.
10. **Sharpened filter for future ideas.** Below α = 1/3 in any sieve of this shape one needs
    ≥ L[1/3] elements whose norms are smooth **by identity** *and* whose smooth factorization **varies
    across the sieved set**. The second clause is new here: congruence-forced smoothness is constant
    across the set, hence rank-deficient, hence useless (Prop. 6). Small-characteristic descent has
    both clauses; Z has neither.

### GAPs (all of them)

* **G-1 (standing, project-level).** (N2_r) itself is unproved and is not proved by GRH: no ρ(u)-strength
  upper bound is known for the smoothness of norm-form values at lattice points of a skewed box. The
  barrier is model-conditional with or without GRH.
* **G-2.** (N1_r) for non-box sieved sets is an assumption (R2-A Prop. D / cusp gap); my claim that GRH
  does not improve the relevant Diophantine tools (Bean/Stewart/Thunder/determinant method) is a
  literature judgement, **unverified**.
* **G-3.** Prop. 6 covers only t = 3, d_1 = d_2 = 1. The general degeneracy statement, and the
  conjectured payment bound Σ_i ln Q_i ≤ max(1, Σ/t)·ln D for arbitrary (L, Q_i), are unproved.
* **G-4.** Cor. 4(4): the root-property accounting α(F) = O(ln B) is taken from standard practice,
  unverified.
* **G-5.** Citations: Hildebrand (Mathematika 31, 1984) verified only via secondary sources; the
  GRH-conditional range for Ψ(x,y;q,a) not located at all (only unconditional modern results found);
  Seysen/A. K. Lenstra and Hafner–McCurley complexities from a secondary source and memory;
  arXiv:2511.10851 from a search snippet. Solidly confirmed: Kleinjung–Wesolowski (AMS journal listing +
  arXiv abstract).
* **G-6.** No cross-family adversarial review (Gemini quota exhausted); §6 is a self-pass only.
* **G-7.** Dirichlet GRH itself is **claimed, Lean-formalized, not refereed**. All conclusions here are
  "GRH gives no escape", so they are unaffected if the announcement fails review.

### Literature used

Buhler–Lenstra–Pomerance, LNM 1554 (1993). Coppersmith, J. Cryptology 6 (1993) 169–180.
Canfield–Erdős–Pomerance (1983). Hildebrand, Mathematika 31 (1984) 258–271 [secondary].
Hildebrand–Tenenbaum, Trans. AMS 297 (1986) 435–444. Granville, Acta Math. 170 (1993) 255–273 I/II
[secondary]. Soundararajan, arXiv:0707.0299; Harper; Drappeau–Granville–Shao; Pascadi (Compositio 2025)
[search-level]. Gorodetsky, arXiv:2211.08973 [search-level]. Rosser–Schoenfeld, Illinois J. Math. 6
(1962) 64–94. Dixon, Math. Comp. 36 (1981). Lenstra–Pomerance, JAMS 5 (1992). Schnorr–Lenstra,
Math. Comp. 43 (1984). Seysen (1987) + A. K. Lenstra; Hafner–McCurley (1989) [secondary].
Harvey, Math. Comp. (2021); Harvey–Hittmeir. Bean, Compositio 92 (1994); Stewart, JAMS 4 (1991);
Thunder, Annals 153 (2001). Croot–Granville–Pemantle–Tetali, Annals 175 (2012).
Dartyge–Martin–Tenenbaum; Martin, J. Number Theory (2002). BGJT (2014); Granger–Kleinjung–Zumbrägel,
Trans. AMS (2018); **Kleinjung–Wesolowski, JAMS 35 (2022) 581–624** [confirmed]. arXiv:2511.10851
[snippet only]. Repo-internal: paths/R2-A-nfs-barrier/REPORT.md, runs/conjC/round_1/D3.draft.md,
notes/spotcheck-conjC-r1.md, notes/spotcheck-conjC-r2.md, notes/review-P2.md, notes/grh-impact.md.
