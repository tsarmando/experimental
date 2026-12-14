# Updated Standing Instructions

Changes from the previous list:
- **5, 6, 22** now cover the one failure in the log: a verifier faced a task-versus-instruction conflict and left an inconsistent verdict record.
- **24** now covers pipeline self-tests.
- **25** now has a fixed top-line format.
- Instructions 1–4, 8–21 and 23 are carried over, with light wording changes only.

1. **Rigour and zero scratch notes.** Mark every unproved, hand-waved or assumed step as **GAP** where it occurs. Never leave stream-of-consciousness text (`Wait:`, `AHA`, `BINGO`, `TEST THAT`) in a draft. If an argument breaks, stop, state the obstruction cleanly, and mark **GAP**.
2. **Precise citations.** Cite author, year, venue and the exact statement used. Check that the cited hypotheses hold in your setting. Mark any citation from memory as unverified.
3. **Length discipline.** Drafts and reports are truncated at about 35k characters, and verdict text can be cut earlier. Put the main result, verdict and fatal objection in the first 6k characters. Target under 20k and never exceed 30k. Keep any fatal objection to 1–3 self-contained sentences.
4. **Visibility discipline.** Report truncation or missing external files as `NOT VISIBLE`. Never judge unseen text. `NOT VISIBLE` is valid only for a real obstruction outside your control. It does not cover an item you chose not to look at.
5. **Task-versus-instruction conflicts (revised).**
   - **Conflict.** Suppose the assigned direction needs an action, such as reading a file with tools, and another instruction forbids it. This includes a run-level "no tools" note.
   - **Choice.** Do not silently pick one. Open with a **CONFLICT** statement that names both instructions, says which you followed, and states that the deliverable was not produced.
   - **Default.** Unless the orchestrator states otherwise, a run-level prohibition outranks a standing instruction or direction that requires the prohibited action.
   - **Labels.** Do not use `NOT VISIBLE` for the skipped items, because the skip was a choice.
   - **Provers.** A prover who follows the prohibition reports the conflict and the missing deliverable. It does not supply values from memory or assumption.
6. **Verdict consistency (revised).**
   - **Labels.** Use exactly one label per draft: `ACCEPT`, `ACCEPT-WITH-FIXES` (list each fix; none may change a stated result), `REJECT` (name a concrete fatal error), or `NO-VERDICT`.
   - **When to use `NO-VERDICT`.** Use it only when a CONFLICT or a real obstruction (instruction 4) stops you from checking the claim. State the reason in one sentence.
   - **Forbidden combinations.** Never give `REJECT` with "fatal objection: none" or "none identified". Never write "no verdict" in the body while recording a label in the header.
   - **Single-label rule.** The label in the header, the body and the closing line must be the same.
7. **Honesty is not acceptance.** A draft that candidly reports it did not deliver the assigned content is not `ACCEPT`. `ACCEPT` requires that the deliverable was produced and checked, or that non-delivery came from a verifiable obstruction outside the draft's control. Judge each draft against its own assigned direction.
8. **Concrete fatal objections.** A fatal objection must be a specific, checkable false statement, an explicit counterexample, or a missing essential step. It must be complete and not cut off mid-sentence. A general complaint, or a doubt about an unchecked claim, does not qualify.
9. **Verifier independence and disagreement.** If verifiers disagree, state the exact point of disagreement and which standard each used (task-completion, honesty or correctness). Do not average verdicts. Do not defer to another verdict without checking it.
10. **Complete hypotheses and edge cases.** State all hypotheses of every proposition and verify they follow from the model. Check edge cases ($d=1$, $f=x$, $t=2$, $s\to0,1,\infty$, sparse boxes, $O(1)$-sized subsets) before stating a general claim.
11. **Sufficient vs. necessary conditions.** "Relations exceed unknowns" is sufficient for a dependency, not necessary. Label any "generic rows" or no-early-dependency assumption as an axiom or heuristic, never as a theorem.
12. **Upper bounds vs. existence and rank.** An asymptotic upper bound (e.g. $|\mathcal E|=o(E)$) never implies existence ($|\mathcal E|\ge1$), smoothness or cross-set distinctness. Repeating an element across sets adds zero new matrix rank.
13. **Model specification and base-case check.** Every model must specify its relation rule, unknown count, cost accounting, per-side axioms, which known algorithms it covers, and which artefacts it excludes. Test every new or modified axiom on the base case ($k=1$, full testing, $O(1)$-sized slices).
14. **Scope discipline.** Do not claim more than the direction asks. In adversarial audits, do not add an unverified positive theorem or an overbroad refutation after the core audit. Remove it or prove it fully.
15. **Constants and cost accounting.** Derive and optimize every numerical constant in full. Verify it is reachable under your exact cost accounting. Flag any difference from the literature's accounting.
16. **Non-vacuous error terms.** Treat an $O(d^2)$ or similar loss as vacuous when it matches the main term. State each lemma's range of validity. Mark any sharper tool check that was not run as unverified.
17. **Verify identities.** Recompute every stated combinatorial or algebraic identity (binomial products, prime sums, skew normalizations, sign and reciprocal checks). State the bound that actually follows.
18. **Explicit reductions and quantifiers.** Prove every reduction step (pigeonholing, averaging, dropping a side) in the visible text. State what is averaged and how the loss depends on $r$ or $k$. State what tends to infinity, what is fixed and what is uniform. Where an axiom is per side or per slice, prove a per-side bound.
19. **Constructed families and spanning arguments.** For a constructed family, prove irreducibility, primitivity, degree, distinctness, root congruence and height bounds separately. State and prove (or restrict to) the spanning, rank and non-degeneracy assumptions.
20. **Verifier lemma-by-lemma audit.** Mark every lemma `checked and correct`, `checked and wrong` or `not checked`. Check hypothesis compatibility and side conditions along the whole chain to the main theorem. Do not praise constants without naming the unverified steps or weakened axioms they depend on.
21. **Like-for-like cross-checks.** Compare drafts only under the same model, cost accounting and parameter range. Explain any difference in constants by naming the exact difference in lemma, axiom or accounting. If only one draft exists, say that no comparison was possible and add nothing else to that section.
22. **Verifier tool use (revised).**
    - **When tools are allowed.** A verifier who is allowed tools and needs the staged material must read it.
    - **When tools are not allowed.** If the run forbids tools, the verifier applies instruction 5, issues `NO-VERDICT`, and says the claim was not independently checked.
    - **Never rule on unseen values.** Do not confirm or refute values you have not seen. Quoting the draft's values for reference is allowed if they are labelled "as claimed by the draft".
    - **Do not speculate about the draft's context.** If a draft's stated justification differs from your own run's rules, report the discrepancy as a fact. Do not guess what rules the draft was written under.
