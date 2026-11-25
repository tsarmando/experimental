# Director review — P5 lattice-structural (round 1)

Verdict: **close as a route to P.** Branch path/P5-lattice-structural.

Accepted
- Coppersmith needs (1/4)·log N bits of p; E1 matches the determinant bound to ~1 bit. Free side
  information (E2) gives ≈ 1 bit/prime toward p+q only ⇒ N^{o(1)} total. No bootstrap. Keep only as a finisher.
- Schnorr 2021: toy CVP yields ≤ random baseline (E3), consistent with Ducas. Pruned.
- Deterministic ladder N^{1/2} → 1/4 → 1/3 (Lehman) → 2/9 → 1/5 converges to a positive exponent;
  within BSGS-over-Lehman, N^{1/6} is blocked by a near-Sidon / Kővári–Sós–Turán counting argument
  (Gemini argument, numerically supported by E5). Floor for that approach: N^{2/11}.
- Smoothness-based representation/group methods are L[1/2]; only NFS reaches L[1/3].

Takeaway for direction: any route to P must cheaply produce Ω(log N) bits of information about p;
every method surveyed yields O(log N/log log N). This is a useful one-line filter for new ideas.

Not relied on: Gemini's claimed late-2026 "ETH refutation" / subexponential deterministic Lean
preprints (likely hallucinated or conflated with Cogentic's L[3/4] paper).
Process: agent correctly declined to treat a relayed approval as user consent; director saved the
report with the user's direct approval.
