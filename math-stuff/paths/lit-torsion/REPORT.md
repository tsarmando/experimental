# Literature orientation for the averaged ECM torsion barrier (Target T1)

**Purpose.** This is a *literature orientation* check, not a novelty defence. The torsion-run notes
(`notes/spotcheck-torsion-r2.md`, `notes/spotcheck-torsion-r3.md`, `runs/torsion/round_2/D2.draft.md`,
`runs/torsion/round_3/D3.draft.md`, `paths/P3-slp-factorial/REPORT.md` §4) make no novelty claim. The job here
is to tell a future reader which pieces are already in print, and where to read them. **Most of the machinery
is classical and that is a good outcome** — it means the write-up is standing on checked ground.

**Method and honesty rules.** Every citation below was read in a primary source (journal PDF, arXiv PDF, or
the author's own copy) with the text extracted and quoted, *except* where explicitly marked "via secondary
source". Claims I could not verify are marked NOT FOUND with the search terms that failed. Nothing here is
cited from memory.

---

## 1. Summary table

| # | Claim / ingredient in the notes | Status | Citation |
|---|---|---|---|
| 1a | Deuring's count: weighted # of `F_p`-isomorphism classes with `#E(F_p) = p+1-t` equals the Kronecker class number `H(t^2-4p)` | **KNOWN** (and already cited correctly in the drafts) | Lenstra 1987, *Ann. of Math.* **126**, §(1.5), p. 655 ("a formula that is basically due to Deuring [9]"); Deuring 1941; Schoof 1987, *J. Combin. Theory Ser. A* **46**, Thm. 4.6 |
| 1b | Explicit upper bound on the Kronecker class number, `H(Δ) ≪ √|Δ| · log|Δ| · (log log|Δ|)^2` | **KNOWN, and the literature version is *sharper* than the notes' Lemma D1.2** (`½√|Δ|(log|Δ|+2)^3`) | Lenstra 1987, Proposition **(1.8)**, p. 656 (effectively computable constants `c_2, c_3`) |
| 1c | Upper bound on the weighted number of curves whose order lies in a set `S ⊆` Hasse interval: `≤ c_4 · #S · √p · (log p)(log log p)^2` | **KNOWN** — this is exactly the notes' Lemma 1 + Lemma 2 combination, unweighted | Lenstra 1987, Proposition **(1.9)(a)**, p. 657. Restated as "well known" in Farashahi–Shparlinski, arXiv:1003.3000, §5.1: `I(p;N) ≪ p^{1/2} log p (log log p)^2 … see [6, Proposition 1.9]` |
| 2 | ECM's per-curve success probability, in the *random triple* `(a,x,y) ∈ (Z/nZ)^3` model (the notes' model M3) | **KNOWN as a LOWER bound only.** Lenstra proves `N/n^3 ≥ c_11 (u-2)/(log p · (2⌊√p⌋+1))`, i.e. the success probability is *not much less than* the smoothness density. He proves no matching upper bound. | Lenstra 1987, Proposition **(2.7)**, pp. 667–668, and Corollary **(2.8)**, p. 669 |
| 3 | ECM's *runtime* analysis rests on an unproved smoothness hypothesis that "does not refer to elliptic curves" | **KNOWN, stated by Lenstra himself** | Lenstra 1987, p. 651 (introduction) and **Conjecture (2.10)**, p. 670 (invoking Canfield–Erdős–Pomerance for the generic-integer case) |
| 4 | Rigorous (unconditional, weaker) runtime bounds for ECM exist | **KNOWN** | Pomerance 1987, "Fast, rigorous factorization and discrete logarithm algorithms", in *Discrete Algorithms and Complexity* (Kyoto 1986), Academic Press — *via* Hildebrand–Tenenbaum 1993, *J. Théor. Nombres Bordeaux* **5**, §5, p. 451, which states Pomerance used "almost all"-type short-interval smoothness results to get "rigorous, though weaker, bounds for the expected running time of ECM" |
| 5 | Conditional (not unconditional) rigorous ECM analyses for CM curves | **KNOWN** | Barbulescu & Jouve, "ECM and the Elliott–Halberstam conjecture for quadratic fields", arXiv:2212.11724 (2022), *Acta Arith.* **213** (2024) 289–324. CM case rigorous **under Elliott–Halberstam**; non-CM case under an elliptic analogue. Nothing unconditional. |
| 6 | The qualitative statement "ECM is not polynomial because a random curve over `F_p` is unlikely to have polylog-smooth order" | **KNOWN as a textbook assertion, stated without proof** | Galbraith, *Mathematics of Public Key Cryptography*, CUP 2012, §15.3, p. 331, verbatim: "It is not a polynomial-time algorithm because, for any constant c > 0 and over all N and p \| N, a randomly chosen elliptic curve over F_p is not likely to have O(log(N)^c)-smooth order." **The notes' Theorem T1 is the rigorous, quantitative form of precisely this sentence.** |
| 7 | Per-prime density of curves with `N \| #E(F_p)` | **KNOWN**, but in a range (`N ≪ √p`) that does **not** cover the notes' regime `K ≤ 2^{(log X)^A} ≫ √p` | Howe, *Compositio Math.* **85** (1993) 229–247, Theorem **1.1** (error term `C N ρ(N) 2^{ν(N)}/√q`, `C ≤ 1/12 + 5√2/6`); the prime-`N` case is Lenstra 1987, Prop. **(1.14)**, p. 660 |
| 8 | Rigorous **upper** bounds on the number of primes `p ≤ x` with `p-1` smooth (the `G_m` / Pollard `p-1` analogue) | **KNOWN but in a disjoint range.** Pomerance–Shparlinski give `π_a(x,y) ≪ u ρ(u) π(x)` for `exp(√(log x log log x)) ≤ y ≤ x` — this **excludes** polylog `y = (log x)^A`, which is the regime the notes cover. | Pomerance & Shparlinski, "Smooth orders and cryptographic applications", ANTS-V, LNCS **2369** (2002) 338–348 — statement and range quoted *via* Naccache & Shparlinski, arXiv:0810.2067, §7.3 (their ref. [137]) |
| 9 | The simplex / lattice-point bound on `Ψ(Z,y)` for very small `y` | **KNOWN, classical, and the published form is sharper than the notes' Lemma 3.2(1)** | Granville, "Smooth numbers: computational number theory and beyond", in *Algorithmic Number Theory*, MSRI Publ. **44**, CUP 2008, §3.2, eq. **(1.24)**: `(1/k!)∏_{p≤y}(log x/log p) ≤ Ψ(x,y) ≤ (1/k!)∏_{p≤y}(log X/log p)`, `k = π(y)`, `log X = log x + Σ_{p≤y} log p`. Method due to **Ennola 1969**, *Ann. Acad. Sci. Fenn. Ser. AI* **440**, 1–16; developed by **Granville 1989** ("On positive integers ≤ x with prime factors ≤ t log x", *Number Theory and Applications*, Kluwer, 403–422) and **Granville 1991** ("The lattice points of an n-dimensional tetrahedron", *Aequationes Math.* **41**, 234–241). Asymptotic form: Hildebrand–Tenenbaum 1993, Theorem **1.5**, p. 420 (attributed to Ennola; detailed proof at Tenenbaum, *Introduction…*, Thm. III.5.2). |
| 9b | The *specific* crude form `Ψ(Z,y) ≤ binom(M+R,R)`, `M = ⌊log_2 Z⌋`, `R = π(y)` | **PARTIALLY KNOWN / folklore.** The lattice-point-in-a-simplex idea is classical (row 9); replacing each `log p_i` by `log 2` to get a stars-and-bars count is an elementary weakening of Granville's (1.24) upper bound. I could **not** locate this exact binomial statement in a primary source. | — |
| 10 | The sharp exponent target: `Ψ(X, (log X)^A) = X^{1-1/A+o(1)}` for `A > 1` | **KNOWN, exactly as the notes use it** | Granville, MSRI Publ. **44** (2008), eq. **(1.14)**, p. 270, verbatim: `Ψ(x, log^A x) = x^{1-1/A+o(1)}` for any `A > 1`. (The `A > 1` restriction is why `max(A,1)` is the right normalisation; for `y = o(log x)` the behaviour changes shape — Granville eq. (1.18).) |
| 11 | That this `1/max(A,1)` exponent has already been recorded **in the factoring context** as a barrier for ECM/`p-1` with short exponents | **NOT FOUND.** Galbraith (row 6) makes the qualitative claim; Granville (row 10) supplies the smooth-number exponent; I found no source that joins them into a quantitative averaged bound. | — |
| 12 | The specific counting lemma: averaging `H((p+1-n)^2-4p)·gcd(n,K^2)/n` over primes `p ∈ [X,2X]` via Hasse intervals + Brun–Titchmarsh | **PARTIALLY KNOWN.** Every ingredient is standard: Deuring/Schoof (row 1a), Lenstra's class-number bounds (rows 1b/1c), and Brun–Titchmarsh over Hasse-length intervals (Montgomery & Vaughan 1973, *Mathematika* **20**, 119–134, Thm. 2, p. 125 — correctly cited in `runs/torsion/round_1/D2.draft.md`). Summing `H(t^2-4p)` over primes with a Brun–Titchmarsh step is routine in the average-Frobenius / Lang–Trotter-on-average literature (technique due to Fouvry & Murty, *Canad. J. Math.* **48** (1996) 81–104; extended by David & Pappalardi). **The `gcd(n,K^2)/n` weighting I could not find anywhere in print.** | — |
| 13 | Generic / algebraic lower bounds that would make a torsion barrier a *model-level* impossibility result | **NOT FOUND for factoring.** The generic-ring literature proves *equivalences* (Aggarwal & Maurer, Eurocrypt 2009: breaking RSA generically ⇔ factoring), not hardness. Hhan (ePrint 2024/268 / arXiv:2402.11269) states that unconditional lower bounds in idealized settings are known only for *generic group* models, and gives a logarithmic lower bound for a restricted generic factoring algorithm. Nothing resembling the notes' bound. | — |
| 14 | Bach–Shallit as prior art on bounding success probability of `Φ_k(p)`-smooth methods | **Not the right direction.** Bach & Shallit, *Math. Comp.* **52** (1989) 201–219, "Factoring with cyclotomic polynomials", *generalises* `p-1`/`p+1` to `Φ_k` and gives conditional (GRH) runtime results. It contains no upper bound on success probability. | — |

