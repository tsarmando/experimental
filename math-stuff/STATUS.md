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
**SCOPE — CONTESTED (reverted 2026-12-13).** Proved for single-lattice sieves. The multi-lattice/special-q
extension (sa-specialq) and the t > Σ degeneracy (sa-highdeg) were Claude-only; Gemini audits (conjC r4) raise
specific counterexample families against both — exception sets accumulating a factor k across lattices and
lowering the constant to (4/9)^{1/3} = 0.76314; and complement sieving, since Δ occupies a vanishing fraction
of the box (computed: 1e-04 to 1e-10), so the double-vanishing lemma (confirmed) does not imply the artefact
is degenerate. Those audits ran WITHOUT file access (my harness flaw) and were themselves rejected, so nothing
is settled either way — but the support for my 12-08 removal of the κ ≤ Σ/t condition is withdrawn.
See notes/review-conjC-r4-audit.md. Wall II's machine-checked counting core and the α = 1/3 exponent
statement are unaffected; what is contested is the scope and the constant.

Cogentic papers: L[1/3] Las Vegas and L[3/4] deterministic factoring + deterministic QNR — audited twice
(P1, R2-C), no gaps found at audit depth; purely asymptotic (effective only for astronomically large N);
Lean not yet released.
