# Director review — P1 audit (round 1)

Verdict: **L[1/3] paper plausible, unverified; no fatal error at the four audited steps.**
- Lemma 3.5 (Siegel-free AP asymptotic via Pólya–Vinogradov on the free integer factor): sound at audit depth.
- Lemmas 4.2(3)/4.4/4.6 (adaptive conditioning): sound — selection probability bounded by a function of
  path values only. Reusable technique for making heuristic descents rigorous.
- Lemma 5.1 square certification: sound with x_ch = 2^{K_ch}. Director spot-check confirms: the paper
  states "x_ch has bit-length K_ch + 1" (text line ~815); the "2Kch" was a pdftotext artefact.
- Recursion constants: sound (fixed point 102.5); theorem effective only for N of ~1.6e7 digits.
- UNCHECKED: Lemma 3.6, Prop 2.4, Lemma 4.3.
L[3/4] paper: algebra sound; probable gap in Prop 9.3 → Sec. 10 full-rank argument; Part I (deterministic
QNR in L[1/2]) rests on a new Burgess-type Lemma 6.3, unchecked.
Gemini's "fatal" verdicts were made from summaries without full text; discounted, checklist kept.
Neither paper lowers α below 1/3: they buy rigour, not speed.
