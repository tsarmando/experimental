# P3 — SLPs for factorials / many-root polynomials ⇒ factoring

Survey, barrier analysis and small experiments. **Nothing here proves factoring ∈ P.** SLP = straight-line program using +, −, × from 1 (plus an input x where noted); τ = minimal length. Gemini's critique (`gemini/dichotomy.txt`) is folded in below and marked [G].

## 1. Reductions (precise)

**R1, uniform exact.** Suppose a poly(log m)-time algorithm outputs a polylog(m)-length SLP for m!. Then FACTORING ∈ P. Binary-search the monotone predicate gcd(m! mod N, N) > 1; the threshold is the least prime p | N (Shub–Smale; Lipton; Cheng 2004 §1). It also works for k_m·m! whenever k_m is m-smooth ("clean").

**R2, nonuniform: a gap.** A short but non-constructible family {SLP_m} does not obviously give P/poly. Binary search needs about n adaptively chosen m out of 2^{n/2}, and poly(n) advice cannot hold them all. The polynomial version works: n advice SLPs for Q_j(x) = ∏_{i≤2^j}(x+i) evaluate every window product, which gives P/poly.

**R3, unclean multiples.** Shub–Smale's "ultimate complexity" allows any nonzero k_m. Then the reduction breaks, because k_m can contain the other prime of N. Cheng names this as the obstacle. [G] gives a trivial witness: A_m = (2^{⌈log m⌉})! is a multiple of m! that never separates two primes in the same dyadic interval.

**R4, many-root polynomials (Lipton, ANTS 1994).** φ with Ω(deg) ≈ 2^ν/log L distinct integer roots in [0, L], evaluable mod N in poly time, factors unbalanced N = pq (|p| = ν) in randomized average poly time via gcd(φ(a), N). This needs about p integer roots from a poly-size SLP, which contradicts the Shub–Smale τ-conjecture.

**Division adds nothing.** [G] The first failed modular inversion splits N exactly as the numerator at that step would, so a modular-division SLP reduces to O(s) division-free ones. Shamir's floor-division model cannot run mod N and is irrelevant here.

Generic-ring results (Aggarwal–Maurer, Jager–Schwenk) are equivalences, not lower bounds on factoring; p−1 and ECM are generic.

## 2. N-independent formulations (director's question)

"Output an SLP whose value v has 1 < gcd(v, N) < N" is circular, since the SLP can just write p in binary. The meaningful forms are N-independent.

- **S1, one integer for all N ≤ X: impossible.** Let D be the set of primes dividing S_X. Any N = pq with p, q on the same side of D fails.
- **S1′, one integer, a fraction of N.** For balanced semiprimes the success rate is 2δ(1−δ), where δ is the relative density of D among primes near √X. So D must be dense, and S_X needs ≳ √X/polylog prime factors.
  - m! with m ≈ √X is one instance. Any dense D works, so S1′ is formally weaker than τ(m!) polylog.
  - No cheaper D is known. ∏(x²+1) costs as much as m!, and torsion families have density 2^{−Ω(n)} (§4).
- **S2, a separating family.** T = poly(n) integers A_i with τ(A_i) ≤ poly(n), such that every p ≠ q < 2^{n/2} is separated by some A_i. This gives P/poly, or P if the family is uniformly constructible; prime powers are stripped first.
  - It is the natural nonuniform target. It is incomparable with the adaptive R1 rather than weaker [G]: no poly-size set of factorials separates.
  - [G] entropy bound: Σ_i H(δ_i) ≥ log₂ π(2^{n/2}), so **some A_i must itself be an S1′-type integer** (prime-divisor density in [1/poly, 1−1/poly]). Relaxing to "a set of integers" therefore does not avoid the dense-divisor requirement.
  - The converse (factoring ∈ P/poly ⇒ S2) is not known.
- **S3, random inputs.** Take f ∈ Z[x] with τ(f) ≤ poly(n) and root densities r_p. The success rate is r_p(1−r_q) + r_q(1−r_p), so r_p must stay in [1/poly, 1−1/poly]. Bounded away from 1 matters: x^{lcm}−x vanishes everywhere [G].
  - S3 contains S1′ (constant f) but is not really weaker: random points a_i turn an S3 polynomial into an S2 family [G]. Multivariate SLPs collapse to univariate ones on a random line [G].
- **Bottom line:** every variant reduces to *one poly-length SLP integer divisible by a non-negligible, non-overwhelming fraction of the primes near √N*.

## 3. Known bounds and consequences

- **Exact τ(m!):** O(√m log² m) (Strassen 1976). Cheng reports nothing better is known.
- **Ultimate τ(k·m!):** exp(c√(log m loglog m)) under a short-interval smoothness conjecture, via ECM ladders (Cheng, TCS 326, 2004).
  - An unreviewed preprint (arXiv 2610.28338, Oct 2026) claims exp(O((log m)^{2/3}(loglog m)^{1/3})) **unconditionally**, via genus-2 Jacobians and Lenstra–Pila–Pomerance. I read the abstract only.
  - Both multiples are unclean (R3).
- **Lower bounds:** trivial Ω(log m) only. Exact small values: Markström 2013 (n! for n ≤ 22).
- **Consequences:** m! ultimately hard ⇒ P_C ≠ NP_C (Shub–Smale). τ(n!) not polylog ⇒ VP⁰ ≠ VNP⁰, and τ-conjecture ⇒ VP⁰ ≠ VNP⁰ (Bürgisser). Real τ-conjecture ⇒ VP ≠ VNP (Koiran).
- **Barrier reading:** ruling out the integer route would imply major algebraic separations, so "dead" is unprovable for now. The polynomial route (R2, R4) dies under the τ-conjecture. The integer route contradicts no standard conjecture; its only known barrier is "factoring is hard".

