# Status after rounds 1–2 (2026-11-25)

No route to FACTORING ∈ P found (expected: open problem). Every path terminates at one of two walls:

**Wall I — integer τ (algebraic complexity).** *(Strengthened 2026-12-04: the torsion half is now rigorous.)* Factoring in P via "short programs" ⇔ (up to O(log X))
a uniformly constructible integer M with SLP length polylog(X) whose prime divisors are dense near √X
(P3, R2-B). Polylog τ(m!) suffices; all known constructions are algebraic-group torsion ([E]P = 0).
**Those are now provably weak, unconditionally, for G_m, the p+1 torus AND elliptic curves averaged over
curves, with a SHARP exponent** (torsion r2 Thm T1 + r3 Thm 4.1/4.2, both Claude-spot-checked: averaged success ≤ X^{-1/max(A,1)+ε} for every
SLP of length ≤ (log X)^A, in 12 ECM sampling models, both averaging modes, plus polylog-size unions of mixed
type; and ≥ 1/(10X) always, so the exponent is EXACTLY 1 for A ≤ 1 and no c > 1 is possible for any A). A *fixed* non-CM curve: proved under GRH (r2 D1, unchecked), unconditional only for A < 2 — and
**sa-t2 Thm 5 shows T2 for A > 2 is UNPROVABLE from the inputs all our unconditional arguments use** (a data
set meeting Hasse + both Brun–Titchmarsh bounds + Weil has success probability exactly 1; A = 2 is the
saturation point X^{1−1/A}·X^{1/2} = X, verified). It reduces to one smooth group-order count. Genus 2 open.
Wall II's counting core is now machine-checked in Lean (9 theorems, 3 standard axioms, statement-audited,
constant verified tight), modulo an explicit ρ ≤ 1 hypothesis. Related to τ-conjecture / VP vs VNP; no known barrier says it's
impossible, but no construction beats L[1/2]-type.

**Wall II — smoothness by construction (index calculus).** *(2026-12-05: model made faithful; one defect open.)*
Charging linear algebra at ω = 2 (sparse block Lanczos/Wiedemann) makes the in-model optimum
((92+26√13)/27)^{1/3} = 1.9018836 — **exactly Coppersmith's MNFS constant**, strong evidence the model is now
faithful. Lower bounds unchanged (0.96150 all N, 1.21141 non-exceptional), so the truth is bracketed in
[1.2114, 1.9019]. A factor-2 density rigidity for rigorous weights
(sa-grh-g1) does **NOT** transfer into the barrier — I inferred that it did and an adversarial verifier
refuted it on three grounds (notes/refutation-factor2-transfer.md): claim withdrawn.
GRH cannot weaken any of it (absorption lemma: gains of size o(u log u) are absorbed).
**SCOPE (revised 2026-12-08, sa-specialq — supersedes my 12-05 entry, which was WRONG).** I had written that
C1/C2 hold "with the side condition κ ≤ Σ/t". That condition is violated by a legal special-q instance
(κ = 2 > Σ/t = 3/2, exact-arithmetic counterexample), so stating it was an error on my part in the direction
of flattering our own result; see notes/spotcheck-sa-specialq.md. Current status: the barrier **holds in the
true special-q / multi-lattice model** (Theorem SQ-1) with the same constants 0.96150 / 1.21141, for
**unbounded chain length and unbounded indices**, with no κ and no t-vs-Σ condition — because chaining is
free (Lemma SQ-1: the chain collapses to one application with E the total count, no factor k; proof checked).
It instead assumes **(SQ-R)**: each lattice's sieving region has log-area o(log N), plus chain uniformity and
κ_j = O(1). (SQ-R) is met automatically by anything of L[1/3] cost (e/n = 0.044 at 1024 bits, 0.009 at 16384
— computed), so this is a natural regime statement rather than an artificial coupling.
**t > Σ now closed too (sa-highdeg, verified):** t > Σ is exactly the condition that f_1·f_{i*} fits in the
sieved degree window, so a = f_1 f_{i*} g is sieveable and **both norms vanish identically** on a short
sublattice of rank t − Σ (I re-verified this with exact Sylvester determinants at degree vectors (1,2), (1,3),
(2,2) for t = Σ…Σ+3 — 12/12 cases). Minkowski then pushes the useful minima to e^{Ω(n)}, cofactors blow up and
(N3_r) fails; end-to-end run at (1,2), t = 4 yields 0 relations. So Σ/t is a *geometric* threshold, and the
artefact is degenerate rather than real. **Still open:** fully non-uniform chains (as many lattices as sieved
points). Wall II is therefore a barrier for all subexponential-regime sieves, including
lattice/special-q sieving. In two-ring NFS-type sieves, α < 1/3 requires
≥ L[1/3] sieved elements with norms smooth *by algebraic identity*, not ρ(u) chance (R2-A; conditional on
the ρ heuristic). Small-char DLP has this (additive Frobenius, x^q − x = ∏(x − a)); Z lacks every known
ingredient by theorem (P2).

Filters for new ideas: must cheaply yield Ω(log N) bits of p (P5); a mod-p-only relation is already a gcd
event (P2/P4); per-node smoothness, not tree depth, is the index-calculus bottleneck (P2).

**GRH (Dirichlet L-functions) announced proved 2026-11-20 (Alpöge with Claude; Lean-formalized; NOT refereed).**
Scope is Dirichlet L-functions, hence ζ_K for abelian K/Q only — NOT non-abelian Dedekind zetas (so not
Q(E[d])). Consequences and the per-result table: notes/grh-impact.md. Key point: **Wall II's barrier (R2-A)
assumes only Dickman-ρ smoothness and never uses GRH, so GRH cannot break it.** Open question now in run
`runs/grh`: how far GRH lowers the L[1/3] constant and the deterministic exponent, and whether it permits
α < 1/3 at all.

Cogentic papers: L[1/3] Las Vegas and L[3/4] deterministic factoring + deterministic QNR — audited twice
(P1, R2-C), no gaps found at audit depth; purely asymptotic (effective only for astronomically large N);
Lean not yet released.
