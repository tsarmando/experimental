# Claude spot-check — conjC round 2, draft D2: CORRECT, and it exposes a flaw in our own model

**What it shows.** Inside model M_r as we specified it, there is a construction with constant
c_* = (3125/486)^{1/3} ≈ 1.85954, which **beats Coppersmith's MNFS constant 1.9019**. Consequently the
"stretch goal" of round 2 — proving a lower bound c ≥ 1.9019 − ε inside M_r — is **impossible**, and
D2 is the right answer to the direction rather than a defect.

**Why it beats the real algorithm:** M_r charges only sieved elements plus smoothness tests
("linear-algebra exponent free"). Coppersmith's 1.9019 includes the linear-algebra cost. So the gap is an
artefact of our cost accounting, not a better factoring algorithm. The verifier (claude-opus-5-5-high)
identified exactly this and accepted the draft on that basis; I agree with its reasoning.

**Optimisation verified independently.** The binding constraint is (9/2)z²(c−z)³ ≥ c². Writing z = tc gives
c³ ≥ 2/(9·t²(1−t)³). Maximising t²(1−t)³: d/dt ⇒ (1−t)²(2−5t) = 0 ⇒ t = 2/5, value 108/3125. Hence
c³ ≥ 2·3125/(9·108) = 3125/486 = 6.430041 and c_* = 1.85954. I recomputed the argmax numerically (0.400000)
and the exact value — both match. (My first numeric check was wrong — `max` over tuples compared the wrong
coordinate; corrected.)

**Net effect on our barrier.** Inside M_r the truth is bracketed: lower bound (8/9)^{1/3} ≈ 0.9615
(round-1 D3, spot-checked), in-model upper bound ≈ 1.85954 (this draft). The real MNFS constant 1.9019 sits
*outside* the model's reach. **The model needs a linear-algebra cost term to be faithful** — that is the
round-3 target. The α = 1/3 conclusion (what Wall II actually asserts) is unaffected: it depends on the
exponent, not the constant.

**Not checked.** Theorem 2 (the universal L[1/3] lower bound excluding L[1/4] artefacts, ε_0 < 1/6) and
Proposition 1 (the cost_LA comparison). Lemma 1's auxiliary constant was flagged by the verifier as needing a
rewrite that nothing downstream uses.

**Provenance.** Drafts and all three verdicts: claude-opus-5-5-high. Cross-verdict and audit: carbon-medium /
opus. Gemini was quota-exhausted for most of this round, so cross-family checking was again absent; this
hand-check substitutes.
