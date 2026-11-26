# Problem: integer factorization in (randomized) polynomial time

Goal: an algorithm factoring every N in time poly(log N) (deterministic, or Las Vegas), OR a precise new
barrier theorem showing a natural broad class of algorithms cannot do so.

Established context (from prior rounds; treat as known, cite-level):
- Best rigorous: Las Vegas L[1/3, O(1)] (claimed 2026); heuristic GNFS L[1/3, 1.923]; deterministic N^{1/5}.
- No complexity-theoretic barrier excludes FACTORING ∈ P (generic-ring results are not lower bounds on
  factoring; ECM and p−1 are generic).
- Wall I: via straight-line programs, factoring in P ⇔ (up to O(log X)) a uniformly constructible integer M
  with SLP length polylog(X) whose prime divisors have density in [1/poly, 1−1/poly] among primes near √X.
  All known constructions are algebraic-group torsion ([K]P = 0), provably weak for G_m and tori.
- Wall II: in two-ring NFS-type sieves, α < 1/3 needs ≥ L[1/3] sieved elements whose norms are smooth by
  algebraic identity rather than Dickman-ρ chance (conditional on the ρ heuristic). Small-characteristic DLP
  has such identities (additive Frobenius x^q − x = ∏(x−a)); Z lacks additive power maps (a ↦ a^N is a ring
  endomorphism of Z/NZ only for N prime), rational fixed loci (Mazur–Merel), large constant fields.
- Filters any new idea must pass: (F1) cheaply produce Ω(log N) bits of p (known methods give
  O(log N/log log N)); (F2) a relation true mod p but not mod N is already a gcd event, so mod-p-only
  structure reduces to group orders; (F3) per-node smoothness probability, not tree depth, sets α.
- Factoring ⇔ computing φ(N), λ(N), σ(N), r_4(N), #E(Z/NZ), order of a random unit; class numbers h(−4N)
  reveal factors. Computing the Frobenius acting as Frob_p mod p and Frob_q mod q factors N.
Valid outputs: an algorithm with full proof; a reduction of factoring to a new, plausibly easier problem;
or a barrier theorem for an explicitly defined algorithm class broader than those above.
