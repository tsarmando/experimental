# Director review — P2 dlog-transfer (round 1)

Verdict: **dead as standalone; residue merged into P3.** Branch path/P2-dlog-transfer @ c2b1a22
(scripts/, out/, gemini/). Note: the agent's REPORT.md write was blocked by the harness; this review
records the substance in the director's own words.

Key finding (accepted): the descent *tree* is not the bottleneck — Cogentic's L[1/3] ladder already has
depth O(log log N). The bottleneck is per-node success probability (ρ(u) ⇒ L[1/3]). Small-char collapse
comes from three features, each of which fails over Z at the level of a theorem:
- F1 additive Frobenius ("power = substitution"): a↦a^N is a ring endomorphism of Z/NZ iff N prime;
  impossible for D>1 in char 0.
- F2 fixed locus = polynomial-size factor base: Mazur–Merel / fixed points of x^k, CM, Lattès maps lie
  in fields of growing degree.
- F3 large constant field + small monodromy (measured: X^{p+1}+BX+B splits w.p. ≈p^{-3} in F_{p^4} vs
  1/(p+1)! random): Z has no large constant field; Hilbert irreducibility makes split specialisations thin.
- Any "implicit Frobenius mod unknown p" relation is itself a gcd event ⇒ reduces to group-order methods (P4).

Literature: no credible heuristic L[α<1/3] for general factoring or prime-field DLP.

Experiment E1: squaring-tower SLPs with all-integer roots — 16 roots at depth 4 (s=67405, verified),
none at depth 5 for s ≤ 1e9. Gemini claims depth 5 ⇔ open size-16 ideal PTE (record size 12) —
UNVERIFIED, forwarded to P3.

Director caveat: E1 finds *many* roots, but Lipton-style factoring needs *dense* roots (∏_{i≤n}(x−i),
n ≳ p^{1/2}); the PTE/many-roots line is relevant only as a lower-bound probe for SLP length.
