# Claude spot-check — torsion round 2, draft D2 (Theorem T1): CORRECT

**Result.** Unconditional, effective: for every fixed A > 0 and every c < 1/max(A,1), the average over primes
p ∈ [X,2X] of the ECM torsion-SLP success probability is ≤ X^{-c} for X ≥ X_0(A,c), uniformly over all
exponents K ≤ 2^{(log X)^A} — i.e. over every addition chain of length ≤ (log X)^A. Default c(A) = 1/(2max(A,1)).
Holds for 7 sampling models (M1–M4*, incl. the ECM-style "uniform (a,b,x,y)" model M3), for hierarchical and
(for M1–M3) flat averaging. T3: same bound for a union of ≤ (log X)^D torsion SLPs of mixed type
(elliptic / G_m / p+1 torus) with arbitrarily coupled randomness.

**LITERATURE STATUS (added 2026-12-20, paths/lit-torsion/REPORT.md) — read this first.** Essentially all the
machinery below is classical and we claim none of it. Lemma 1 is Lenstra 1987 (*Ann. of Math.* 126) §1.5
p.655 (Deuring/Schoof); Lemma 2 is his Prop (1.8) p.656; Lemmas 1+2 combined are his Prop (1.9)(a) p.657 —
and his class-number bound is *sharper* than the explicit one here. The "simplex" smooth-number bound is
Ennola 1969 / Granville 1991, and Granville MSRI 44 (2008) eq. (1.24) is also sharper than ours; the exponent
we land on is his eq. (1.14). What was not located is the *direction*: Lenstra's (2.7) bounds ECM success from
below, not above, and Galbraith's textbook §15.3 p.331 asserts the non-polynomiality without proof. So the
honest description of T1 is: **a textbook assertion made rigorous, assembled from published lemmas.**
Not located ≠ new — a specialist could likely assemble it from Lenstra §1 + Granville (1.24).

**Why it matters.** This closes the gap P3 left open: the ECM-averaged torsion barrier was previously only a
Gemini sketch ("unverified by me"), rigorous only for G_m and 1-dim tori. Wall I is now rigorous for the
ECM/elliptic case too, averaged over curves. A fixed non-CM curve unconditionally (T2) remains open; D1 of
this round proves it under GRH (X^{-1/(81 max(A,1))}), which I have not checked.

**Steps I verified line by line.**
- Lemma 1 (Deuring count): F_p^×-action u·(a,b) = (u^4 a, u^6 b); stabiliser ≤ 6 ⇒ orbit ≥ (p−1)/6, ≤ (p−1)/2;
  classes with trace t = H(t²−4p) (Deuring, via Schoof 1987 Thm 4.6); w(D) ≤ 6 ⇒ H ≤ 6H_*. Count ≤ 3(p−1)H_*. ✓
- Lemma 2: E(F_p) ≅ Z/d1 × Z/d2, m = gcd(d1,K)gcd(d2,K) | K² and | d1d2 = n ⇒ m | gcd(n,K²). ✓
- Lemma 3: T_p = Σ_{S_p} m ≤ 3p(p−1)(√p+1)²μ_p; #Ω_p ≥ p(p−1)(p−2√p); ρ = (1+p^{-1/2})²/(1−2p^{-1/2}) < 1.0128
  at p ≥ 10^5 ⇒ Pr ≤ 3.04 μ_p (M1–M3), ≤ 10 μ_p (M4, via class-function averaging, factor 3). ✓
  Recomputed ρ myself: 1.006335/0.993675 = 1.01274. ✓
- **Ledger Lemma D1.4** (the load-bearing averaging step, from round 1; re-verified here in full):
  H_*(Δ)/p ≤ (log 8X+2)³/√X via D1.2; n ∈ (0.9X, 3X); each n lies in I_p for ≤ 6√X primes p; interchange ⇒
  constant 20/3; Gauss gcd(n,K²) = Σ_{d|gcd} φ(d) ⇒ Σ_{n≤3X} gcd ≤ 3X·#{d ∈ S_K : d ≤ 3X}; prime compression
  (θ(x) > 0.84x, Rosser–Schoenfeld) ⇒ ≤ Ψ(3X,y), y = max(2·10^5, 7s); ÷|P(X)| ≥ X/(5log 2X) ⇒ 100 ≤ 150. ✓
- Lemma D1.5 (Rankin): standard and correct. ✓
- Theorem T1 parameter choice: B = 2/(c + 1/max(A,1)) ⇒ 1/B − c = ½(1/max(A,1) − c) = η > 0 and B > max(A,1) ≥ A,
  so exp(c·y^{1/B}) = exp(O((log X)^{A/B})) with A/B < 1 is beaten by X^{-η}. ✓
- Proposition (c ≤ 1 is necessary, since P = O always succeeds with probability ≥ 1/(p+2√p+1)). ✓

**Not checked / honest limits.** Lemma D1.2 (H_* ≤ ½√|Δ|(log|Δ|+2)³) taken from the round-1 ledger without
re-derivation. D1 (GRH, fixed curve) unchecked. The remark that c = 1/A is sharp for A > 1 is flagged GAP by the
draft itself (needs smooth numbers in Hasse intervals) — correctly not claimed.

**Provenance.** Drafts and per-draft verdicts: claude-opus-5-5-high. D3 verdict: gpt-oss-120b-medium (that model
has since been dropped by agy). Gemini was quota-exhausted, so this round had no cross-family verification —
my own check above substitutes for it.
