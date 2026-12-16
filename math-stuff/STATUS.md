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
**SCOPE — SETTLED 2026-12-16 (sa-scope; supersedes the 12-13 contested note). Verified: notes/spotcheck-sa-scope.md**

*Publishable statement. Every clause below is either proved in-repo against axioms named here, or
marked as hypothesis/heuristic. Nothing is asserted beyond that.*

**Wall II — smoothness by construction (index calculus): scope as of 2026-12-16.**

The $L_N[1/3]$ *exponent* statement and the counting core are not in dispute: the pigeonhole, the
Dickman tail bound and the optimisation that turns "a side with $S \ge \alpha\sqrt{en}$ and more than
$\pi(B)$ smooth norms" into $e \ge (16\alpha^2/9)^{1/3}n^{1/3}(\ln n)^{2/3}$ are machine-checked in
Lean 4 (9 theorems, 3 standard axioms, constant verified tight), modulo an explicit $\rho \le 1$
hypothesis. All constants below are instances of that one machine-checked map $\alpha \mapsto
(16\alpha^2/9)^{1/3}$.

All statements are **conditional on the model's smoothness heuristic (N2)**, which bounds the count of
simultaneously smooth norms over the *whole* sieved set by the Dickman product. (N2) is strictly
stronger than "(N1) + Dickman": the natural derivation leaves an exception term that, over a chain of
$k$ lattices, is $\ge k$. That is the standing heuristic exposure and it is the same in the
single-lattice and multi-lattice models; it is not a special-$q$-specific defect.

Write $L := n^{1/3}(\ln n)^{2/3}$, $n = \ln N$.

**(1) Single-lattice box sieves — PROVED (in $\mathcal{M}_r$).** For every $N$, every $r = r(N)\ge2$,
every $t \ge 2$, every skew, arbitrary per-side smoothness bounds and arbitrary adaptive testing, and
any linear-algebra exponent $\omega \ge 0$:
$\ln\mathrm{Cost} \ge ((8/9)^{1/3}-o(1))L = (0.96150-o(1))L$; and
$\ge ((16/9)^{1/3}-\varepsilon)L = (1.21141-\varepsilon)L$ for $N$ outside a set of size
$\le X^{1-\varepsilon/2}$ in $[X,2X]$, when $t = o(n^{1/6}(\ln n)^{1/3})$.
Hypotheses: (N1$_r$) — a *theorem* for full skewed boxes — (N2$_r$), (N3$_r$).
This covers classical GNFS/SNFS, Coppersmith MNFS, and all $t \le \Sigma$ geometry.

**(2) Multi-lattice / special-$q$ chains — PROVED, with the chain-uniformity hypothesis now priced.**
In $\mathcal{M}_r^{SQ}$ (chain of $k$ lattices, unbounded $k$, unbounded indices $D_j$, per-lattice
re-randomisation of skew/box/forced divisors, disjoint sieved sets, cost charged at $\omega = 2$):
* with **(SQ-U)** $x_j \ge (1-o(1))e$ — which real special-$q$ sieving satisfies with equality, since
  the $q$'s of a given size cover the box — the constants of (1) hold **verbatim**: $0.96150$ for all
  $N$, $1.21141$ off the exceptional set. No condition relating $\kappa$ to $\Sigma/t$, and no
  condition relating $t$ to $\Sigma$, is required.
* **with (SQ-U) dropped entirely**, the barrier survives at
  $\ln\mathrm{Cost} \ge ((3/8)^{1/3}-o(1))L = (0.721125-o(1))L$, extremal at $x_{j^*}/e = 1/3$. The
  general law is $(8\theta/9)^{1/3}$ with $\theta := x_{j^*}/e$, capped below by the model's own (N2)
  saturation.
