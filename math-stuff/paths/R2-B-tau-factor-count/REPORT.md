# R2-B — Factor counts of SLP polynomials vs. factoring

SLP: +, −, × from 1 and x (constants 1 only; Zhang uses {1, 2}, an O(1) difference). τ(f) is the minimal length. n_f(p) = #{a ∈ F_p : f(a) ≡ 0}, and n_f(p) = p if p divides every coefficient. **Nothing here moves factoring toward P.** The outcome is a re-targeting, sharpened by Gemini's critique (§6).

## 1. The precise target

**Setup.**
- N = pq is balanced, X ≈ √N, and P_X is the set of primes in [X, 2X].
- ρ_p = n_f(p)/p and D_f(X) = E_{p∈P_X} ρ_p.
- The algorithm takes random a mod N and outputs gcd(f(a), N). Averaged over p ≠ q in P_X, it succeeds with probability exactly **2D(1−D) + O(log X/X)**.

**Average-case vs worst-case.** The average-case target is D_f(X) ∈ [1/polylog, 1 − 1/polylog]. Worst case (every N) needs ρ_p ∈ [δ, 1−δ] for most p.

**Lemma A (polynomial ⇒ integer; corrected per Gemini).** Let τ(f) ≤ L, f be N-independent, and let the method succeed with average probability η.
1. For a uniform in [0, X³), a mod pq is within 4/X of uniform, so E_a[Pr_{p≠q}(gcd(f(a), pq) ∈ {p, q})] ≥ η − 4/X.
2. Integer roots a contribute 0 to this average, since there gcd = pq. So no τ-caveat is needed.
3. Hence some a* gives **M = f(a*) ≠ 0 with τ(M) ≤ L + O(log X) and α_M(1−α_M) ≥ η/2 − O(1/X)**, where α_M is the fraction of P_X dividing M.
4. Sampling O(η⁻¹ log X) values a_i and union-bounding over pairs gives a *separating family* of short integers (P3's S2).

Conversely, constants are polynomials.

So the single-SLP random-evaluation route is equivalent, up to an additive O(log X) in length, to the two-sided integer target

> **W_split(L, X) = max{ α_M(1−α_M) : M ≠ 0, τ(M) ≤ L }**, needed ≥ 1/polylog at L = polylog X.

The family version is needed for worst-case N. This is P3's S1′/S2. My first draft used the one-sided W(L, X) = max #{p ∈ P_X : p | M}, which is wrong: m·(2X)! maximises it and factors nothing.

**Scope.** Lemma A covers N-independent f evaluated at random points. Adaptive binary search over a family (k ↦ k!, ∏_{i≤k}(x+i)) is P3's R1/R2. Each query there is also a gcd with a short integer, but clean multiples matter.

## 2. Chebotarev averaging: what holds and what fails

**What is rigorous.** For fixed f, the average of n_f(p) over p ≤ Y tends to r(f), the number of distinct Q-irreducible factors. Use Landau's prime ideal theorem in each K_i = Q[x]/(g_i), of degree deg g_i. One does not need the Galois closure; my draft's "(2^L)!" was an error caught by Gemini.

**Why it fails in the relevant range.** Under GRH the total error is ≪ Y^{1/2}·Σ_i log(|Δ_{K_i}|·Y^{deg g_i}), up to about Y^{1/2}·4^L. That is vacuous once 2^L ≳ √X, which is the regime of interest (L = polylog X).

**Large r is not sufficient.** f = x^E − 1, E = lcm(1..B), B = (log X)^A, A > 1: r = d(E) = 2^{Θ(L/log L)} but n_f(p) = gcd(E, p−1), so D_f(X) ≤ X^{−1/A+o(1)} unconditionally (Brun–Titchmarsh + de Bruijn; the matching lower bound is an open shifted-prime smoothness question). Data (`out/r2b_cyclotomic.txt`): B = 128 gives r = 2^{36.5} yet D = 0.025 at X = 10⁷; for E = 720720 the mean n_f(p) reaches r = 240 only at Y ≳ E.

**Large r is not necessary.** Content suffices (f = M or M·x, r ≤ 1; non-amplifiable since ρ_p ∈ {0,1}). For primitive f, CRT + Eisenstein gives irreducible f with ρ_p ≈ 1/2 on P_X, but with no known short SLP.

**The right polynomial-side quantity.** It is not r(f) but **r_X(f)**: the number of irreducible factors with "Chebotarev horizon" ≤ X, i.e. degree and discriminant small enough that their roots equidistribute over P_X (for Φ_d: d ≲ X).
- r_X(f) ≳ X/polylog is (heuristically, under GRH for small degree) sufficient. Example (Gemini): ∏_{i≤X/4}(x² − a_i) with polylog τ would give D ≈ 1/4 on average with Z(f) = 0.
- So low-degree factor counts **are** on the polynomial side of the path. Unrestricted R(L) is not.

**Bürgisser's L-conjecture caps r_X.** Statement: N_d(f) ≤ (L+d)^c, where N_d counts factors of degree ≤ d. It forces the needed X/polylog factors to have degree ≳ X^{1/c}. That is still compatible with horizon ≤ X if c ≥ 2, so it does not kill the route. It does rule out every bounded-degree version, including d = 2.

## 3. Known bounds on R(L) and Z(L)

**Trivial.** Z(L) ≤ R(L) ≤ 2^L.

**Lower bound on R(L).** x^E − 1 with E primorial/lcm gives **R(L) ≥ 2^{(1+o(1)) L ln2/ln L}** (Wigert). Products, base changes, Φ_d ∘ (x^E − 1), Chebyshev T_E − 1, division polynomials (CM: more orbits per prime but costlier per bit; non-CM: Serre) and iterates (Odoni/Jones/Pink: poly(k) factors) do not beat it. Gemini's heuristic: every known construction is [m] on a commutative algebraic group, and each new prime of m multiplies r by O(1) at cost Ω(log p_i). **Whether R(L) ≥ 2^{Ω(L)} is open**; even if true it would not give factoring (§2).

**Upper bounds on R(L).**
- Conditional: the L-conjecture gives **R(L) ≤ 2^{(1−1/(c+1))L+o(L)}**, by splitting factors at degree 2^{L/(c+1)}. The statement was checked against Bürgisser, ECCC TR06-113.
- Cheng: the L-conjecture implies uniform torsion bounds for elliptic curves, so it is deep.
- Unconditional: nothing below 2^L·O(1). Gemini sketches R(L) ≤ 2^{L−3} + O(1) and Z(L) ≤ Z_ℝ(L) ≤ 2^{L−Ω(√L)} (degree ≤ 2^{L−a} with a addition gates, plus Risler's 2^{O(a²)} real-root bound). I have not verified either.

**Literature** (per Gemini, unread by me): Kaltofen's factor-SLP bounds are poly(deg), vacuous at 2^L; lacunary factor bounds (Lenstra; Filaseta–Granville–Schinzel) do not extend to SLPs; Rojas: p-adic root bounds exp(O(s log s)); Phillipson–Rojas adelic τ-conjecture (could not fetch).

## 4. Experiments

**Setup.** `scripts/r2b_slp_factors.py`, outputs in `out/r2b_slp_L{4..7}.txt`. Every SLP up to length 7 was enumerated, with exact factoring (python-flint). That is 1,092,330 distinct polynomials at exact length 7, tested on 20 primes in [1009, 1297].

| length | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| max r | 1 | 2 | 3 | 5 | 7 | 9 | 13 |
| max Z | 1 | 2 | 3 | 3 | 4 | 5 | 5 |

**Findings.**
- Every max-r polynomial is a cyclotomic binomial. At length 7 it is x⁴(x⁶⁰ − 1), with r = 1 + d(60) = 13.
- Max-Z polynomials are gem-type, e.g. x(x² − (2 − x²)²).
- Mean n_f(p) ≈ r in every r-class (r = 1: 0.99; r = 9: 9.0; r = 13: 12.7), as expected at these tiny degrees.
- **Content beats factor count.** The highest-density nonconstant polynomial at length 7 is **x·(3 − 3¹⁶)** (r = 1, D = 0.051). The r = 13 champion reaches only D = 0.012. The best constant at length 6 already gets 0.05.

## 5. arXiv 2610.28338 (Liang Zhang, sole author on the PDF, v2 22 Oct 2026)

I read the PDF in `sources/arxiv_2610.28338/` as untrusted data. Gemini's "Zhang–Xuan" attribution does not match the PDF.

**Exact claim (Thm 1.2).** There is an absolute constant C such that every k ≥ 2 has some m > 0 with τ(m·k!) ≤ exp(C[log 16k²]^{2/3}[log log 16k²]^{1/3}).

**Method.** LPP genus-2 smooth-order theorems → division-free Cantor-arithmetic circuits (failed divisions recorded as prime divisors, Lemma 3.2) → union bound over ≈ log k/δ samples covering all primes ≤ k → ×p₀! and log₂ k squarings.

**Caveats.**
- The result is existence only: no algorithm is given for finding the samples.
- **m is not clean.** The outputs are divisible by any prime, of any size, where the Jacobian order is smooth. So binary search on k cannot separate p from q.

**Bearing on factoring: none new.**
- At k ≈ √N the length is L_N[2/3].
- That is LPP's rigorous hyperelliptic factoring exponent, recast as a τ bound, and it is worse than the rigorous L[1/2] methods.
- The outline looks sound. I did not audit the §6 constants.

## 6. Gemini critique (`gemini/r2b_critique.txt`), weighed

**Accepted.** (1) One-sided W is wrong; the target is two-sided and family-valued (§1). (2) Average the factoring event, which removes my integer-root caveat; my "Lipton-style" aside was false (∏_{j<X²}(x − j) vanishes mod every N). (3) Chebotarev needs only Landau per factor, not the Galois closure. (4) The x^E − 1 bound is an unconditional upper bound; the matching asymptotic is open; A > 1 needed. (5) Low-degree factor counts N_d **are** on the path, so "the factor-count τ question is off the critical path" was an overclaim; only unrestricted R(L) is off it.

**Rejected.**
- The co-author attribution.
- The claim that Pólya–Vinogradov gives (1/2 + o(1)) QRs among an *arbitrary* set {a_i} for every p. That holds only on average over p, which is what D needs.

**Partly accepted.** "Polynomial structure is the only known engine for producing such integers" is true. It does not contradict Lemma A, which is an equivalence of targets, not of search strategies.

## 7. Verdict and next steps

**Verdict.** Unrestricted R(L) is off the critical path: 2^{Ω(L/log L)} ≤ R(L) ≤ 2^L (≤ 2^{(1−ε)L} under the L-conjecture), and large r(f) is neither necessary nor sufficient for root density at p ≈ √N. What matters on the polynomial side is **r_X(f)** (factors with Chebotarev horizon ≤ X, needed ≳ X/polylog at polylog length); the L-conjecture forces them to degree ≥ X^{1/c}, constraining but not killing the route. By Lemma A, everything is equivalent to short integers with balanced prime-divisor density near X (W_split / separating families).

**Next steps.** (1) Merge the polynomial thread into W_split/S2. (2) State and test an r_X version of the L-conjecture: N_{d,Δ}(f) (factors of degree ≤ d, |Δ| ≤ Δ) ≤ (L + log Δ)^c? If true, it closes the polynomial route. (3) Make the torsion barrier rigorous for genus-2 Jacobians, which would cover Zhang. (4) Optional: decide whether R(L) ≥ 2^{Ω(L)}.