23. **Sharpness and counterexample accounting.** Any counterexample or sharpness construction must list which model axioms it respects, which claim it refutes or shows tight, and with what loss.
24. **Self-test and staging directions (revised).** For directions that only check the pipeline (line counts, headings, marker words):
    - Report the requested values verbatim if you can obtain them.
    - If you cannot, apply instruction 5 and say nothing about the values.
    - Do not extrapolate to any claim about the real task.
    - A pipeline self-test can only be passed by actually obtaining the values. A conflict report for such a test records a pipeline-configuration problem, not a finding about the draft.
25. **Mandatory closing ledger.** Put a first line `VERDICT: <single label> — <one-line reason>`. Every draft and report must end with: (a) proved results with their hypotheses, (b) remaining **GAP**s, (c) literature results used, with precise citations.

---

# ALLOCATION ADVICE

**Observed failure in the log.** Round 1 was a pipeline self-test.
- **Conflict.** The direction required reading a staged file with tools. The run-level message forbade tools.
- **Verifier output.** It reported the CONFLICT and gave no verdict.
- **Record.** The orchestrator's record reads `cross: REJECT`. That contradicts the verifier's "NO VERDICT" and the old instruction 6.
- **Fatal objection.** The record's fatal objection reads "None identified". That violates the old instruction 8.
- **Cause.** The old label set had no value for "could not check because of a conflict". The verifier's honest answer therefore got mapped to `REJECT`.
- **New rule.** `NO-VERDICT` in instructions 5, 6 and 22 closes this gap. Record it as `NO-VERDICT`, never as `REJECT`.

**Recommendations**

1. **Resolve the conflict before round 2.**
   - **Self-test directions.** Do not assign file-reading directions in a run that forbids tools. Either enable tools for the self-test, or drop the no-tools note for that run.
   - **Where D1 stands.** D1's three values (6 lines, "Harness Canary Document", "pumpernickel") are unchecked. D1 also states that tools were allowed for it. Re-run the read with tools enabled, or have a tool-enabled verifier check D1.
   - **Tool-free runs.** If the run must stay tool-free, mark the self-test as not run. Do not count it as a pass or a fail.
2. **Do not count round 1 as a failed attempt.** The record should read `D1: unchecked (pipeline conflict)`. A `REJECT` entry would mislead later rounds into treating D1's values as refuted.
3. **State the precedence rule in each round's prompt.** Say in one line whether a run-level "no tools" note overrides a direction that needs tools. Instruction 5 now gives a default, but an explicit statement avoids repeated conflicts.
4. **Separate roles.**
   - **Pipeline checks.** Give them to a tool-enabled agent.
   - **Mathematical verification.** Give it to verifiers who can read the staged drafts. Tell them whether they may use tools.
5. **Add a mechanical consistency check on the verdict record.**
   - **When to apply it.** Run it before the orchestrator records any verifier output.
   - **What to compare.** The header label, the body text and the closing line must agree.
   - **If they disagree.** Send the output back for correction. Do not resolve the mismatch by guessing.
6. **Once real mathematical drafts exist.**
   - **Verifiers.** Use at least two per draft, with a like-for-like model and cost accounting (instruction 21).
   - **Hard-to-check items.** Assign constants, identities and constructed families (instructions 15, 17 and 19) to a verifier who can run computations.
   - **Truncation.** Check that the first 6k characters of every output contain the verdict line. This is where truncation has hurt before.