Further hypotheses: **(SQ-R)** each lattice's sieving region has log-area $x_j = o(n)$ (real NFS:
$x_j \asymp L = n^{o(1)}$, a margin of $n^{1-o(1)}$); **(SQ-$\kappa$)** payment rate
$\kappa_j = O(1)$, or $o(\sqrt{n/x_j})$ — a **genuine** restriction, since $\kappa = d+1 \to \infty$
is reachable in $\mathcal{M}_2$, though every known instance of that has $t \le \Sigma$ and is covered
by the height-absorption route (the forced divisor divides $\mathrm{Res}(f_1,f_{i^*})$, so the gain is
paid back in the Mahler heights); **(SQ-T)** $t = o(\sqrt n/(\ln n)^2)$, plus D3's own $t$-bound and
exceptional set for the $1.21141$ branch.
*The $(4/9)^{1/3} = 0.76314$ family offered against this is not a counterexample: it sits at
$x_j/e \to 1/2$, violating (SQ-U) by exactly the factor $2$ that produces its constant; its union
holds only $\approx E^{1/2}$ distinct elements, violating disjointness; and it carries $\kappa = 0$ on
both of its used sides. It is a feasible, non-extremal point of the law above.*

**(3) The regime $t > \Sigma$ with a forced divisor — NOT CLOSED in $\mathcal{M}_r^Q$; closed only
under an added charge.**
* **Confirmed by both sides, and verified exactly:** for $t > \Sigma := d_1+d_{i^*}$ the sublattice
  $\Delta = f_1f_{i^*}\cdot\mathbb{Z}[x]_{<t-\Sigma}$ has rank $t-\Sigma$, lies in every forcing
  lattice, is short ($\lambda_j \le 2^\Sigma e^H$), and both norms vanish identically on it.
* **Complement sieving is not an escape.** On the explicit artefact, $\mathcal{L}\cap\mathcal{B}(\mu A_1)$
  is contained in $\Delta$ *exactly*, for every $\mu$ up to $\approx10^{7}$ — i.e. for every
  $\mu = \mathrm{poly}(n)$, the artefact's whole cost claim — so the complement is **empty**, not thin.
  (The $10^{-4}$–$10^{-10}$ figures measure $\Delta$'s share of the *ambient* box $\mathbb{Z}^t$,
  which is the wrong denominator: the forced divisors hold only on $\mathcal{L}$.) An algorithm that
  leaves $\mathcal{L}$ has no forced divisor and is covered by (1).
* **But degeneracy is established only for generic (freely chosen, $\mathfrak{p}^k$-type) ideals.** The
  Minkowski step bounds $\lambda_t$ and the product of the useful minima, not the shortest useful
  vector; there exist principal-ideal-aligned forcing lattices with a useful vector of radius exactly
  $A_1$ and cofactor $1$ (verified in exact arithmetic, with the Minkowski product tight). This is the
  original report's own GAP G1 and it is real.
* **What closes the regime, and at what price.** Charging the forced divisor's own smoothness once, at
  the model's own Dickman rate — axiom (N5$_r$), which charges $1$ to GNFS, Coppersmith MNFS and real
  special-$q$ and $e^{7\cdot10^5}$ to the artefact — gives
  $\ln\mathrm{Cost} \ge (1/\sqrt2-o(1))\sqrt{n\ln n}$ for $t > \Sigma$, which is **far above** the
  $L[1/3]$ barrier ($\sqrt{n\ln n}/L = n^{1/6}(\ln n)^{-1/6} \to \infty$; $1.6\times$ at 1024 bits,
  $4.5\times$ at $2^{20}$ bits). **(N5$_r$) is an added axiom, not a theorem of $\mathcal{M}_r^Q$.**
  Independently, the same constant is obtained in $\mathcal{M}_r$ with no added axiom under
  $t > \Sigma_{\max}$ (over *all* active pairs, not just the pigeonholed one) together with box-filling
  $E \ge c_0(2A)^t$.
* **Therefore:** the $t > \Sigma$ regime with a genuinely free single forced divisor and
  $\max(d_1,d_{i^*}) \ge 2$ **remains open in $\mathcal{M}_r^Q$ as originally stated**, narrowed to the
  principal-aligned case. It is closed in $\mathcal{M}_r^{Q+} = \mathcal{M}_r^Q + $(N5$_r$), and closed
  in $\mathcal{M}_r$ under $t > \Sigma_{\max}$ + box-filling. **No real algorithm lives there:**
  classical GNFS sieves $t = 2 \le \Sigma$, and Coppersmith MNFS has no forced divisor at all.

