# Problem: what does GRH for Dirichlet L-functions buy for integer factorization?

**Hypothesis now available (treat as a theorem for this run, and say so in every statement).**
GRH for Dirichlet L-functions: for every Dirichlet character χ mod N (N ≥ 1), all non-trivial zeros of
L(s,χ) in 0 < Re s < 1 lie on Re s = 1/2. (Announced 20 Nov 2026, Alpöge with Claude, Lean-formalized;
not yet refereed. Not available: Dedekind zetas of non-abelian extensions, Artin/automorphic L-functions.)
By Artin reciprocity this also gives RH for ζ_K(s) for every **abelian** K/Q (quadratic, cyclotomic, ray
class fields). It does NOT give it for non-abelian fields such as division fields Q(E[d]) of elliptic curves.

**Immediate consequences to use freely:** no Siegel zeros; least quadratic nonresidue mod p is O(log²p)
(Ankeny 1952), so deterministic QNR in polylog time; Chebotarev/prime-counting in abelian extensions with
square-root error terms; unconditional versions of the GRH-conditional class-group analyses
(Shanks N^{1/5}, Schnorr–Lenstra, Lenstra–Pomerance).

**Established context from earlier rounds (cite-level, in this repo).**
- Best rigorous factoring: Las Vegas L_N[1/3, 105] (Cogentic 2026, audited twice here, no gap found at audit
  depth). Its hardest machinery is a Siegel-zero-free hybrid smooth weight plus Stark/Landau–Page repulsion,
  built only to dodge Siegel zeros of Dirichlet L-functions. Heuristic GNFS: L[1/3, (64/9)^{1/3}].
- Deterministic: N^{1/5} polylog (Harvey; Harvey–Hittmeir). Within BSGS-over-Lehman-windows, N^{1/6} is
  blocked by a near-Sidon / Kővári–Sós–Turán counting argument (floor ≈ N^{2/11}).
- **Barrier (this repo, R2-A/conjC):** in the r-ring smoothness-sieve model M_r — covering Dixon, QS, GNFS,
  SNFS, MNFS and the rigorous L[1/3] construction, for any r = r(N) — every algorithm costs
  ln Cost ≥ ((8/9)^{1/3} − o(1)) n^{1/3}(ln n)^{2/3}, n = ln N. **This barrier assumes only the Dickman-ρ
  smoothness heuristic (N2_r); it never uses GRH, so GRH cannot weaken it.** Going below α = 1/3 needs
  ≥ L[1/3] sieved elements whose norms are smooth by algebraic identity rather than by chance.

**Targets (each is a separate, checkable claim).**
G1. Under GRH, give a rigorous Las Vegas factoring algorithm in L_N[1/3, c] with c substantially below 105 —
    ideally approaching the heuristic (64/9)^{1/3} ≈ 1.9230 — by replacing the Siegel-free machinery with
    direct GRH bounds. State the best c you can prove and where the remaining loss sits.
G2. Under GRH, improve the deterministic exponent below N^{1/5} (polylog QNR and unconditional class-group
    analyses are now available), or prove that the N^{2/11}-type floor and the Pollard–Strassen square-root
    barrier still apply under GRH.
G3. Decide whether GRH permits α < 1/3 at all: either exhibit a GRH-conditional construction with α < 1/3
    (it must evade model M_r — say exactly which axiom it violates and why GRH licenses that), or prove that
    GRH gives no sieve-model escape, i.e. that the R2-A barrier's axioms are all compatible with GRH.
G4. Audit the dependency: list precisely which steps of the Cogentic L[1/3] paper become unnecessary under
    GRH, and which of its lemmas need Dedekind zetas of non-abelian fields (hence are NOT discharged).
