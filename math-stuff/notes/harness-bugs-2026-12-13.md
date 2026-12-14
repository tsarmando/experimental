# Harness review 2026-12-13: 12 silent-corruption bugs. Four fixed; retroactive impact assessed.

Full review (subagent, fresh eyes): paths/harness-review/REVIEW.md. This note records what I verified myself
and what it means for results already recorded.

## Verified myself, and the retroactive damage
**F4 — truncation cut the INSTRUCTIONS (worst).** `prompt[:MAXARG]` kept the head (problem + ledger + drafts)
and discarded the tail, which is where the task instructions live. I reconstructed the conjC r4 auditor
prompt: 9,429 (common) + 103,290 (drafts) + 41,759 (verdicts) = **154,478 chars against MAXARG 120,000 — 34k
cut from the end.** Consistent with **10 of 13 rounds reporting `lemmas_extracted: 0`**: the auditor never
received its "=== LEMMA ===" formatting instruction, so no lemma ever entered those ledgers.
*Scope limit I checked:* the conjC r4 **audit drafts** (D1/D2 — the ones that contested my special-q and
high-degree results) are prover calls whose prompts were ~12k, so **they were not truncated**. The truncation
hit the lemma-extraction and audit-consolidation stages, not those refutations. So r4's objections stand on
their own; what was lost is every conjC ledger entry.

**F1 — staged filenames collided.** My staging code used `Path(rel).name`, so
`paths/sa-highdeg/REPORT.md` and `paths/sa-n4r/REPORT.md` both became `REPORT.md` and the second overwrote the
first. The queued r5 re-audit would have audited sa-n4r while believing it was sa-highdeg. My bug, introduced
today, caught before it ran.

## Fixed (verified offline and end-to-end)
- **F4:** truncate the middle, keep head and tail. Unit-tested: a 154,526-char prompt now retains its final
  instruction (old code dropped it) and lands at 119,886.
- **F1:** stage as `path__with__separators.md`. Unit-tested (3/3 unique vs 2/3 before) and confirmed
  end-to-end with two deliberately colliding canaries — both read correctly, `pumpernickel` and `rutabaga`.
- **F3:** cache key is now sha256(prompt|model|files), not the log path alone. Previously a re-run with
  `--stage-files` would replay the stale no-files answer, and editing a direction changed nothing.
- **F2:** verifier, cross-verifier and auditor now receive the same staged documents as the prover. They were
  blind, which is why the r4 referee could not check the audit's citations.

## Not yet fixed (from the review; ranked)
F5 inline budget, F6 literal `=== LEMMA ===` separator fragility, F7 briefing log doubles inlines on re-run,
F9 `strip_round` deletes before confirming replacements exist, F10 batch indices can misattribute ACCEPTs,
F11 verdict regexes, F12 `AGY_FAILED` drafts counted toward rejection, F13 truncated ledger statements;
wasted-quota F8/F14/F15 (notably the `-low` fallback chain never reaches a Claude model, and r5 sat asleep
139 h with the queue blocked); cosmetic F16 and queue.sh log clobber.
`strip_round`'s regex itself was replayed against torsion's ledger and is sound — neighbours intact.

## Standing lesson
Six bugs were found by running the thing; these twelve by reading it adversarially with fresh eyes. Both are
needed. Every one of the twelve corrupts a verdict or a ledger silently — none crashes.