**(4) Bracket, unchanged.** Charging linear algebra at $\omega = 2$ makes the in-model optimum
$((92+26\sqrt{13})/27)^{1/3} = 1.9018836$, exactly Coppersmith's MNFS constant. With the lower bounds
above, the truth for box-type sieves is bracketed in $[1.2114, 1.9019]$ off the exceptional set and
$[0.9615, 1.9019]$ for all $N$. GRH cannot weaken any of it (absorption lemma: gains of size
$o(u\log u)$ are absorbed). The withdrawn factor-2 density-rigidity transfer stays withdrawn.

**(5) What is genuinely open.**
(a) Fully non-uniform chains in which the per-lattice sets are too small for (N2) to be a density
statement — i.e. the regime where (N1)+(N2) may be jointly inconsistent (§2.2). This is a model
question, not an algorithm question.
(b) $t > \Sigma$ with a principal-aligned forced divisor and $\max(d_1,d_{i^*}) \ge 2$, in
$\mathcal{M}_r^Q$ without (N5$_r$) and without box-filling.
(c) $\kappa_j$ unbounded *together with* $t > \Sigma$ (no instance known; (SQ-$\kappa$) is needed only
there).
(d) The level-set bound sa-n4r identified — how many points of a lattice in a box can have $|N_i|$
within a constant factor of its minimum — which would close (b) by counting instead of by axiom.
(e) The constant between $1.2114$ and $1.9019$.

**(6) One-line version for the abstract.** *The $L[1/3,(8/9)^{1/3}]$ barrier is proved, conditional on
the model's Dickman heuristic, for single-lattice box sieves at every $r$, $t$, skew and smoothness
profile, and for special-$q$ chains of unbounded length and index under a chain-uniformity hypothesis
that real lattice sieving satisfies with equality — and at $L[1/3,(3/8)^{1/3}]$ without it. The regime
in which the sieved degree window exceeds the sum of two side degrees and a forced divisor is chosen
freely is covered only after the model is charged for the forced divisor's own smoothness; no known
algorithm lies in that regime.*

---

## CLAIMED RESULTS

**Adjudications.**

1. **Objection 1 (exception-set accumulation vs Lemma SQ-1): REFUTED.** (N2$^{SQ}$), like (N2$_r$), is
   imposed on all of $\mathcal{A}_j$; Lemma SQ-1's proof never counts (N1)-exceptional elements.
   D1's Proposition 2(2) assumes an axiom the model does not have. Lemma SQ-1 and Theorem SQ-1 stand
   as proved, under their stated hypotheses.
2. **Objection 1's residue, upheld and quantified: (SQ-U) is load-bearing.** The audit's
   $(4/9)^{1/3} = 0.76314$ is exactly $(8\theta/9)^{1/3}$ at $\theta = x_j/e = 1/2$, and its family
   sits there; the family additionally violates disjointness (D) (union $\approx E^{1/2}$ distinct
   elements) and has $\kappa = 0$ on both used sides. It refutes nothing and discovers nothing new.
3. **Theorem SQ-1$'$ ($\theta$-law), new.** With (SQ-U) replaced by $\theta := x_{j^*}/e$:
   $\ln\mathrm{Cost} \ge ((8\theta/9)^{1/3}-o(1))L$, and $((16\theta(1-\varepsilon/2)/9)^{1/3})L$ off
   the exceptional set. Verified numerically to 7 digits at $\theta = 1, 0.75, 0.5, 0.25$.
4. **Theorem SQ-1$''$ (chain-uniformity-free barrier), new and sharp.** With (SQ-U) **dropped**, using
   only the model's own (N2$^{SQ}$) via the saturation consequence (SQ-S) $e_j \ge (1-o(1))\hat u\ln\hat u$:
   $\ln\mathrm{Cost} \ge ((3/8)^{1/3}-o(1))L = (0.7211248-o(1))L$, extremal at $\theta = 1/3$,
   $\beta_{i^*} = \tfrac23e$, from $9\theta(1-\theta)^2c^3 = \tfrac12$ and
   $\max_\theta\theta(1-\theta)^2 = 4/27$. Confirmed by an assumption-free grid search
   ($c = 0.7211248$ at $\theta = 0.33333$, $b/c = 0.66667$) and by the branch table (switch at
   $\theta = 1/2$, where the two branches cross at $(4/9)^{1/3}$ exactly).
