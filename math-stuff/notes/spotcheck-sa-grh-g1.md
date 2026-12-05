# Claude spot-check — sa-grh-g1 (GRH and the L[1/3] constant)

Branch prove/sa-grh-g1 @ 00d081f. Claude prover; no independent-family check (agy quota out). GAP ledger self-maintained.

## The part that matters most, and it uses NO GRH
**Claim (factor-2 rigidity).** Any smoothness weight supported on a single dyadic prime block has density
exponent exactly **twice** Dickman's. Hence the NFS shape with a *rigorous* weight bottoms out at
(256/9)^{1/3} = 3.0526 = 2^{2/3}·(64/9)^{1/3}; the heuristic 1.9230 is unreachable by this architecture.
The real obstruction is Ψ(x,y;q,a) for modulus q = x^{Ω(1)} — smooth numbers in APs with large modulus —
**not** Siegel zeros. So GRH cannot remove it.
Verified by me: (256/9)^{1/3} = 3.0526 = 2^{2/3}(64/9)^{1/3} exactly. ✓

**Transfer to our barrier (I derived and checked this, the agent flagged it as a lead).** Doubling the density
exponent scales the barrier constant by 2^{2/3}. Applied to conjC's constants:
- all N, r rings: (8/9)^{1/3} = 0.96150 → **(32/9)^{1/3} = 1.52629**
- non-exceptional: (16/9)^{1/3} = 1.21141 → **(64/9)^{1/3} = 1.92300**
and (8/9·4)^{1/3} = (32/9)^{1/3} identically. So **for algorithms that must be rigorous rather than heuristic,
the barrier rises from 0.96 to 1.526 (all N), and to exactly the GNFS constant 1.9230 off an exceptional set.**
That is a sharper statement than anything we had: the heuristic GNFS constant is simultaneously the best
achievable *and* the proved floor for rigorous algorithms in the model. Needs independent re-derivation
before it is claimed — it is my own inference from their lemma plus conjC C1/C2, not a checked proof.

## The constant, under GRH
105 → **≈22** (computed 20.96), workspace 40 → 7; with analytic constants also optimised, 12.73. Honest
limitation stated by the agent: it did **not** re-prove §3–§4; it built a cost skeleton, calibrated it
(reproduces 101.8 on the paper's own parameters and (64/9)^{1/3} exactly for GNFS), and re-optimised seven
parameters. So 22 is a *calibrated optimisation*, not a proved theorem. Treat as a credible estimate.
- Intrinsic loss: recursion multiplier 1/(1−2^{−1/3}) = 4.8473 (verified), forced because blinded Dixon must
  factor two √N cofactors and balanced splitting is provably optimal ⇒ architecture floors near 9.65.
- Removable: ensemble height µ−g = 4.9, worth ~5.4 units.

## Correction to notes/grh-impact.md (G4)
I had listed §5's Stark–Chebotarev square certification as possibly needing **non-abelian** Dedekind zetas,
hence not discharged by Dirichlet GRH. The agent reports the opposite: Stark routes real zeros into a
**quadratic subfield**, so Dirichlet GRH empties the exceptional set and §5 **is** discharged. I accept this
pending re-check; grh-impact.md updated accordingly.

## Not claimed / unverified
- A Lenstra–Pila–Pomerance smoothness test would give c ≈ 11 — the reference 404'd, correctly not claimed.
- The 12.73 figure depends on re-optimising the paper's analytic constants, which were not re-derived.
- R2-A barrier untouched by GRH (consistent with sa-grh-g3).
