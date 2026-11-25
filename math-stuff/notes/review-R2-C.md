# Director review — R2-C audit-2 (round 2)

Verdict: **no GAP/FATAL found at audit depth in any of the 5 items.** Branch path/R2-C-audit-2.
- L[1/3] Lemma 3.6, Prop 2.4, Lemma 4.3: sound. F_bad is never checked by the algorithm; analysis bounds
  bad-modulus pairs at L(1/3,1.50) of ≥ L(1/3,3.99). Effective only for log log N ≳ 100 (astronomical N).
- L[3/4] Prop 9.3 → Sec. 10: sound; margins need ln N ≳ 10^970.
- Deterministic QNR: the novelty sits in Lemma 5.1 (biquadratic-identity positivity; 4000/4000 brute-force
  trials pass), not Lemma 6.3 (within classical Burgess). Applies for ln p ≳ 10^238. Unchecked: Lemmas 3.1(3), 4.2.
- Lean formalizations: not released ("companion submission"). ⇒ No Lean install needed yet.
Takeaway: Cogentic results look sound but are purely asymptotic statements; they change no practical
picture and do not touch α < 1/3. Audit thread closed until the Lean release.
