# Plan — round 1 (2026-11-25)

## Starting point
Cogentic (Google Research, posted 2026-11-25, unreviewed) claims:
- Unconditional Las Vegas factoring in L_N[1/3, 105] (rigorous NFS-type; 2 random number fields,
  Siegel-free smooth weights, descent ladder, Chebotarev square certification).
- Deterministic factoring in L_N[3/4, o(1)]; deterministic QNR in L_p[1/2].
- DLP in F_{p^n}, fixed p, in (pn)^{o(log n)} (sub-quasi-polynomial) via Frobenius-pencil descent.
P would need α = 0 *and* polylog exponent: L[1/3] → poly is a huge gap. The only precedent
for collapsing an index-calculus to quasi-poly is small-characteristic DLP, which relies on
Frobenius / subfield structure that Z lacks.

## Paths (round 1)
| id | path | question |
|----|------|----------|
| P1 | audit | Are the L[1/3] and L[3/4] papers sound at their load-bearing lemmas? (Everything else may build on them.) |
| P2 | dlog-transfer | What exactly makes small-char DLP quasi-poly, and is there any integer/Z/NZ analogue (auxiliary rings, elliptic/CM presentations, cyclotomic towers) giving α < 1/3 or a descent with shrinking factor? |
| P3 | slp-factorial | Short straight-line programs for m!, ∏(x−i), or polys with many integer roots ⇒ factoring (Lipton, Shub–Smale τ). State of the art, barriers, small computational searches. |
| P4 | group-orders | Reductions factoring ⇐ φ(N), λ(N), class numbers h(−4N), #E(Z/NZ), Jacobi without factoring…; generic-ring lower bounds (Aggarwal–Maurer, Jager–Schwenk) as barriers; which non-generic info a poly algorithm must exploit. |
| P5 | lattice-structural | Coppersmith/partial-information, Schnorr-style lattice factoring (and why it failed), sums of squares / representation methods, deterministic Hittmeir–Harvey line. Prune or promote. |

Each agent: survey → precise obstruction → concrete candidate ideas → small experiments
(Python) where checkable → adversarial critique from Gemini (`agy`) → verdict + next steps.

## Decisions after round 1 (2026-11-25)
Reviews: notes/review-P{1..5}.md. All path branches merged into master.

| path | verdict |
|---|---|
| P1 audit | L[1/3] plausible, no fatal error at audited steps; 3 lemmas unchecked. Buys rigour, not α. |
| P2 dlog-transfer | Dead standalone: additive Frobenius / rational fixed locus / large constant field all fail over Z by theorem. |
| P3 slp-factorial | Long-shot; reduces to a τ-type wall. Lead (quadratic compositions) collapses via Chebotarev averaging to: max # of Q-irreducible factors of a length-L SLP polynomial. |
| P4 group-orders | Filter only. Factor-revealing invariants are divisor sums; no known barrier excludes P. |
| P5 lattice-structural | Closed. Deterministic exponent ladder converges (N^{1/5}; N^{1/6} blocked in BSGS-over-Lehman). |

Filters for any new idea (from P2/P4/P5):
1. Must cheaply produce Ω(log N) bits about p (known methods: O(log N/log log N)).
2. A relation true mod p but not mod N is already a gcd event ⇒ "implicit Frobenius" = group-order method.
3. Per-node smoothness probability, not tree depth, is the index-calculus bottleneck.

Honest status: no path points at P. Round 2 targets the two places where a *real* result is possible:
a barrier theorem for the NFS family (why α = 1/3), and the factor-count τ question; plus finishing the audit.

## Round 2
| id | path | question |
|----|------|----------|
| R2-A | nfs-barrier | Define a formal model of "two-ring homomorphism + smoothness" sieves (covers QS, NFS, MNFS, TNFS, Cogentic). Prove α ≥ 1/3 within it, or exhibit the exact assumption whose violation would allow α < 1/3. |
| R2-B | tau-factor-count | Max number of Q-irreducible factors (and distinct integer roots) of a polynomial with an SLP of length L: known bounds, experiments for small L, verify arXiv 2610.28338. |
| R2-C | audit-2 | Check L[1/3] Lemma 3.6, Prop 2.4, Lemma 4.3; L[3/4] Prop 9.3→Sec. 10 and Lemma 6.3. Check whether the Cogentic Lean formalizations are released (→ Lean install). |
