# P5 — Lattice & structural methods: report (round 1)

(Report text from the P5 agent's final reply; saved to the branch by the director with the user's
approval. The harness had blocked the agent's own write.)

**Verdict:** none of these sub-directions gives a credible route to polynomial-time factoring. Each is
limited by one quantity — information needed about p, smoothness frequency, or search-space size — that
stays exponential or L[1/2] under every known variant. The surviving open question concerns the exponent
of exponential-time deterministic factoring, not P.

## 1. Method → bottleneck → best bound → why not poly

| Method | Bottleneck | Best known | Why not poly |
|---|---|---|---|
| Coppersmith / Howgrave-Graham (p ≥ N^{1/2}) | (1/4)·log₂N bits of p (high bits, or p mod s, s > N^{1/4}; CHN 2008) | Poly given hint; N^{1/4}·poly to enumerate | X < N^{β²} tight for generic unknown-divisor problem; multivariate worse (Herrmann–May 2 blocks: N^{0.207}, heuristic). Hint as hard as p (CRT over O(log N) primes). |
| Schnorr 2021 (CVP on prime lattice for smooth u − vN) | Smoothness of \|u − vN\| | No rigorous bound; heuristically ≤ random | Lattice finds short, not smooth, vectors; \|u − vN\| grows with N (Ducas: 353/65/0 relations per 1000 trials at n = 47). |
| Pollard–Strassen | Trial-division range N^{1/2}, square-rooted | N^{1/4}·polylog | √ of exponential is exponential |
| Lehman | Candidates for aq + bp: N^{1/2}/r^{1/2} + r | N^{1/3} | Candidate-space size |
| Hittmeir 2018 (α^{p+q} ≡ α^{N+1}) | BSGS over p + q | N^{1/4}·e^{−c log N/log log N} | Residue constraints save ≈ 1 bit/prime (E2) |
| Hittmeir 2/9 → Harvey 1/5 → Harvey–Hittmeir | BSGS over Lehman windows; cost ≈ m + r log r + N^{1/2} log r/(r^{1/2} m) | N^{1/5}·log^{16/5}N/(log log N)^{3/5} | Each window needs its own giant step ⇒ r log r floor. Order-finding precondition removed (Harvey–Hittmeir 2026, arXiv 2601.11131); windows are the only barrier left. |
| SQUFOF / class groups (Shanks; Schnorr–Lenstra; Lenstra–Pomerance) | Smoothness of h(−kN) / group orders | Rigorous expected L[1/2, 1+o(1)] | Orders ~N^{1/2} smooth w.p. L[1/2]; generic-group bounds |
| CFRAC / quadratic forms / Euler two-squares | Smoothness of Q_n < 2√N; Euler needs a 2nd representation | L[1/2, √2] heuristic | L[1/2] smoothness; 2nd representation ⇔ factoring |
| ECM | Smoothness of #E(F_p) ≈ p | L_p[1/2, √2] heuristic | Same wall, in p |

Patterns: smoothness methods sit at L[1/2] (only NFS reaches L[1/3]); lattice reduction searches among
smooth numbers but doesn't make them commoner. Deterministic structural methods take (part of) a square
root of an exponential candidate space.

## 2. Deterministic ladder and its limit

- Trial division → Pollard–Strassen (N^{1/2} → N^{1/4}): square root via product trees.
- Lehman (N^{1/3}): if p ≥ (N/r)^{1/2}, ∃ a, b with ab ≤ r and 0 ≤ aq + bp − √(4abN) < N^{1/2}/(4r√(ab)).
- Hittmeir 2/9, Harvey 1/5: add α^{aq+bp} ≡ α^{aN+b} (mod p); one BSGS over all windows; collisions mod
  unknown p via polynomial evaluation at baby steps + gcd with N.
- General identity: α^{P(p,q)} ≡ α^{P(1,N)} (mod p) for integer polynomials P.
- Harvey's open question: full square root over r = N^{1/3} would give N^{1/6}.
- Obstruction (Gemini argument, checked numerically in E5): b = 1 slice c_{a,1}, a ∈ [r/2, r], r = N^{1/3},
  has O(r) nontrivial additive quadruples (none for r ≤ c·N^{1/3}). Kővári–Sós–Turán ⇒ any difference
  cover G − B needs max(|G|,|B|) ≥ r^{2/3} = N^{2/9}; optimising r gives a floor N^{2/11} for this
  approach. Random-like sets need ≈ r ⇒ the r log r floor pinning Harvey at N^{1/5}.
- **The ladder converges to a positive exponent; it does not iterate toward poly.**

## 3. Experiments (scripts/, results/)

- **E1 Coppersmith threshold** (256-bit N, fpylll): unknown low bits recovered at dims 4/6/8/12/16/20:
  42/50/54/58/58/60 vs determinant prediction 42.7/51.2/54.9/58.2/59.7/60.6; asymptote 64 = log₂N/4.
- **E2 Free information:** only free constraint is (p+q)² − 4N square mod ℓ: ≈ 1 bit/prime toward p+q,
  0 bits toward p mod ℓ. Reaching s ≥ N^{1/4}: 25.8/128 bits at 512-bit N, 74.6/512 at 2048-bit.
  ω(s) ≈ log N/log log N bits ⇒ N^{o(1)} saving (= Hittmeir 2018's gain).
- **E3 Toy Schnorr** (BKZ-20 + exact CVP, n = 20/30, 200 trials/setting): 0–8 relations at 32 bits,
  0–3 at 40, 0–2 at 48–64; n+1 never reached. Hits ≤ random baseline (e.g. 14 vs 16.5 expected).
  Mean log₂|u − vN| grew 22 → 80+ bits.
- **E4 Lehman windows** (40–60-bit N; r = N^{1/5}, N^{1/4}, N^{1/3}): lemma always found (a, b).
  Min gap ≈ √(N/r), always ≫ √|D|; giant steps can never be shared with interval baby steps.
- **E5 Sidon check, b = 1 slice:** quadruples at r = N^{1/3}/4: 0 (30, 36, 42-bit N); at r = N^{1/3}:
  23/73/283 (|T| = 389/1585/5991); at r = 4N^{1/3}: ≈ 5.7·|T|.

## 4. Gemini critique (gemini/lehman_sqrt_lemma.txt)

Accepted: min-gap claim corrected; free residue bit applies to p+q only; extra log r in Harvey's cost;
gcd = N edge case (handled by product-tree descent); Sidon/counting obstruction to N^{1/6} (verified E5).
Not verified / not relied on: Coppersmith–Fermat hybrid optimum exponent 1/5; claimed late-2026
"ETH refutation" / "subexponential deterministic factoring" Lean preprints (possibly hallucinated);
"Stănică 2026" refinement.

## 5. Verdicts

- (a) Coppersmith: PRUNE as route to P; keep as "last (1/4)·log N bits" finisher.
- (b) Schnorr: PRUNE.
- (c) Deterministic line: PRUNE for P (narrow exponent problem; N^{1/6} blocked within BSGS-over-Lehman).
- (d) Representation / group-order: PRUNE (L[1/2] smoothness, generic-group bounds, or ⇔ factoring).

## 6. Best lead (low prior, not P)

Open lemma: for r ∈ [N^{1/5}, N^{1/3}], are there efficiently computable B, G with |B|, |G| = o(r)
(up to N^{o(1)}) such that G − B covers every Lehman window [c_{a,b} − L_{ab}, c_{a,b}],
c_{a,b} ≈ (√(aN) − √b)²? Yes ⇒ deterministic exponent in [2/11, 1/5). Evidence against: near-Sidon
slices (E5); random-like sets need ≈ r.

Any route to P elsewhere must cheaply produce Ω(log N) bits of p; every method here gets O(log N/log log N).

Sources: Harvey 2021 (arXiv 2010.05450); Harvey–Hittmeir (arXiv 2105.11105); Harvey–Hittmeir 2026
(arXiv 2601.11131); Hittmeir (arXiv 2006.16729); Ducas slides 2021
(projects.cwi.nl/crypto/risc_materials/2021_05_20_ducas_slides.pdf).
