# Routes toward FACTORING ∈ P — a survey of two research rounds

*2026-11-25. Agent-assisted exploration (Claude research agents, Gemini adversarial review via `agy`).
Nothing here is a proof. Integer factorization in polynomial time remains open.*

## 0. Summary

We explored nine lines of attack in two rounds. None leads to a polynomial-time factoring algorithm.
Every path ends at one of two recognized open problems:

- **Wall I — integer τ.** Factoring in P via short programs is equivalent (up to O(log X)) to
  constructing, in polynomial time, an integer M of polylog straight-line-program length whose
  prime divisors are dense near √X.
- **Wall II — smoothness by construction.** Any NFS-type sieve with exponent α < 1/3 needs about L[1/3]
  sieved values that are smooth *because of an algebraic identity*, not by chance. Small-characteristic
  fields have such identities; for each ingredient they use, a theorem says Z lacks it.

Three filters came out of the work. Any new idea has to pass all of them (§4).

The starting point was a set of unreviewed papers from Google's Cogentic agent (posted 2026-11-25):
rigorous Las Vegas factoring in L_N[1/3, 105], deterministic factoring in L_N[3/4], and deterministic
quadratic nonresidues in L_p[1/2]. Two audit passes found no gap at the depth we checked. These results
make known running times rigorous; they do not make factoring faster (§5).

## 1. Background

L_N[α, c] = exp(c (ln N)^α (ln ln N)^{1−α}). Polynomial time means α = 0 with c = O(1). The best known:

| | Bound | Status |
|---|---|---|
| Heuristic GNFS | L[1/3, 1.923] | heuristic |
| Rigorous Las Vegas, before Cogentic | L[1/2, 1] (Lenstra–Pomerance 1992) | proved |
| Cogentic | L[1/3, 105] Las Vegas; L[3/4] deterministic | claimed, audited by us (§5) |
| Deterministic exponential | N^{1/5}·polylog (Harvey; Harvey–Hittmeir) | proved |
| Small-char DLP (the analogue) | quasi-polynomial, now (pn)^{o(log n)} | proved / claimed |

No known complexity-theoretic barrier rules out FACTORING ∈ P. Generic-ring results (Aggarwal–Maurer,
Jager–Schwenk) are not lower bounds on factoring itself, because ECM and Pollard p−1 are generic-ring
algorithms (P4).

## 2. The paths and their verdicts

| id | Path | Verdict |
|---|---|---|
| P1, R2-C | Audit of the Cogentic papers | No gap found at audit depth; results hold only for astronomically large N; Lean not released |
| P2 | Transfer the small-char DLP collapse to Z | **Dead**: each required feature fails over Z by theorem |
| P3 | Short SLPs for m!, polynomials with many roots | **Long-shot** → Wall I |
| P4 | Group orders and invariants (φ, σ, class numbers, a_N(f)) | **Filter only** |
| P5 | Lattices (Coppersmith, Schnorr), the deterministic exponent ladder, representation methods | **Closed** |
| R2-A | Barrier theorem for NFS-type sieves | Conditional L[1/3] barrier → Wall II |
| R2-B | Factor counts of short-SLP polynomials | Polynomial route ≡ integer route → Wall I |

## 3. Findings by path

### P2 — why small-characteristic DLP collapses and Z doesn't
The descent tree is not the bottleneck: Cogentic's rigorous L[1/3] ladder already has depth
O(log log N). The bottleneck is how often each node succeeds. Small characteristic raises that rate
with three features:
1. **Additive Frobenius ("power = substitution").** (A+B)^q = A^q + B^q, and x^q has a low-height
   presentation. Over Z, a ↦ a^N is a ring endomorphism of Z/NZ only when N is prime, and in
   characteristic 0 no additive power map of degree > 1 exists.
2. **A rational fixed locus.** x^q − x = ∏(x − a) gives a polynomial-size factor base. Over Q, fixed
   points of x^k, CM, Chebyshev and Lattès maps live in fields of growing degree, and Mazur–Merel
   bounds rational torsion.
3. **A large constant field with small monodromy.** Measured in F_{p^4}: X^{p+1}+BX+B splits with
   probability ≈ p^{−3}, against 1/(p+1)! for a random polynomial. Z has no such constant field, and
   Hilbert irreducibility makes split specialisations a thin set.

Also: a relation that holds mod an unknown p but not mod N is itself a gcd factoring event, so an
"implicit Frobenius" reduces to a group-order method. We found no credible heuristic below L[1/3] for
general factoring or prime-field DLP.

### P3 + R2-B — straight-line programs (Wall I)
- A polylog SLP for m! that can be built in polynomial time gives FACTORING ∈ P: binary-search
  gcd(m! mod N, N).
- One integer cannot work for all N. One integer that works for a fraction of N needs prime divisors
  dense near √N; allowing sets of integers or random inputs doesn't escape this.
- **R2-B's reduction:** a fixed short polynomial that splits N with probability η yields an integer M,
  with τ(M) ≤ L + O(log X), that divides a balanced share ≥ η/2 of the primes near √N. So the
  polynomial route equals the integer route.
- The total count R(L) of Q-irreducible factors is off the critical path: 2^{Ω(L/log L)} ≤ R(L) ≤ 2^L,
  but x^E − 1 has many factors and still low root density.
