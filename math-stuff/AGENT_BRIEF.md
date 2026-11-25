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
