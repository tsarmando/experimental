# Local Lean prover pilot (Goedel-Prover-V2-8B on RTX 3090 Ti, vLLM 0.34)

Setup: prover project = official Mathlib commit 2f65ba7 (Lean v4.9.0-rc1, the DeepSeek-Prover-V1.5 pin the
open provers are trained on), built from source (~1 h). Main formalization stays on Lean 4.37 (lean/TorsionLean).
GPU KV cache ≈ 35k tokens ⇒ ~1 long sequence at a time.

| test | budget | result |
|---|---|---|
| easy: Σ_{i ≤ n} i = n(n+1)/2 | 4 samples × 1 fix | **proved** in 37 s, first sample |
| torsion_core (100-line counting lemma, hand-proved on Lean 4.37) | 4 × 2 fixes | failed (12 attempts, 26 min): ℕ/ι Fintype confusion, Classical.choose misuse, linarith gaps |
| torsion_core + informal proof plan | 8 × 3 fixes | (running) |

Lessons: wrapper must re-add the statement preamble (model omits imports); version pin matters (model writes
Lean 4.9 syntax, e.g. `∑ i in s`). Competition-trained 8B provers need a proof plan or smaller lemmas for
research-style statements.
