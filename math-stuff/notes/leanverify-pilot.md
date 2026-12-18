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

## Result (2026-12-04): Claude Opus 5.5 via agy proved `torsion_core`

| prover | budget | result |
|---|---|---|
| Goedel-Prover-V2-8B (local GPU, Lean 4.9) | 4×2, then 8×3 with an informal proof plan | failed (32 attempts, 39 min) |
| **claude-opus-5-5-high via `agy` (Lean 4.37)** | 2 samples × 3 fixes | **proved, 146 s, first attempt** |

Verified by me, not just by the loop:
- compiles under `lake env lean` with only two unreachable-tactic linter warnings;
- no `sorry`, `admit` or `native_decide`;
- `#print axioms torsion_core` → `[propext, Classical.choice, Quot.sound]` (the three standard axioms only);
- **statement audit:** the theorem header in the proof is byte-identical (modulo whitespace) to the posed
  statement, so it proved the intended claim and did not weaken it. This is the same check that matters for
  any machine-checked claim — compiling is necessary but not sufficient.
Its proof is 84 lines vs my 100, same structure (split at Y, bound large-torsion terms by 1, fibre-count the
attainable group orders). Saved as `lean/TorsionLean/TorsionLean/CoreOpus.lean`.

**Division of labour that follows:** frontier model (Opus/Gemini via agy) writes Lean for research-style
lemmas; the local 8B model is useful only for small routine sub-steps; Lean decides. Statement formalization
stays with me or a frontier model — it is the step where an error would silently invalidate everything.

## Second Lean result (2026-12-04): simplex smooth-number count

`simplex_card_le` — the finite combinatorial core of torsion r3 Lemma 3.2, the bound that made the ECM
barrier sharp: #{e ∈ ℕ^R : Σ e i ≤ M} ≤ C(M+R, R). Proved by claude-opus-5-5-high via agy, 74 lines, first
attempt once quota was available (5404 s wall, almost all of it waiting out an empty pool).
Verified by me: compiles (only simp-argument hints), no `sorry`/`admit`/`native_decide`, axioms
`[propext, Classical.choice, Quot.sound]`, and **statement byte-identical to the posed one**.
Saved as `lean/TorsionLean/TorsionLean/SimplexBound.lean`.

Two for two on research-adjacent lemmas with a frontier model; the local 8B model remains 0 for 1.
Infrastructure lesson: both the round harness and this loop now run the zero-token `/usage` preflight and
sleep on an empty pool, instead of spending attempts on blank replies.

## Local GPU prover stack removed (2026-12-18)
Removed: vLLM venv (9 GB), Goedel-Prover-V2-8B weights (16 GB), and the Lean 4.9 Mathlib built from source
(4 GB) that existed only because the open-weight provers are trained on that version. 29 GB reclaimed.

Rationale, from the measured record above: the local 8B model proved the easy warm-up in 37 s but failed
`torsion_core` across 32 attempts, including with my informal proof plan supplied. Frontier models via `agy`
proved both research lemmas on the first attempt. The local path never contributed a result.

Kept: `tools/leanverify/prove.py` (its `agy:` backend is the working path, now defaulting to our own Lean 4.37
project); `serve.sh` retired in place with revival instructions. The two Opus-generated proof artefacts and
their run records are preserved under `lean/proofs/`.

To revive — e.g. with a larger card and a 32B prover (OProver-32B, Pythagoras-32B, Goedel-V2-32B): recreate
the venv, re-download weights, rebuild a Lean 4.9 Mathlib (~1-2 h from source, no cache exists for that
commit), and un-retire `serve.sh`.
