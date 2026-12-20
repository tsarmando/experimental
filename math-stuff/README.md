# Factoring in polynomial time — an exploration log

**What this is:** six weeks of agent-driven exploration of routes toward proving that integer factorization
is in polynomial time. It is a knowledge dump, not a paper. **No novelty is claimed for anything here.**
Integer factorization in polynomial time remains open, and nothing in this repository changes that.

**Why it might be worth your time:** nine approaches were pushed to the point of a precise obstruction, two
barrier arguments have machine-checked cores you can verify without trusting a word of this, and the failure
record — including the harness bugs that silently corrupted results, and the author's own wrong calls — is
kept in full. If you have more compute and more patience, the open problems in §4 are stated precisely enough
to pick up.

## 0. Provenance and honesty statement

- The direction, constraints and review priorities were set by a human. **The mathematics was produced by AI
  agents** (Claude and Gemini models, plus the Antigravity CLI), orchestrated in a loop modelled on
  [Cogentic](https://arxiv.org/abs/2609.40324).
- A Claude model acting as director hand-verified the load-bearing steps of every result reported as real,
  and formalized the central counting arguments in Lean 4.
- **No part of this has been reviewed or understood by a human domain expert.** Treat every mathematical
  claim as unreviewed.
- **No literature-priority check was performed for most of the six weeks** (see §3). Where results are
  "folklore-adjacent" we say so; where we do not know, we say that instead of claiming novelty.
- Claims are labelled throughout: *machine-checked*, *hand-verified*, *conditional on a stated heuristic*,
  *unverified*, or *withdrawn*. Several results were withdrawn after adversarial review — those notes are
  kept, not deleted.

## 1. The two walls, and where they sit in the literature

Every approach explored terminated at one of two recognized open problems. **A literature orientation check
was run late (2026-12-20) and deflated both results. Read these statuses before the claims.**

### Wall I — integer τ
Factoring in P via short straight-line programs is equivalent (up to O(log X)) to constructing, in polynomial
time, an integer of polylog SLP length whose prime divisors are dense near √X. Every known construction is
algebraic-group torsion — "multiply a point, test for the identity".

*What was obtained:* an unconditional bound showing those constructions are too weak for the multiplicative
group, the p+1 torus, and elliptic curves averaged over curves, with a sharp exponent.

**Literature status — mostly already published, and the published versions are sharper:**

| Ingredient | Status |
|---|---|
| Curve count with given trace | **Known** — Deuring (1941) via Schoof (*JCTA* 46, 1987, Thm 4.6) and Lenstra (*Ann. of Math.* 126, 1987, §1.5 p.655) |
| Class-number size bound | **Known** — Lenstra Prop (1.8) p.656; **his bound is sharper than ours** |
| The two combined | **Known** — Lenstra Prop (1.9)(a) p.657 |
| "Simplex" smooth-number bound | **Known** — Ennola (1969), Granville (*Aequationes Math.* 41, 1991); Granville MSRI 44 (2008) eq. (1.24) is **sharper**, with matching lower bound |
| The exponent we land on | **Known** — Granville eq. (1.14), Ψ(x, log^A x) = x^{1−1/A+o(1)} |
| The *direction* (an upper bound on success) | **Not located.** Lenstra (2.7) bounds it from *below*; Pomerance (1987) and Barbulescu–Jouve (*Acta Arith.* 213, 2024) bound *runtime* under hypotheses; Pomerance–Shparlinski (ANTS-V) excludes the polylog range. Galbraith, *Mathematics of Public Key Cryptography* §15.3 p.331, asserts the non-polynomiality **without proof** |

So the honest description is: **a textbook assertion made rigorous, assembled from published lemmas.** Two
steps could not be placed (a gcd-weighted class-number average, and the quantitative exponent in a factoring
context); we read that as *not located*, not *new* — a specialist could likely assemble both from Lenstra §1
and Granville (1.24).

### Wall II — smoothness by construction
Beating exponent 1/3 in an NFS-type sieve requires ≈L[1/3] sieved values that are smooth *because of an
algebraic identity*, not by chance. Small-characteristic discrete log has such identities; for each
ingredient they use, a theorem says the integers lack it.

*What was obtained:* a lower bound inside a formal model of smoothness sieves, **conditional on the Dickman-ρ
heuristic**, with scope priced after three revisions.

**Literature status — there is published prior art with the same constant:**

| Claim | Status |
|---|---|
| Lower bound for NFS and its variants | **PRIOR ART.** Zhu, Lv & Liu, "On the complexity formulae of the number field sieve and its variants", *Designs, Codes and Cryptography* **94**(3), 2026, DOI [10.1007/s10623-025-01788-5](https://doi.org/10.1007/s10623-025-01788-5) — L(1/3, (32/9)^{1/3}), **the same constant** as our Theorem A, via the same "sieving space ≥ relations needed" shape. Title/authors verified via Crossref; **abstract only (paywalled), models not compared.** Must be obtained before anyone calls our work more than an independent re-derivation |
| Resultant/height obstruction | **Known** — Coxon, arXiv:1109.6398 §2.1.2; arXiv:1412.6011 Lemma 3.1 (not in Murphy, as we had guessed) |
| Murphy's α accounting | **Known and rigorous** — Barbulescu–Lachand, *Math. Comp.* 86 (2017). This closes a GAP we had carried |
| Special-q does not change the exponent | **Known** — Pollard's lattice sieve with Bernstein–Lenstra, LNM 1554 §6.5. Our independent finding agrees |
| Coppersmith MNFS constant (1/3)(92+26√13)^{1/3} = 1.901884 | **Verified in print** — LNM 1554, Buhler–Lenstra–Pomerance p.52 and Lenstra–Lenstra–Manasse–Pollard p.41. Our model reproducing it exactly is a *calibration*, which is the useful reading |
| "L[1/3] is optimal" as a general theorem | **Not found** |

Three independent routes converged on the same condition for a breakthrough — the sieve side, the
small-characteristic side, and the GRH side. That convergence is the most robust thing here, and it is not
a priority claim.

**Caveat on all of the above:** these citations were gathered by an AI agent reading papers, with page and
theorem numbers. They have *not* been checked by a human against the physical sources. Two or three spot
checks by someone with library access would convert "agent reports" into "verified", and the Zhu–Lv–Liu paper
needs to be read in full by someone, not skimmed from its abstract.

## 2. What you can check without trusting us

**Lean 4 + Mathlib, 11 theorems**, in `lean/TorsionLean/TorsionLean/`:

```bash
export PATH=$HOME/.elan/bin:$PATH
cd lean/TorsionLean && lake exe cache get && lake build
lake env lean TorsionLean/Links.lean      # the drift-proof links
grep -rc sorry TorsionLean/*.lean         # all zero
```

Covering the torsion barrier's counting core (`Core.lean`, `SimplexBound.lean`) and the sieve barrier's
counting core (`BarrierPigeonhole.lean`, `DickmanLogBound.lean`, `BarrierOptimisation.lean`). Every theorem
depends only on `[propext, Classical.choice, Quot.sound]`.

`Expected.lean` restates each claim importing *only* Mathlib — never the proofs — and `Links.lean` proves the
real proof constants inhabit those statements. So statement drift is impossible by construction rather than
caught by eye. Perturbing a constant (16 → 17) or a binomial coefficient makes the link fail, so the checks
have teeth. **Caveat:** these are abstract finite statements with the deep analytic inputs as explicit
hypotheses; one carries a `ρ ≤ 1` hypothesis whose Lean witness is outstanding (the real Dickman function
satisfies it — `notes/spotcheck-sa-lean-link.md`).

## 3. Honest limitations

- **Conditional, not unconditional.** Wall II's bound assumes the model's Dickman-ρ smoothness axiom. Wall I's
  main result is unconditional; its fixed-curve case is not.
- **Literature position largely unverified.** `paths/lit-*/` holds the orientation checks that were finally
  run; where they say NOT FOUND, that means "we looked and did not find it", not "it is new".
- **Verification independence is uneven.** For long stretches `agy` quota was exhausted and Claude models both
  wrote and reviewed. Where cross-family review did happen, it rejected work with explicit counterexamples —
  including claims the director had already accepted.
- **The harness corrupted results silently.** ~15 bugs, none of which crashed: prompt truncation that removed
  the *instructions* (ten rounds reported zero lemmas as a result), text-only agents unable to read the files
  they were told to audit (so two audits attacked a paraphrase), failed calls recorded as verdicts, a stale
  cache key. See `notes/harness-bugs-2026-12-13.md` and `paths/harness-review/REVIEW.md`.
- **The director was wrong repeatedly, always in the flattering direction**, and each time was caught by
  adversarial review rather than by self-inspection: `notes/refutation-factor2-transfer.md`,
  `notes/review-conjC-r4-audit.md`, `notes/spotcheck-sa-scope.md`.

## 4. Open problems, stated for someone who wants to continue

1. **Wall I:** a uniformly constructible integer with polylog SLP length whose prime divisors are dense near
   √X. Even beating algebraic-group torsion would be new. (`paths/P3-slp-factorial/`, `paths/R2-B-*/`)
2. **Wall II:** any Z-algebra presentation in which ≈L[1/3] small elements have norms smooth by algebraic
   identity. Cyclotomic and Aurifeuillian factorizations give constant-factor gains only —
   measured in `paths/R3-forced-splitting/`.
3. **The level-set bound:** how many lattice points in a box can have |norm| within a constant factor of its
   minimum? Would settle the high-degree sieve regime by counting instead of by adding an axiom.
4. **The constant gap** between the proved 1.21141 and the in-model achievable 1.9018836 (which is exactly
   Coppersmith's MNFS constant, recovered once linear algebra is charged at exponent 2).
5. **Fixed-curve ECM barrier**, unconditionally, for all A — reduced to a single smooth-group-order count.
   Note the 2026 GRH announcement does *not* discharge it: that covers Dirichlet L-functions, i.e. abelian
   extensions, and the division fields Q(E[d]) are not abelian (`notes/grh-impact.md`).

## 5. Methodology — probably the most transferable part

For anyone building an agentic mathematics loop, `docs/` and `notes/` contain measurements rather than
opinions:

- **Thinking tokens were 66% of all consumption** (measured: 1.76M tokens over 16 calls, 1.17M of it
  thinking). Effort level dominates prompt size — the opposite of the usual advice. See the `agy-quota`
  notes in `notes/`.
- **Every harness bug corrupted a verdict silently; none crashed.** A loop that decides what is true needs
  its plumbing audited adversarially, not just exercised.
- **Statement audits matter more than proof checking.** A machine-checked proof of a weakened statement
  borrows credibility it has not earned. The `Expected`/`Links` pattern (learned from
  [kzoacn/math](https://github.com/kzoacn/math)) makes drift structurally impossible.
- **A local 8B prover went 0-for-1 on research lemmas; frontier models went 2-for-2** on the same lemmas,
  first attempt. `notes/leanverify-pilot.md`.
- **An independent verification of someone else's Lean claim**, including a hand-retyped statement link:
  `notes/ecdlp-verification-2026-12-16.md`.

## 6. Layout

```
STATUS.md          current state of both walls, with every hypothesis priced
SURVEY.md          consolidated survey of the first two rounds
PLAN.md            round-by-round decisions
notes/             director reviews, spot-checks, refutations, withdrawals
paths/<id>/        per-approach reports, scripts and outputs
runs/<id>/         the Cogentic-style loop: problems, directions, drafts, verdicts, ledgers
lean/              Lean 4 formalizations (see §2)
tools/             the loop harness, quota handling, leader failover
docs/FAILOVER.md   Claude→Gemini orchestration handoff design
sources/           links + fetch script for third-party papers (not mirrored)
```

Each approach was developed on its own branch (`path/*`, `prove/*`, `verify/*`, `lit/*`), all merged. Commit
history is intact and includes the reversals.

## Licence

Our own material: see `LICENSE`. Third-party papers are not redistributed here; `sources/README.md` records
their licences and attribution.
