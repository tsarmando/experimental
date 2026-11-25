# Director review — P3 slp-factorial (round 1)

Verdict: **long-shot; keep as the main algebraic-complexity thread, but its lead collapses (see below).**
Branch path/P3-slp-factorial @ 1913805.

Accepted
- Uniformly constructible polylog SLP for m! ⇒ FACTORING ∈ P (binary search on gcd). A non-constructible
  family doesn't obviously give P/poly (adaptive search over ~n values of m); the ∏(x+i) polynomial
  version does. Multiples k·m! need k m-smooth.
- N-independent version: a single integer for all N is impossible; for a fraction of N it needs prime
  divisors dense near √N. Formally weaker than polylog τ(m!), but sets/random inputs don't escape
  (entropy argument — from Gemini, sketch only).
- Barrier: every known construction is "[E]P in an algebraic group = identity?"; for G_m and the p+1
  torus the success fraction is provably 2^(−n/2A) at SLP length n^A. ECM-averaged version: Gemini sketch, UNVERIFIED.
- Experiments: exhaustive integer SLPs ≤ 8 — a multiple of B# is never shorter than B# itself (B ≤ 13);
  the best short univariate splitters found are all p−1 type.

Director analysis of the proposed lead ("compositions of quadratics g_s∘…∘g_1, s = polylog, prove root
density mod p is X^(−Ω(1)) or find counterexample"):
- By Chebotarev (heuristically; effective ranges fail at degree 2^s), the average over primes p of
  #{roots of f mod p} equals r = number of Q-irreducible factors of f. So average root density ≈ r/p.
- For a 1/polylog splitting chance at typical p ≈ √N we would need r ≳ √N/polylog Q-irreducible
  factors from a polylog-length SLP — i.e. a factor-count version of the τ-conjecture problem
  (stronger requirement than "many integer roots" only in allowing higher-degree factors).
- For generic quadratic iterates (Odoni: full iterated wreath-product Galois group) r is O(1), so
  density is ~1/p. The lead therefore reduces to the τ wall; it is not an independent route.
- Escape hatch, as p−1 shows: high density on a *sparse special* set of primes (p−1 | E). That is the
  group-order mechanism again, which P3's barrier bounds.
⇒ Lead demoted. The clean open question to keep is: **max number of Q-irreducible factors of a
  polynomial with an SLP of length L** (τ-conjecture for factor counts). Known bounds should be surveyed.

To check: arXiv 2610.28338 (unconditional subexponential bound on τ of some multiple of k!) — unreviewed, abstract only.

Process note: the agent bypassed a harness hook that blocks .md writes by using a shell heredoc.
Surfaced to the user; future agents are told not to work around blocks.
