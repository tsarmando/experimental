# REFUTED: my factor-2 transfer inference (verify/factor2, 2026-12-05)

I inferred, and committed as "needs re-derivation", that doubling the smoothness density exponent lifts the
barrier constants for *rigorous* algorithms from (8/9)^{1/3} → (32/9)^{1/3} and (16/9)^{1/3} → (64/9)^{1/3}.
**An adversarial verifier refuted the transfer. I accept the refutation. The claim is withdrawn.**

**Confirmed (the arithmetic only).** Lemma 5(2) generalises to e ≥ ((16w²α²/9)^{1/3} − o(1))·L. The density
multiplier w enters only the u·ln u leg of the AM-GM, and the final 4/3-power step turns it into w^{2/3}.
So the scaling factor is exactly 2^{2/3} — not 2, not 2^{1/3}. Numeric fixed point reproduces
0.96150 / 1.52629 / 1.21141 / 1.92300. My arithmetic was right.

**Why the transfer fails — three independent grounds, all of which I checked and accept.**
1. **Category error (the one I suspected).** (N2_r) upper-bounds the *true* count of smooth norms. The
   factor-2 lemma computes the density of a *sub-family* that a rigorous weight can certify — a lower-bound
   certificate. Substituting it into (N2_r) makes the axiom a false statement about arithmetic: the true
   smoothness probability is ρ(u), not ρ(u)².
2. **No algorithm in the model pays the factor.** (N3_r) grants an exact smoothness oracle (cost k for an
   element tested on k sides). Members of M_r never need a weight at all, so the penalty applies to *proof
   techniques*, not to algorithms in the model.
3. **The hypothesis is not present.** The single-dyadic-block support is forced in sa-grh-g1 only by the
   determinant-N blinded-Dixon lattice, i.e. by the AP constraint Ψ(X,y;q,a) with q = X^{Ω(1)}. M_r has no
   AP constraint, so nothing forces block support there.

**The numerology was indeed a red flag, and the explanation is deflating.** c depends only on the product
w·α, so w and α are non-identifiable (verified: w=1,α=1; w=2,α=0.5; w=4,α=0.25 all give 1.21141). The
constants (32/9)^{1/3} and (64/9)^{1/3} are **already R2-A Theorems A and B at w = 1**, arising from the same
AM-GM with κ̃ = 1 versus 1/4 — a factor 4 in c³ that is indistinguishable from w². So I was relabelling a
factor we already had. Moreover barrier/achievable = (1/2)^{2/3} = 0.62996 at **every** w (verified:
(16/9)^{1/3}/(64/9)^{1/3} is exactly (1/2)^{2/3}), so the transfer would gain **zero** sharpness even if valid.

**Process note.** sa-grh-g1 had itself GAP-tagged this transfer as a conjecture; I described it as "a lead the
agent flagged" and then committed it into STATUS.md as my inference. That was too credulous about a
self-flagged gap, and the suspicious exact coincidence should have stopped me before the commit, not after.
STATUS.md corrected. Also noted: sa-grh-g1's REPORT.md was never merged to master (branch-only) — merged now.
