# Agent brief (read this instead of long prompts)

Project: explore routes toward FACTORING ∈ P (open problem). Rigorous, honest, no hype.
Read PLAN.md (decisions + filters) and only the notes/review-*.md relevant to your task.

Rules
- Work only in your worktree/branch; commit there, message ending
  "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>". Don't push.
- Writing your own paths/<id>/REPORT.md is approved by the user (shell heredoc OK if Write is blocked).
- Token economy: run scripts as `python3 -I script.py > out/x.log 2>&1 && echo OK || tail -20 out/x.log`;
  read logs only on failure; grep/sed sources, never cat whole papers.
- Offload bulk reading / first drafts / adversarial critique to Gemini:
  `cd /tmp && timeout 900 agy -p "<self-contained>" --model gemini-4-neon-high --sandbox > <worktree>/gemini/<name>.txt 2>&1`
  then read only what you need. No project names or personal info in prompts. Gemini errs; weigh it.
- Final reply to the director: ≤150 words — verdict, sharpest statement, file paths. Details go in REPORT.md.

## When `agy` quota is exhausted (check with `agy -p "/usage" --output-format json`, 0 tokens)
Both agy pools can be empty for days. Then there is NO Gemini/second-family critique available. In that case
you must substitute for it yourself: after drafting, do a separate adversarial pass over your own draft,
assuming every step is wrong until justified and every citation wrong until checked, and fix or GAP-mark what
that pass finds. Say in your report that no independent-family check was possible.

## Verification independence (added 2026-12-11)
Record which model produced each draft and each verdict (.model files next to each output). A draft and its
verdict from the same model family is NOT independent verification — say so in your report. On 2026-12-11 a
Gemini verifier refuted three Claude-written GRH drafts with explicit counterexamples, including one claim the
director had already committed; and a cheaper cross-verifier disagreed with the careful per-draft verifiers in
both directions. Weight specific, counterexample-bearing verdicts above comparative summaries.
