# Director review — conjC r4: Gemini audits refute parts of BOTH Claude-only results. Reverting two claims.

Provenance: audit drafts D1, D2 by **gemini-4-carbon-high** (auditing Claude-written work — the independence
I had been promising); verdicts also gemini-carbon-high, so draft/verdict are same-family there.

## A flaw in MY harness, which limits how much the audits establish
I wrote audit directions saying "verify or refute paths/sa-specialq/REPORT.md ...", but `run_round.py` sends
**text-only prompts with no file access** (`--sandbox`, tools disabled). So the auditors could not read the
documents they were auditing. D2's verdict states this outright: the manuscripts "are NOT VISIBLE in the
prompt and cannot be read under the no-tools constraint". D1 likewise marks all unseen verbatim text
NOT VISIBLE. **The auditors attacked my paraphrase, not the actual proofs.** That is my design error, and it
means these are not clean refutations. Both audit drafts were themselves REJECTED by verifiers for fatal
errors in their own theorems, so there is a regress here, not a settled answer.

## But two objections are structural and survive the lack of access — I checked them myself
**1. Complement sieving (sa-highdeg).** This was attack (ii) I explicitly asked about: can an algorithm avoid
Δ and sieve the complement? **Yes.** Δ = f₁f_{i*}·Z[x]_{<t−Σ} has rank t − Σ inside rank-t coefficient space,
so it occupies a vanishing fraction of the box — I computed |Δ ∩ box|/|box| at t = 4..7: 1.1e-04 at A = 10
down to 1.2e-10 at A = 1000. Sieving B \ Δ loses essentially nothing. The double-vanishing **Lemma itself is
confirmed** (Gemini confirms it; I verified it numerically 12/12 earlier) — but the *conclusion drawn from it*
does not follow. Minkowski constrains the minima of a forcing lattice; it does not stop an algorithm that
sieves the box and simply avoids a thin sublattice. **sa-highdeg's "the artefact is degenerate" is not
established.** Gemini offers a weaker replacement: ln Cost ≥ c·√(n ln n) for t > Σ_max (c = √2, 1 or 1/√2) —
a real bound, but far below the L[1/3] barrier, and its own Theorem 2(2) was found fatally flawed.
**2. Exception sets accumulate (sa-specialq).** (N1_r) permits o(E_j) exceptions *per lattice*; across k
lattices those sum to ≥ k, which Lemma SQ-1's "collapse to one application with E = Σ_j E_j" does not account
for. Gemini exhibits a family with k ~ 9Q²/(8 ln Q) lattices lowering the per-lattice constant from
(8/9)^{1/3} = 0.96150 to **(4/9)^{1/3} = 0.76314**. It also shows κ_j = O(1) is a genuine extra restriction
(an explicit family reaches κ = d + 1 → ∞), and that SQ-R fails to give (N1)'s ln A_j → ∞ at E_j = 1.

## Director decision: revert both claims
On 12-08 I dropped the κ ≤ Σ/t side condition from STATUS.md on the strength of these two Claude-only
results. **That is reverted.** Not because the refutations are established — they are not, given the access
flaw — but because the *support* for dropping the condition is no longer adequate, and I have already been
wrong once this month in exactly this direction (the 12-05 κ ≤ Σ/t statement itself, and the factor-2
transfer before that). Wall II returns to: barrier proved for single-lattice sieves; multi-lattice/special-q
and t > Σ **contested, with specific counterexample families on the table**.

The caveat I kept attaching to those results — "both agents are Claude, this is not independent-family
confirmation, it goes to Gemini on 12-12" — was the right caution, and the audit vindicated it.

## Actions
1. STATUS.md reverted (below).
2. Harness fixed: audit-type directions must inline the text to be audited; `run_round.py` cannot read files.
3. grh r2 failed outright — I queued `grh:2` without writing `directions_r2.json`. My error.
