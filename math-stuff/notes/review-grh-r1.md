# Director review — grh round 1: FIRST REAL CROSS-FAMILY CHECK, and it cost me a claim

Provenance (this is the point): drafts D1, D2, D4 by **claude-opus-5-5-high**, D3 by gemini-4-carbon-high;
**all four per-draft verdicts by Gemini** (neon-high / carbon-high ×3); cross-verdict gemini-carbon-medium.
So Claude wrote, Gemini judged — the independence I have been flagging as absent since 12-04.

**Result: all four drafts REJECTED**, three with explicit counterexamples from Gemini:
- D2 (G2, deterministic exponent): Theorem 2 **false as stated**, cost-0 counterexample; proof breaks in two
  parameter regimes even after restriction.
- D3 (G3, α < 1/3): explicit counterexample to its Theorem 3(2) and Proposition 1. *Note:* this was the
  Gemini-written draft, rejected by a Gemini verifier — so the rejections are not simply inter-family bias.
- D4 (G4, Cogentic dependency audit): Claimed Result 3 **false at d = 2** by counterexample, **unproved for
  Galois K/Q of degree ≥ 3**; Lemma 4's runtime also refuted.

**Consequence for something I had already committed.** D4 asserted the *opposite* of sa-grh-g1 on whether
§5's square certification needs non-abelian L-functions. On 12-05 I had accepted sa-grh-g1's correction and
rewritten notes/grh-impact.md to state flatly that Dirichlet GRH **does** discharge §5. Gemini's verdict
refutes D4 at d = 2 (supporting "discharged" there) but leaves degree ≥ 3 **unproved either way**. So my flat
claim was unjustified; it is now marked CONTESTED, with the d = 2 end supported and degree ≥ 3 open.
Two Claude drafts contradicted each other on this and I had taken the first one at face value.

**Internal disagreement among the Gemini verifiers, worth noting.** The cross-draft verifier (carbon-medium)
marked D2 and D4 ACCEPT while the per-draft verifiers (carbon-high) found FATAL errors in both. I weight the
per-draft verdicts higher: they are specific and carry concrete counterexamples, whereas the cross-verdict is
a comparative summary on a cheaper model. This is itself a caution about the pipeline — "accepted_drafts"
requires both to agree, so the conjunction is doing real work, but a cheaper cross-verifier can disagree with
a more careful one in either direction.

**What this does NOT touch.** The two results I verified by hand and in Lean are untouched by these
rejections: the ECM torsion barrier (Wall I, sharp, two Lean lemmas) and the sieve barrier's counting core
(Wall II, nine Lean theorems). Neither depends on GRH. The sa-grh-g1 figure "105 → ≈22" was always labelled a
calibrated optimisation rather than a theorem, and nothing here confirms or refutes it.

**Standing priority for 12-12 when Gemini's weekly pool returns:** put the sa-specialq and sa-highdeg
arguments — the ones that let me drop the κ ≤ Σ/t condition — through Gemini verification. Those are the
largest Claude-only claims still carrying weight in STATUS.md.
