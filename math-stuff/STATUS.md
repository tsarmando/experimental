# Status after rounds 1–2 (2026-11-25)

No route to FACTORING ∈ P found (expected: open problem). Every path terminates at one of two walls:

**Wall I — integer τ (algebraic complexity).** Factoring in P via "short programs" ⇔ (up to O(log X))
a uniformly constructible integer M with SLP length polylog(X) whose prime divisors are dense near √X
(P3, R2-B). Polylog τ(m!) suffices; all known constructions are algebraic-group torsion ([E]P = 0),
provably weak for G_m and the p+1 torus. Related to τ-conjecture / VP vs VNP; no known barrier says it's
impossible, but no construction beats L[1/2]-type.

**Wall II — smoothness by construction (index calculus).** In two-ring NFS-type sieves, α < 1/3 requires
≥ L[1/3] sieved elements with norms smooth *by algebraic identity*, not ρ(u) chance (R2-A; conditional on
the ρ heuristic). Small-char DLP has this (additive Frobenius, x^q − x = ∏(x − a)); Z lacks every known
ingredient by theorem (P2).

Filters for new ideas: must cheaply yield Ω(log N) bits of p (P5); a mod-p-only relation is already a gcd
event (P2/P4); per-node smoothness, not tree depth, is the index-calculus bottleneck (P2).

Cogentic papers: L[1/3] Las Vegas and L[3/4] deterministic factoring + deterministic QNR — audited twice
(P1, R2-C), no gaps found at audit depth; purely asymptotic (effective only for astronomically large N);
Lean not yet released.
