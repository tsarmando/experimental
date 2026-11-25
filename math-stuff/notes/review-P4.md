# Director review — P4 group-orders (round 1)

Verdict: **demote to filter.** No direct route.

Accepted
- Reduction table (φ, λ, σ, r_4, #E, unit orders ⇔ factoring; h(−4N), r_3 one-way). Pattern: every
  factor-revealing invariant is a divisor/ideal/point sum; only reciprocity-type character values are
  computable without factoring, and they can't see the splitting.
- Lemma 2 (simultaneous Frob_p/Frob_q action factors N) — blocks Edixhoven–Couveignes/Schoof for composite N.
- Correction: generic-ring results are NOT lower bounds on factoring (ECM, p−1 are generic). No known
  barrier excludes FACTORING ∈ P.

Rejected / reframed
- Proposed open lemma "poly-time procedure outputs polylog SLP v with nontrivial gcd(v,N)" is circular
  as stated (SLP computing p in binary has length O(log p)). Meaningful version must be N-independent:
  a uniformly constructible SLP family S_X of length polylog(X) with gcd(S_X mod N, N) nontrivial for all
  (or a 1/polylog fraction of) composite N ≤ X. Forwarded to P3.
- Lemma 1 (a_N, a_{N²} factor N) is fine but moot: computing a_N is the hard part.