5. **(SQ-$\kappa$) is a genuine hypothesis.** $\kappa = d+1 \to \infty$ is reachable in
   $\mathcal{M}_2$ (D1 Prop 4(3)), verified exactly for $d = 2,3,5,8,13$ ($60/60$ points,
   $q^d \mid N_2(a)$), and at $\Sigma \asymp (n/\ln n)^{1/3}$ Lemma SQ-2(B)'s bound goes negative. But
   every such instance has $t = 2 \le \Sigma$ and is covered by the height-absorption route:
   $q^d \mid \mathrm{Res}(f_1,f_2) = f_2(1) = pNq^d$ forces $h_2 \ge n + d\ln q - d\ln2$, verified
   exactly in every row.
6. **Objection 2's mechanism (complement sieving): REFUTED, with a certificate.** The contested ratio
   used the ambient $\mathbb{Z}^t$ box as denominator (reproduced exactly: $1.08\cdot10^{-4}$,
   $1.23\cdot10^{-7}$, $1.25\cdot10^{-10}$). Inside the forcing lattice,
   $\mathcal{L}\cap\mathcal{B}(\mu A_1) \subseteq \Delta$ **exactly** for all $\mu \le \approx10^{7}$
   (Gram–Schmidt certificate on the rebuilt artefact; $\approx10^{22}$ sieved points, all with both
   norms zero). An algorithm leaving $\mathcal{L}$ loses the forced divisor and is covered by
   Theorem C1. **sa-highdeg's argument does need the algorithm to be inside a forcing lattice, and
   that is correct, not a limitation.**
7. **Objection 2's conclusion: UPHELD, for a different reason.** Theorem C(2)/(3) bounds $\lambda_t$
   and the product of the useful minima, not the shortest useful vector. D2's Theorem 1 is correct:
   rebuilt in exact arithmetic, a principal-aligned forcing lattice at the artefact scale has a useful
   (non-$\Delta$) vector at radius exactly $A_1$ with cofactor product $1$, against Theorem C(2)'s
   predicted $e^{+16.64}$, with the Minkowski product tight ($0 + 24.960 + 24.960 = (\Sigma-1)H$).
   This is sa-highdeg's own GAP G1. **"The $t>\Sigma$ artefact is degenerate" is established for
   generic ideals only**; the spotcheck's unqualified ACCEPT overstates the report, which hedges
   correctly in its §4 and §6.
8. **The fallback bound: arithmetically correct, and inverted in the review note.**
   $(1/\sqrt2-o(1))\sqrt{n\ln n}$ is **above** the $L[1/3]$ barrier by $n^{1/6}(\ln n)^{-1/6} \to \infty$
   ($1.605\times$ at 1024 bits, $4.519\times$ at $2^{20}$). It is a theorem of $\mathcal{M}_r^{Q+}$,
   i.e. it needs the added axiom (N5$_r$). D2's Theorem 2(3), graded `checked and correct` by its own
   verifier, gives the same constant in $\mathcal{M}_r$ with no added axiom under $t > \Sigma_{\max}$
   plus box-filling. D2's Theorem 2(2) (constant $1$) is indeed fatally wrong, as its verifier found.
9. **Correction to `paths/sa-n4r/REPORT.md` negative claim 6.** "The useful region genuinely contains
   $\approx E$ lattice points with $\hat u_i \le 1$" is unsupported: `out/n4r_params.log` records
   parameter consistency only and `scripts/n4r_params.py` performs no lattice-point count. Result 6 is
   contradicted by the §4.1 certificate for the generic artefact and should read "the model's
   inequalities do not forbid $E$".
10. **Procedural.** Both audit *verdict* files already contained much of this — `D1.verdict.md` FATAL 1
    states that D1 exhibits zero counterexamples to Theorem SQ-1, and FATAL 4 that its family has
    $\kappa = 0$ on both used sides. The review note's "two objections survive the lack of access"
    should have been checked against them.

**Not claimed.** I do not claim (N2) is derivable; I do not claim (N5$_r$); I do not claim the
$t > \Sigma$ principal-aligned case is closed; I do not claim Theorem F's $0.46224$ for $r > 2$; I do
not claim any constant above $1.2114$; I did not verify any external citation.


Cogentic papers: L[1/3] Las Vegas and L[3/4] deterministic factoring + deterministic QNR — audited twice
(P1, R2-C), no gaps found at audit depth; purely asymptotic (effective only for astronomically large N);
Lean not yet released.