## 4. The torsion barrier

Every known short SLP with many prime factors computes [E]P in an algebraic group and tests for the identity: p−1, p+1/Chebyshev, ECM (Cheng), genus 2 (Zhang). Such an SLP succeeds mod p iff ord(P) | E. Its length s gives E < 2^s.

**Lemma (G_m, rigorous, elementary).** Suppose Pr_a[a^E ≡ 1 (p)] ≥ 1/C. Then p−1 = (S-unit)·c with c ≤ C and S the primes of E. Mapping S-units injectively and size-non-increasingly onto smooth numbers gives #{p ≤ X} ≤ C·Ψ(X, y), where y ≈ s. For s = n^A and X = 2^{n/2}, de Bruijn's estimate Ψ(X, (log X)^A) = X^{1−1/A+o(1)} makes the succeeding fraction **2^{−n/(2A)+o(n)}**. ([G] corrected my looser 2^{−Ω(n/log n)}.)

**How far the barrier is rigorous.**
- Same proof: p+1 (1-dim tori), and per [G] also fixed CM curves.
- [G] sketch, unverified by me: ECM averaged over p, via Deuring, the Kronecker class-number bound and Brun–Titchmarsh.
- Still heuristic: fixed non-CM curves, higher-dimensional tori, Jacobians.
- Numbers (`out/pm1_barrier.txt`, C = n²): vacuous for n ≤ 256; 2^{−22.6} at n = 1024, s = n⁴; 2^{−211} at n = 2048, s = n². The barrier is asymptotic.

**Retracted from my draft** [G]:
- "Many periodic points mod p ⇒ exceptional maps" is **open** in this regime (and Lattès maps are not polynomials).
- "Random-like ⇒ s²/p" holds only for collision products; a generic f has root density about 1/p.
- "Chebotarev forces exponentially many Q-factors" is **false**: the degree is too large for effective Chebotarev, and CRT plus Eisenstein gives an irreducible f with (p+1)/2 roots for every p < 2^{n/2} (with no known short SLP).

**What survives:** a route to P needs an SLP family that is neither group torsion nor generic. [G] checked groups (Chevalley), CM/class and modular polynomials, norm forms, resultants, Lucas/Lehmer sequences and Hecke operators. Each collapses to torsion or has no known short SLP. QS, NFS and Coppersmith beat L[1/2] only by leaving the ring-SLP model (ordering, sieving, lattices).

## 5. Experiments (`scripts/`, `out/`)

1. **Exhaustive constant-free integer SLPs, length ≤ 8** (6.06M states). The minimal length for a nonzero multiple of B# equals τ(B#) for B ≤ 13: lengths 1, 3, 5, 6, 7, 8. The clean (B-smooth) multiple costs the same. At small sizes the "ultimate" relaxation gives nothing.
2. **Covering costs.** SLP length of a multiple of B# built from torsion products (`cover_cost.txt`):
   - p−1 with 6 bases needs y ≈ B/2, because of safe primes. It costs 527 at B = 100 and 194k at B = 3·10⁴, which is worse than the trivial 2B. **G_m alone can never cover.**
   - ECM (x-only ladders) covers everything: 26 curves, length about 45k at B = 3·10⁴, growing about like B^0.62. That is still above √B log²B here; asymptotically it is L_B[1/2].
3. **Exhaustive univariate SLPs of length ≤ 5 in x** (11,402 distinct polynomials), scored by Pr[split N = pq] over 10 primes in [101, 149]. Every top non-constant scorer is G_m torsion (x^4 − x^{16}, x^{12} − 1, …). The overall best is a constant (2 − 256 = −2·127). Nothing escaped the torsion/integer classes at this scale.
4. **Gems** (2^k distinct integer roots from k product gates; Borchert–McKenzie–Reinhardt), restricted to the shape x² followed by equal-sum pairings:
   - k = 3: plentiful (±1, ±4, ±7, ±8). k = 4: 33 found for s ≤ 1.5·10⁷; one verified: ±{106, 126, 141, 178, 189, 218, 227, 237}. k = 5 (degree 32, open in general): none of this shape.
   - Factoring would need k ≈ n/2 levels.

## 6. Verdict: long-shot

- **Polynomial/many-integer-root route:** dead if the τ-conjecture holds.
- **Integer route (S1′/S2, clean τ(k·m!)):** open, with no barrier except factoring itself, and no supporting construction.
  - Every known construction is torsion, capped at a 2^{−Ω(n/A)} success fraction (rigorous for 1-dim groups).
  - The best unconditional bound is subexponential (claimed).

## 7. Next steps

1. **Lead (sharpened by [G]).** Pursue the "modular dynamical τ-problem": f = g_s∘…∘g_1 with deg g_i ≤ 2, s = (log X)^A, not conjugate to power/Chebyshev maps. Show that the mean root density of f mod p over p ≤ X is X^{−Ω(1)}.
   - It covers p−1, p+1 and rho, and avoids the VP⁰ ≠ VNP⁰ barrier.
   - Upper-bound side: scale experiment 3 to compositions and search for non-exceptional chains with anomalous root density.
   - In parallel, make the torsion barrier rigorous for fixed non-CM curves and Jacobians.
2. Check arXiv 2610.28338 and whether its multiple can be made clean. If so, it gives a rigorous SLP-native subexponential method; compare it with Lenstra–Pila–Pomerance.
3. Settle whether factoring ∈ P/poly ⇒ S2. [G] thinks this is plausibly false: S2 is blind to the bits of N.

Gemini's estimate is about 1% that this route yields P. Mine is lower; I count the route as a source of barriers, not algorithms.