---

## 2. Where the notes stand relative to the literature

Reading the table top to bottom, the honest summary is:

**(a) The curve-counting half is Lenstra's, and he did it better.** Lemma 1 (Deuring–Schoof count), Lemma 2
(`H_*` size bound) and their combination are Lenstra 1987's (1.5), (1.8) and (1.9)(a). Lenstra's (1.8) upper
bound `≪ √|Δ| log|Δ| (log log|Δ|)^2` is strictly sharper than the notes' `½√|Δ|(log|Δ|+2)^3`. The notes' only
gain here is that their constants are written out numerically, which matters for the effective thresholds
`X_0` but for nothing else. **A reader should be pointed at Lenstra §1 first.**

**(b) The smooth-number half is Ennola's and Granville's, and they also did it better.** Lemma 3.2(1)'s
`binom(M+R,R)` is a coarsened version of Granville's (1.24). The sanity-check exponent is Granville's (1.14)
verbatim. Nothing here is new, and the notes already present Lemma 3.2 as "elementary", which is accurate.

**(c) The direction of the probability bound is what is not in the literature.** Lenstra (2.7) bounds the ECM
success probability **from below**; Pomerance (1987) and Barbulescu–Jouve bound the **runtime**; Galbraith
asserts the non-polynomiality **without proof**; Pomerance–Shparlinski bound smooth shifted primes **outside**
the polylog range. I found no source proving an unconditional *upper* bound on `Pr[ord(P) | K]` averaged over
primes for `K` of polylog-addition-chain size. The two things I could not find at all are the
`gcd(n,K^2)/n`-weighted class-number average (row 12) and the quantitative `X^{-1/max(A,1)}` statement in a
factoring context (row 11).

