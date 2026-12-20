# Claude spot-check — sa-specialq: barrier holds in the true special-q model. ACCEPTED, with caveats.
# AND: it corrects an error I committed to STATUS.md two days ago.

Branch prove/sa-specialq @ 0f4c1ef. Claude prover; no second-family check (agy out); its own §10 adversarial
pass caught two of its own errors. 9 GAPs self-listed; citations unverified (no network).

## First, my own error, which it caught
On 2026-12-05 I committed to STATUS.md that C1/C2 "hold with the side condition **κ ≤ Σ/t**", on sa-n4r's
recommendation. **That was wrong.** κ ≤ Σ/t is not a theorem even in classical geometry: §5 exhibits a legal
special-q instance (f₂(m) = N·q, shared root mod q) with **κ = 2 > Σ/t = 3/2**, verified in exact arithmetic.
So I had stated a scope condition that is violated by a legal instance — an error in the direction of making
our barrier look better-founded than it was. The correct reason classical GNFS is safe is the weaker
**t ≤ Σ** (and classical GNFS has t = 2 ≤ Σ = 1+d, so my framing of *that* was right while my reason was not).
Caught by an agent I pointed at the problem, not by me.

## LITERATURE STATUS (added 2026-12-20, paths/lit-sieve/REPORT.md) — read first
**Our conclusion that special-q does not change the asymptotic exponent is already published:** Pollard's
lattice sieve with Bernstein–Lenstra (LNM 1554 §6.5) establishes it costs a log factor, not an exponent.
Separately, **a published lower bound for "NFS and all its variants" at L(1/3, (32/9)^{1/3}) exists** — Zhu,
Lv & Liu, *Designs, Codes and Cryptography* 94(3) (2026), DOI 10.1007/s10623-025-01788-5 (title and authors
verified via Crossref; abstract only, paywalled, models not compared). That is the same constant as R2-A
Theorem A, reached via the same "sieving space ≥ relations needed" shape. **This is prior art and must be
obtained before anyone characterises our Wall II work as anything but an independent re-derivation.**

## The result
**Lemma SQ-1 (chaining is free) — I checked the proof line by line and it is correct.** For an unbounded chain
of lattices, the pointwise bound max(0,|I(a)|−1) ≤ Σ_{i≠i₀} Y_i(a) holds for *any* excluded index i₀ (since
|I(a)| ≤ Σ_i Y_i(a) and each Y ≤ 1), so it can be applied per lattice with that lattice's own minimiser.
Summing and pigeonholing gives a side i*, then bounding each lattice's ρ-factor by the maximum gives
π(B_{i*}) < E·ρ(û_{j*,i*})·e^{C₂(û+1)} with **E the total enumerated count and no factor k**. That is exactly
Lemma 5(2)'s hypothesis, so the chain introduces no new mechanism. Note the direction: "free" means the
*proof* survives, not that the adversary gains.

**Theorem SQ-1:** same constants 0.96150 / 1.21141 for unbounded chain length and unbounded indices, with
**no κ condition and no t-vs-Σ condition**. Corollary SQ-1a: special-q is net-positive only if x_j > 2n/κ².
Theorem SQ-2 closes sa-n4r's multi-lattice caveat for degree 1, all t, all k.

## The condition is REPLACED, not retired — but the replacement is natural
Theorem SQ-1 needs **(SQ-R)**: each lattice's sieving region has log-area x_j = o(n); plus **(SQ-U)**
chain-uniformity and κ_j = O(1). I checked whether (SQ-R) is a real restriction or a relabelling: since
x_j ≥ e_j + ℓ_j and any L[1/3]-cost algorithm has e ≈ n^{1/3}(ln n)^{2/3}, I computed e/n = 0.044 at 1024
bits and 0.009 at 16384 bits — so (SQ-R) is satisfied comfortably by **everything in the subexponential
regime the barrier is about**. The escape regime x_j = Θ(n) means sieved coefficients of height N^{Θ(1/t)}
(a brute-force-scale box) or an index N^{Θ(1)} (vs real special-q at ~B = L[1/3]). The agent reports the
artefact's own parameters cannot be run at x_j = o(n), making it a model artefact rather than an algorithm.
**Verdict: a genuine improvement.** The old condition coupled sieving degree to field degrees artificially;
the new one is a natural regime statement that the relevant algorithms meet automatically.

**Σ*/t reproduction, independently recomputed:** I get 3.37 / 5.02 / 7.55 / 11.44 at 1024/4096/16384/65536
bits against their 3.44 / 5.12 / 7.70 / 11.67 — agreement to the precision of the constant in e. ✓

## Still open (their words, which I accept)
Fully non-uniform chains (k ≍ E, i.e. as many lattices as sieved points); and t > Σ with x_j = Θ(n) and a
side of degree ≥ 2 — sa-n4r's regime, untouched by this work. Citations (Pollard's lattice sieve;
Franke–Kleinjung) unverified for lack of network.
