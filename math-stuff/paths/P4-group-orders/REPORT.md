# P4 — Group orders, arithmetic invariants, barriers (round 1)

Status: survey + three small verified lemmas/experiments. No route to P found. Scripts in
`scripts/`, outputs in `outputs/`, Gemini critique in `gemini/hecke_gl2_barrier.txt`.

## (a) Reductions to factoring

"⇔" = poly-equivalent; "⇒F" = invariant gives factoring, converse unknown/false; R = randomized.

| Invariant | Relation | Source / note |
|---|---|---|
| φ(N), λ(N), any multiple of λ(N) | ⇔ (R unconditional; deterministic under ERH) | Miller 1976; N=pq: p+q = N−φ+1 |
| order of a random unit | ⇔ (R) | classical half of Shor; even order ⇒ gcd(a^{r/2}±1,N) |
| σ(N) | ⇔ (R) | Bach–Miller–Shallit 1986 |
| r_4(N) = 8σ(N) (N odd) | ⇔ | via σ |
| #E(Z/NZ), random E | ⇔ (R) | Kunihiro–Koyama 1998 |
| a_N(f), a_{N²}(f), f eigenform, wt k≥2, N=pq squarefree | ⇒F (det.), converse trivial | **this work** (likely folklore): u+v = a_N²+N^{k−1}−a_{N²}, uv = a_N²N^{k−1}, u = a_p²q^{k−1}; fails only if p∣a_p **and** q∣a_q. Verified: Δ (35/41 semiprimes with N²<2·10⁴; all 6 failures have p,q∈{2,3,5,7}, the non-ordinary primes of Δ) and y²=x³+x+1 (60/60). ω(N)=3 with a_{N^3}: 29/30. Gemini (correct): for ω≤4–5 the equations stay (nearly) linear; for ω≥6 they become norm equations of growing degree — **general N open** |
| τ(N) (Ramanujan) | ⇒F for semiprimes | special case of the row above |
| h(−4N) (or exponent of Cl(−4N)) | ⇒F (R), **not** ⇐ | random forms → 2-power part → ambiguous form → factor (Shanks, Schnorr–Lenstra; rigorous R-time ideas in Lenstra–Pomerance 1992). Knowing N's factors does **not** give h in poly time (hard even for prime N) |
| r_3(N) ∝ H(4N) | ⇒F (R) | via class number |
| σ(N) mod 3 (N=pq≡1 mod 3) | ⇒ decides whether −3 is a QR mod p | Gemini: σ≡1 iff p≡q≡1 (mod 3), else 0. One "bit" of a GL2 coefficient already decides a residuosity question with Jacobi symbol 1 |
| σ(N) mod 2, τ(N) mod 2 | poly-time, no info | odd iff N (odd) square / twice a square |
| Jacobi (x/N) | poly-time (reciprocity) | gives only the product of Legendre symbols |
| Legendre (x/p) for Jacobi-1 x (QR problem) | ⇐ factoring; ⇒F unknown | |
| r_2(N) (count) | ⇐ factoring; ⇒F unknown | counts split primes; *two explicit representations* do factor |
| μ(N), squarefree-ness, d(N), ω(N) | ⇐ factoring; ⇒F unknown | d(N) cluster: Shallit–Shamir 1985 |

Pattern: every invariant that factors is an *aggregate over divisors / ideals / points* (Dirichlet
convolution of two characters, Hecke eigenvalue of a non-abelian form, class number, group order).
Every invariant computable without factoring is a *pointwise* GL1 quantity (character value at N, made
computable by reciprocity), which is completely multiplicative and hence blind to how N splits.
Gemini's correction, accepted: "GL1 = easy" is false for aggregates (h(−D) is a GL1 L-value and is hard);
the accurate line is pointwise-symbol vs. aggregate.

## (b) Per-invariant obstruction to a direct poly-time computation

1. **σ, φ, λ via analytic/periodic expansions.** Ramanujan: σ(N)/N = ζ(2)Σ_q c_q(N)/q², each c_q(N)
   computable from gcd(q,N) alone. But exactly
   Σ_{q≤Q} c_q(N)/q² = Σ_{d∣N, d≤Q} d^{−1} Σ_{m≤Q/d} μ(m)/m²,
   so a divisor d is invisible until Q ≥ d. Verified (`outputs/ramanujan.txt`): truncations for
   101·103, 101·107, 103·109, 997·1009 are *identical rationals* for Q ≤ 100. Any expansion in functions of
   N mod small moduli is trial division in disguise.
2. **h(−4N) via L(1,χ).** Every term χ_{−4N}(n) is a Jacobi symbol, computable — the obstruction is
   purely the analytic conductor ≈4N: approximate functional equations need ≍√N terms; the truncated
   Euler product, even under GRH, needs x ≳ N^{1+ε} for absolute error <½ in h≈√N. Best: Hafner–McCurley
   L[1/2] (GRH).
