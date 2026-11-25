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

## Decisions
(director fills in after reviewing round 1)