**(d) Caveat on (c): absence of evidence.** This result is the sort of thing a specialist could produce in an
afternoon from Lenstra §1 plus Granville (1.24); the reason it may be absent from the literature is that
nobody needed the converse direction, not that it is hard. A reader should treat rows 11 and 12 as "not
located", not as "new".

---

## 3. How to orient a reader (paragraph for the public README)

> **Where this sits in the literature.** Essentially all of the machinery here is classical and we claim none
> of it. The count of elliptic curves over `F_p` with a given number of points is Deuring's (1941), in the form
> given by Schoof (*J. Combin. Theory Ser. A* **46**, 1987, Thm. 4.6) and by Lenstra ("Factoring integers with
> elliptic curves", *Ann. of Math.* **126** (1987), §1.5, p. 655); the class-number size bounds we use are
> Lenstra's Propositions (1.8) and (1.9), pp. 656–657, whose upper bound `≪ √|Δ| log|Δ| (log log|Δ|)^2` is
> sharper than the explicit one we prove. The smooth-number bound we call a "simplex bound" is the classical
> lattice-point-in-a-tetrahedron estimate of Ennola (*Ann. Acad. Sci. Fenn.* **440**, 1969), developed by
> Granville (*Aequationes Math.* **41**, 1991); the published form (Granville, "Smooth numbers: computational
> number theory and beyond", MSRI Publ. **44**, 2008, eq. (1.24)) is also sharper than ours, and the exponent
> we land on is his eq. (1.14), `Ψ(x, log^A x) = x^{1-1/A+o(1)}` for `A > 1`. What the literature does *not*
> appear to contain — and the only reason these notes exist — is the bound in this direction: Lenstra's (2.7)
> bounds ECM's success probability from *below*, Pomerance (1987) and Barbulescu–Jouve (*Acta Arith.* **213**,
> 2024) bound its *runtime* under hypotheses, Pomerance–Shparlinski (ANTS-V, 2002) bound smooth shifted primes
> only for `y ≥ exp(√(log x log log x))`, and Galbraith's textbook (*Mathematics of Public Key Cryptography*,
> §15.3, p. 331) asserts without proof that "a randomly chosen elliptic curve over `F_p` is not likely to have
> `O(log(N)^c)`-smooth order". These notes prove that sentence, unconditionally and with an explicit exponent.
> We searched for prior art on the two steps we could not place — the `gcd(n,K^2)`-weighted class-number
> average over primes, and the quantitative `X^{-1/max(A,1)}` exponent in a factoring context — and found none,
> but we read that as "not located", not as "new": a specialist could likely assemble it from Lenstra §1 and
> Granville (1.24) directly.

