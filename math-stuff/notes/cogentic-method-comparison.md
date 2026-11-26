# Cogentic method (arXiv 2609.40324) vs. our rounds 1–2

Cogentic loop (§2): orchestrator plans directions → summarizer writes an individual briefing per prover →
provers draft in parallel → each draft checked by an adversarial verifier alone AND by a cross-draft
verifier (accept only if both pass; "every step wrong until justified, every citation wrong until checked")
→ record (attempts + the objection each failed on) and verified ledger (lemmas extracted by an auditor,
re-verified in isolation; also records excluded dead ends) → process advisor reviews logs across rounds
and tunes instructions. Literature reviewers at start and on stalls. On success: comparator → formal
writer → paper verifier. Budget O(100)–O(1000) Gemini calls per problem. Orchestrator/advisor are
forbidden mathematical opinions (can't call directions promising/dead).

| Cogentic | Ours (rounds 1–2) | Gap |
|---|---|---|
| Direction = a specific claim (bound, constant, construction, counterexample) | Broad "explore path X" surveys | Targets too vague to verify or close |
| Separate adversarial verifiers, per-draft + cross-draft | Agent self-critique via one Gemini call | Weaker verification |
| Verified ledger: lemmas re-verified in isolation; dead ends recorded | Director reviews in notes/ | No reusable, independently checked lemmas |
| Summarizer briefings, different per prover | One shared AGENT_BRIEF.md | Less diversity |
| Process advisor across rounds | Director does it ad hoc | — |
| Orchestrator has no math opinions | Director made math calls (e.g., P3 reduction) | Ours is more opinionated; risk of steering on a wrong call |
| Gemini provers, cheap calls | Claude agents (hit 5-hour limit) | Cost |

Takeaway: Cogentic's factoring result came from a concrete, checkable target ("prove L[1/3]
unconditionally"), not "prove FACTORING ∈ P". Rerun as a Cogentic-style loop on a concrete frontier claim,
with Gemini (agy) as provers/verifiers and Claude as orchestrator + spot-check verifier.
