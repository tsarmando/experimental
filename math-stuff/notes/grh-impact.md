# Impact of the announced GRH proof (2026-11-20) on this project

**What is claimed.** Levent Alpöge, with Claude, announced RH and **GRH for Dirichlet L-functions**
(20 Nov 2026; four-page note alpo.ge/remark.pdf; Lean archive github.com/Deicyde/riemann-hypothesis,
175,187 modules; compact 794-module rewrite by Luke Sernau et al., github.com/lsernau/grh-lean, 25 Nov).
Rubinstein (math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) reports the archive compiles with only the three
standard axioms, kernel replay, and that `lake comparator --paranoid` confirms five theorems against an
independently written Mathlib challenge file. A separate 940-page non-AI draft by Masullo is also reported.

**Status: CLAIMED, NOT REFEREED.** riemann-rev states it "does not say that RH is proved". Rubinstein's own
human-readable zeta paper (v2) reduces RH to an inequality (M) plus 13 hypotheses and does not prove (M);
his rh-outline (v1.5) leaves Steps 11–14 unproved. Treat every consequence below as conditional on the
announcement surviving review, and label it that way in any write-up.

## The distinction that matters here
Dirichlet GRH covers ζ(s), all L(s,χ), and — via Artin reciprocity — **ζ_K(s) for every abelian extension
K/Q** (quadratic, cyclotomic, ray class fields), since those factor into Dirichlet L-functions.
It does **not** cover Dedekind zetas of **non-abelian** extensions, nor Artin/automorphic L-functions.

| Our result | Hypothesis used | Discharged by Dirichlet GRH? |
|---|---|---|
| R2-A many-ring sieve barrier (Thm C1) | Dickman-ρ smoothness only | **No change** (never used GRH) |
| torsion r2 T1 (ECM averaged, all A) | none — unconditional | **No change** (already unconditional) |
| torsion r2 D1 / ledger D2.1 (fixed non-CM curve) | GRH for ζ_K, K ⊆ Q(E[d]) | **NO** — Q(E[d]) is non-abelian (GL₂(Z/d)). Still conditional. |
| P5: Shanks class-group N^{1/5} | GRH (quadratic fields) | **YES** — becomes unconditional; equals Harvey's N^{1/5} by a different route |
| P5: Schnorr–Lenstra / class-group analyses | GRH (quadratic fields) | **YES** |
| Cogentic L[3/4] Part I: deterministic QNR in L_p[1/2] | none — unconditional | **Superseded in value**: Ankeny's bound (least QNR = O(log²p) under Dirichlet GRH) now gives polylog deterministic QNR. The Cogentic result keeps value only as the best *unconditional* bound. R2-C had flagged it as "most likely correct and new" — that assessment should be read with this caveat. |
| Cogentic L[1/3] Las Vegas | deliberately Siegel-free; no hypotheses | **No change to validity**, but its most elaborate machinery (Lemma 3.2/3.5; Stark/Landau–Page repulsion in §5) exists only to avoid Siegel zeros of **Dirichlet** L-functions, so GRH makes it unnecessary. Measured (sa-grh-g1, calibrated optimisation not a proof): **105 → ≈22**, workspace 40 → 7. **§5 status — CONTESTED, do not rely on either direction (updated 2026-12-11).** On 12-05 I flagged §5 as possibly needing non-abelian Dedekind zetas; sa-grh-g1 said it does not (Stark routes real zeros into a quadratic subfield) and I rewrote this cell to say §5 **is** discharged. That was too strong. grh r1 draft D4 (also Claude) claims the opposite — that square certification over K of degree ≥ 2 involves non-abelian Artin L-functions L(s, Ind χ_v) and is **not** discharged. A **Gemini** verifier (carbon-high) then found D4's claim **false at d = 2 by explicit counterexample** and **unproved for Galois K/Q of degree d ≥ 3**. Net: discharged at d = 2 is supported; degree ≥ 3 is **open**, with two Claude drafts contradicting each other and the cross-family verdict settling only the d = 2 end. My flat "is discharged" claim is withdrawn. **But GRH cannot reach 1.9230:** a rigorous single-dyadic-block weight has twice Dickman's density exponent, flooring this architecture at (256/9)^{1/3} = 3.0526; the live obstruction is Ψ(x,y;q,a) for q = x^{Ω(1)}, not Siegel zeros. |

## New research question this opens (worth a run)
Dirichlet GRH removes Siegel zeros, gives least-QNR O(log²p), and makes quadratic class-group analyses
unconditional. **What does that buy for factoring?** Concretely: (i) does the L[1/3] constant drop, and how
far; (ii) does the deterministic exponent improve below N^{1/5}; (iii) is there any GRH-conditional route
below α = 1/3 — or does R2-A's barrier (which is independent of GRH) still block it? Note (iii) is the sharp
point: **our barrier does not use GRH, so GRH cannot break it.** Any GRH gain must be in constants, in the
deterministic exponent, or outside the two-ring sieve model.