---

## 4. What I searched and what failed

Verified by reading the primary PDF text: Lenstra 1987 (JSTOR scan with text layer, via the Wisconsin course
copy); Hildebrand–Tenenbaum 1993 (Numdam); Granville MSRI 2008 (SLMath library); Howe 1993 (arXiv:math/0110262);
Farashahi–Shparlinski (arXiv:1003.3000); Naccache–Shparlinski (arXiv:0810.2067); Galbraith ch. 15 (author's copy).
Verified by abstract/journal record only: Barbulescu–Jouve (arXiv:2212.11724 abstract + Acta Arith. record);
Pomerance–Shparlinski 2002 (ANTS-V record + quoted statement in Naccache–Shparlinski §7.3); Pomerance 1987
(Hildebrand–Tenenbaum bibliography, p. 482, + their §5 description); Fouvry–Murty 1996 (Canad. J. Math. record);
Bach–Shallit 1989 (AMS record + abstract); Aggarwal–Maurer (Eurocrypt 2009 / ePrint 2008/260); Hhan (ePrint
2024/268). **I did not read the body of the last group and have not independently verified their theorem
statements.**

Search terms that returned nothing usable:

- `"number of y-smooth integers" upper bound "binomial coefficient" stars and bars elementary "log x / log 2" pi(y) proof` — the exact `binom(M+R,R)` form (row 9b).
- `average over primes p in [X,2X] of Kronecker class number H(t^2-4p) weighted gcd divisibility … Brun-Titchmarsh Hasse interval counting lemma` (extended mode) — the weighted average of row 12. Hits were all average-Frobenius / Lang–Trotter papers using the *unweighted* sum.
- `why elliptic curve method cannot run in polynomial time polylogarithmic smoothness bound fraction of primes de Bruijn "x^{1-1/A}" barrier factoring in P` (extended mode) — row 11. Best hit was the Galbraith sentence (row 6).
- `"generic ring model" OR "straight-line program" lower bound factoring integers hard unconditional impossibility` — row 13; the generic-model literature is equivalences, not hardness.
- `"p-1 method" … number of primes p<=x such that p-1 divides K … "cannot succeed" fraction of primes rigorous` — no rigorous "`p-1` succeeds for few primes with short `K`" statement located.

Could not obtain full text (and therefore did **not** quote theorem statements from): Ennola 1969 (the journal
PDF at `afm.journal.fi` OCRs poorly); Pomerance–Shparlinski 2002; Pomerance 1987; Schoof 1987; Deuring 1941.
For each of these the notes' usage is corroborated by a primary source I *did* read (Lenstra §1.5 for Deuring/
Schoof; Granville §3.2 and Hildebrand–Tenenbaum Thm. 1.5 for Ennola; Naccache–Shparlinski §7.3 for
Pomerance–Shparlinski; Hildebrand–Tenenbaum §5 for Pomerance 1987), which is how they are marked above.