- Known constructions all compute [E]P in an algebraic group and test for the identity. For G_m and the
  p+1 torus, the share of primes they split is provably 2^{−n/2A} at SLP length n^A.
- Exhaustive SLP searches (integers to length 8, univariate polynomials to length 7) found nothing
  better than the p−1 / cyclotomic type.
- arXiv 2610.28338 (τ(m·k!) subexponential) proves existence only; at k ≈ √N it costs L[2/3].

### P4 — invariants
Factoring is equivalent to computing any of φ, λ, σ, r_4, #E(Z/NZ) or the order of a random unit.
Class numbers and r_3 reveal factors, but only in one direction. Every factor-revealing invariant is a
sum over divisors, ideals or points. The only things computable without factoring are character values
at N via reciprocity (Jacobi), and those cannot see how N splits. Proved: computing the Frobenius that
acts as Frob_p mod p and Frob_q mod q factors N, which blocks Edixhoven–Couveignes / Schoof-style
computation of a_N(f) for composite N.

### P5 — lattice and structural methods
- **Coppersmith** needs (1/4)·log N bits of p. An experiment matched the determinant bound to within
  1 bit. Free side information gives ≈ 1 bit per prime toward p+q and none toward p mod ℓ: N^{o(1)}
  in total, so no bootstrap.
- **Schnorr 2021:** toy CVP yields relations at or below the random baseline, confirming Ducas.
- **Deterministic ladder** N^{1/2} → 1/4 → 1/3 → 2/9 → 1/5 levels off at a positive exponent. Within
  baby-step/giant-step over Lehman windows, N^{1/6} is blocked by a near-Sidon / Kővári–Sós–Turán
  counting argument (floor N^{2/11}).
- **Representation and group methods** (CFRAC, SQUFOF, class groups, ECM) are limited by L[1/2]
  smoothness.

### R2-A — a barrier for NFS-type sieves (Wall II)
Model: two rings Z[x]/(f_i) with a common root mod N, sieved polynomials in a box, and three axioms —
norm size (N1), Dickman-ρ smoothness (N2), and more relations than unknowns (N3).
- **Lemma 1 (no assumptions):** N | Res(f_1, f_2) ≠ 0 ⇒ d_2·h_1 + d_1·h_2 ≥ log N (h = log Mahler
  measure).
- **Theorems A and B (conditional on N1 and N2):** cost ≥ L[1/3, (32/9)^{1/3}] for every N, and
  ≥ L[1/3, (64/9)^{1/3} − ε] outside an exceptional set. SNFS and GNFS meet these bounds exactly.
  This is the standard NFS optimisation read as a lower bound.
- The many-ring case is only a conjecture; Coppersmith's MNFS constant 1.902 shows the two-ring
  constant doesn't carry over.
- Of the three axioms, only N2 breaks in small characteristic (structurally split norms). So going
  below 1/3 means beating Dickman ρ by algebraic identity.

## 4. Filters for new ideas
1. **Information:** cheaply produce Ω(log N) bits about p. Every surveyed method yields
   O(log N / log log N).
2. **Implicit structure:** a relation true mod p but not mod N is already a gcd event, so
   "mod-p-only structure" reduces to group orders, where known constructions are weak.
3. **Index calculus:** per-node smoothness probability, not tree depth, sets α. Below 1/3 needs
   smoothness by construction.

## 5. The Cogentic papers (two audit passes)
- **L[1/3] Las Vegas:** Lemma 3.5 (Siegel-free, via Pólya–Vinogradov on a free integer factor), the
  adaptive-conditioning argument (Lemmas 4.2–4.6, reusable for making descents rigorous), the
  Stark/Chebotarev square certification (with x_ch = 2^{K_ch}), the recursion constants, Lemma 3.6,
  Prop 2.4 and Lemma 4.3 are all sound at audit depth. Effective only for log log N ≳ 100.
- **L[3/4] deterministic:** the algebra and the Prop 9.3 → §10 full-rank argument are sound; effective
  for ln N ≳ 10^970.
- **Deterministic QNR in L[1/2]:** the novelty sits in Lemma 5.1 (positivity via a biquadratic identity;
  passed 4000/4000 brute-force trials), not in the Burgess-type Lemma 6.3. Lemmas 3.1(3) and 4.2 are
  unchecked. This looks the most likely of the claims to be correct and new.
- The Lean formalizations are not yet released. Machine-checking them is the obvious next verification.

## 6. Open questions worth a specialist's time
1. (Wall I) Is there a uniformly constructible integer with polylog SLP length and dense prime divisors
   near √X? Even a construction beating algebraic-group torsion would be new.
2. (Wall II) Is there any Z-algebra presentation in which ≥ L[1/3] small elements have norms smooth by
   algebraic identity? Cyclotomic and Aurifeuillian factorizations give constant-factor gains only.
3. Prove the many-ring version of the R2-A barrier (Conjecture C).
4. Close the gap N^{2/11} vs N^{1/5} in deterministic factoring (P5 open lemma on covering Lehman windows).

## Repository map
`PLAN.md` decisions · `STATUS.md` short status · `notes/review-*.md` director reviews ·
`paths/<id>/REPORT.md` full reports, `scripts/`, `out/`, `gemini/` critiques · `sources/` Cogentic
papers (CC-BY-4.0) · per-path history on branches `path/<id>`.