3. **a_N(f), composite N (the modular-forms route).**
   - *Galois/Frobenius (Edixhoven–Couveignes, Schoof):* these evaluate ρ_ℓ(Frob_p); for N=pq,
     a_N mod ℓ = tr ρ(Frob_p)·tr ρ(Frob_q), a product of traces, not the trace of any group element.
     Over Z/NZ the needed object is the *componentwise Frobenius* F (= Frob_p mod p, Frob_q mod q).
     **Lemma (easy, proved):** computing F on (Z/NZ)[x]/(x²−d) factors N: choose d with (d/N)=−1 (Jacobi,
     computable); then F(x) = x on one component and −x on the other, so gcd(F(x)−x, N) is a proper factor.
     x ↦ x^N is not F (on the F_p side it is (Frob_p x)^q, not a ring map relevant to E[ℓ]); [N] on
     E[ℓ] only sees det ρ = N mod ℓ. So every Frobenius-based method needs F, which is factoring.
   - *Trace formula:* Eichler–Selberg/Kronecker–Hurwitz verified exactly for N≤150
     (`outputs/trace_formula.txt`): needs ≈4√N Hurwitz numbers H(4N−t²) (each ⇒F for its own discriminant)
     **and** a boundary term Σ_{d∣N} min(d,N/d)^{k−1} that is explicitly a divisor sum. Triply circular.
   - *Modular symbols:* T_N needs σ(N) cosets or Heilbronn matrices, Θ(N log N).
   - *Coefficient extraction from values:* Ω(N) samples (aliasing); Petersson/Kloosterman series
     oscillate until c ≍ √N. Holomorphic cusp forms have no Rademacher principal part.
   Conclusion: a_N(f) for non-CM f of weight ≥2 is a *target* equivalent to factoring (semiprimes), not a
   shortcut. No non-multiplicative route is known or suggested by any of these mechanisms.

## (c) Barriers — what they actually say

- **Generic ring model (Aggarwal–Maurer 2009, Jager–Schwenk 2009/2012).** N is public; inputs are opaque
  handles; algorithm uses ring operations and equality tests (zero-divisor detection gives gcds). They
  prove: a generic RSA-breaker (resp. Jacobi-computer) yields a factoring algorithm. They give **no lower
  bound for factoring**, and cannot: Pollard p−1, Williams p+1 and ECM *are* generic ring algorithms.
  I initially drew "poly algorithms must use the integer representation" from them; Gemini correctly
  flagged this as a non-sequitur. What is true: a generic-ring factoring algorithm is (essentially) a
  uniformly constructible straight-line program over Z with constants whose value mod N has a nontrivial
  gcd — i.e. the P3 question. So these results relocate, not block, the problem.
- **Generic group model (Shoup 1997, Maurer 2005; Babai–Szemerédi; Damgård–Koprowski 2002 for roots in
  groups of unknown order).** Exclude algorithms that touch (Z/NZ)^*, Cl(−4N) or E(Z/NZ) only through the
  group law: order-finding / root extraction needs exponential(log N) operations. Any poly algorithm via
  group orders must therefore use representation-specific structure (smoothness of lifts, the ring/
  coordinate structure as ECM does, reduction theory of forms, archimedean size). Index-calculus does this
  and stalls at L[1/2]/L[1/3].
- **Complexity-class facts.** Factoring (decision) ∈ NP∩coNP (indeed UP∩coUP, via AKS/Pratt), so not
  NP-hard unless NP=coNP; ∈ BQP (Shor); search version in PPP and PPA under randomized reductions
  (Jeřábek 2016). Relativization/natural proofs constrain *lower-bound* proofs (and natural proofs
  presuppose hardness of factoring-based PRFs); **no known meta-theorem rules out factoring ∈ P**.
  The evidence against it is empirical only.

## Verdict

P4 is a barrier/diagnostic path, not an algorithm source. Every invariant that encodes the
factorization is an aggregate whose known evaluation methods scale with the conductor (N^{c}) or need
divisors/Frobenius-at-each-prime; the only factorization-free arithmetic primitive in sight (reciprocity)
yields completely multiplicative, split-blind quantities. Recommend: prune as a direct route; keep the
reduction table and the two lemmas (Hecke-eigenvalue factoring; componentwise-Frobenius ⇒ factoring) as
filters for candidate ideas in other paths — any proposed algorithm that "computes σ / a_N / #E / h for
composite N" is just a factoring algorithm and must say which non-generic, non-Frobenius structure it uses.

## Single best lead (hand to P3)

The generic-ring results are not barriers: generic-ring factoring in poly time is equivalent to a
uniform short-SLP statement. **Open lemma:** *Is there a deterministic poly(log N)-time procedure that,
given N, outputs a straight-line program of length polylog(N) (ring ops on 1, plus constants of
polylog bits) whose value v satisfies 1 < gcd(v,N) < N for every composite non-prime-power N?*
This is weaker than "n! has short SLPs" (only one N-dependent witness is needed; ECM is a randomized
L_p[1/2] instance) and is not known to contradict the τ-conjecture. Secondary open question (barrier
side): is σ(N) mod 3 — equivalently, residuosity of −3 modulo N=pq — poly-equivalent to factoring? A yes
would show that even one bit of a GL2 Fourier coefficient is factoring-hard.
