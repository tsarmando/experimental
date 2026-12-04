# Cross-draft verification: D1, D2, D3 (Conjecture C, model 𝓜_r)

## 0. What I could see

- **D1** is cut at 35,577 of 41,797 characters. Visible: the model, the statements, the proofs of Proposition 1 and Lemmas 1–5, and Theorem C1 Part 1 Case I up to its final constant. **NOT VISIBLE:** the end of Case I, all of Case II, the "ln r = o(L)" part of C1, the whole proof of C2, Remark 4.2, and the summary lists.
- **D2** is cut at 35,577 of 43,153 characters. Visible: the model, Theorem 1 with its full proof, Proposition 1 with its proof, Lemmas 1–5, and the first half of the Theorem 2 proof. **NOT VISIBLE:** the end of the Theorem 2 proof and the summary lists.
- **D3** is complete.

No verdict below rests on text I did not see.

## 1. How the three drafts fit together

The three drafts do not contradict each other. Their claims sit in a consistent order once you note which regime each one covers.

| Draft | Result | Regime | Constant |
|---|---|---|---|
| D2 Thm 2 | Lower bound | Any r; needs t ≤ n^{1/6−ε} or max d = o(√n) | (8/9)^{1/3} ≈ 0.962 |
| D3 C1-set | Lower bound | t = 2, arbitrary sieved sets; needs 2 ln r_U + ln Π* ≤ ηβ | ((3/2)(1−η)²)^{1/3}; (3/2)^{1/3} ≈ 1.145 as η → 0 |
| D1 C1 | Lower bound | Box model, any r, all N | (16/9)^{1/3} ≈ 1.211 |
| D1 C1′ | Lower bound | ln r = o(L), all N | (32/9)^{1/3} ≈ 1.526 |
| D1 C2 | Lower bound | ln r = o(L), non-exceptional N | (64/9)^{1/3} − 4δ ≈ 1.923 |
| D2 Thm 1 | **Upper bound (construction)** | ln r ≈ 0.223·L, all N | (3125/486)^{1/3} ≈ 1.8595 |
| D2 Prop 1 | Upper bound, with U² linear-algebra cost added | same family | ((92+26√13)/27)^{1/3} ≈ 1.9019 |

**Key cross-check.** D2's construction uses ln r ≍ L, which is outside D1 C2's hypothesis ln r = o(L). So there is no contradiction. But D2 does show that this hypothesis cannot simply be dropped: for unrestricted r the answer in 𝓜_r is at most about 1.86 (under the smoothness heuristic) for every N, below C2's 1.923.

For D3, plugging in D2's parameters needs η ≳ 0.40, giving a bound of about 0.81 < 1.86. That is consistent.

**Where the constants differ, and why** (instruction 22):
- **D1 vs D3.** D1 uses the box-level (N1) budget e = ln E. D3 uses only π(B) as its budget, because an arbitrary sieved set may consist of just the smallest-norm elements of a box. This is the named reason 1.211 > 1.145.
- **D2 Thm 2 vs D1 C1.** D2 Thm 2 uses only the pairwise resultant lemma, which loses d_i·d_j·ln 2 (instruction 12) and forces its extra conditions on t or d. It also uses single-side smoothness. D1 instead uses the k-fold discriminant bound (Lemma 2(b), Mahler/Hadamard), which loses only (D/2)·ln D. D1 C1 therefore supersedes D2 Theorem 2.

## 2. Shared blind spots

1. **Linear-algebra cost.** All three use the problem's "free linear-algebra exponent" accounting. Only D2 notices that this changes the answer: the stretch target 1.9019 is Coppersmith's constant under U² linear algebra (D2 Prop 1 recovers it exactly). In 𝓜_r as specified, D2's construction (if its heuristics hold) makes the stretch goal false. D1's direction text still treats 1.9019 as reachable; it should be relabelled as belonging to a different cost model (instruction 11).
2. **(N1) on non-box sets.**
   - D1 assumes (N1_r) for an arbitrary sieved subset S of the box, but Proposition 1 proves it only when S is the whole box.
   - D2 applies box-level norm sizes, via its axiom (N2_r⁺), to the filtered sets 𝓔_i (elements whose side 1 is smooth).
   - D3's Prop 7 shows that for t > d_i + d_j, no (N1)-type lower bound holds for arbitrary sets.
   - D1's theorems should therefore state (N1_r) for S as a labelled axiom, which it is, and must not describe it as implied by the model for subsets. D3's observation that the Prop-7 elements give no prime rows suggests the rank-based route is the robust one.
3. **The open regime.** In the non-exceptional-N, ln r ≍ L regime, nothing narrows the window [1.211, 1.8595]. No draft states this window explicitly.
4. **Dependency axiom.** All three use "relations exceed unknowns" as a necessary-condition axiom, which is correctly labelled in each. D2 uses sufficiency on the constructive side but does not address whether the dependency is non-trivial, i.e. whether it actually yields a factor. That is a small unlabelled GAP.
5. **Scratch notes in the text** (instruction 1).
   - D1: "wait—" in the Lemma 3(a) proof, and "Wait: … stronger!" in Lemma 3(b).
   - D2: "Check:", "wait:", "No, …!" in the Lemma 1 proof, and "Check carefully", "Check directly" in the Theorem 1 proof.
   - D3 is clean.

## 3. Checks per draft

### D1

**Lemmas:**
- **Lemma 1(a–c): checked, correct.** In particular h ≥ (d/2)|ln s| for g ≠ x, using the leading and constant coefficients against M.
- **Lemma 2(a): checked, correct.**
- **Lemma 2(b): checked, correct.** The proof uses Disc(∏f) = ∏Disc · ∏Res², skew invariance, and the Hadamard bound. This is the most valuable new tool in the round.
- **Lemma 2(c): checked, correct in outline.** The exponent bookkeeping (1 − 7δ/4, plus δ/4 from the 2^{Σ²} factor, giving 1 − 3δ/2) is right.
- **Lemma 3(a, b): checked, correct.** The case analysis in (b) over Σ against Σ₀ and t against 1/δ closes. The scratch notes must be removed.
- **Lemma 4: checked, correct.** The weighted pigeonhole in (b)(II) uses Σπ(B_i) < C properly.
- **Lemma 5: checked, correct.**

**Theorem C1, Case I:**
- Subcase b_i ≤ b_j gives x³ ≥ 32/9. Checked.
- Subcase b_i > b_j gives ((1+√2)⁴/18)^{1/3} ≈ 1.2358. Checked: at x = ĉ the adversary's optimum is valid because the constraint is monotone in x and x ≤ c.

**Case II: NOT VISIBLE.** I re-derived it independently from Lemma 4(b)(II), keeping the max(1, ·) floor on R. The inequality x ≥ max(0, 2b − c) + 2√x/(3b), with x ≤ c and b ≤ c, gives c ≥ (16/9)^{1/3} in every branch. Without the max(1, ·) floor it would degenerate as x → 0, so the visible statement of Lemma 4(b) includes exactly what is needed. The (32/9)^{1/3} and (64/9)^{1/3} − 4δ derivations are also consistent with Lemmas 3(b) and 4(c), but are NOT VISIBLE.

### D2

**Theorem 1:** checked line by line.
- **Eisenstein family:** irreducibility at p is correct, because the constant term is p·q₀ − p·m·u₁ ≡ p·N (mod p²) and p ∤ N. Distinctness and the shared root are also correct.
- **Heights:** n/d + O(ln n), with ln U₀ = (γ/δ)·ln n.
- **Norm sizes:** d·ln A = (δc/2)·n^{2/3}(ln n)^{1/3}.
- **Stage-1 survival:** exponent γ L, since 1/(3δβ₀) = λ^{−1/2}·γ*.
- **Balance:** relations c − z = (3/5)c = β₀ = γ + β₁ at λ = 1.
- **Numbers:** δ*²·c* = 10/3, z* = (2/5)c*, and c*³ = 3125/486.
- **Prop 1:** reproduces exactly (92+26√13)/27, Coppersmith's MNFS constant. This strongly validates the model and the calculation.

**Defects found:**
- Lemma 1 states p ≤ 6·n·ln n but proves only 14·n·ln n. The weaker bound suffices; the stated one is true by Chebyshev but is unproved in the text.
- Lemma 3(4) states one coefficient bound and the proof switches to 2·p·m·U₀. Harmless.
- Both are cosmetic and do not change Theorem 1.

**Lemmas 2, 4, 5: checked, correct.** **Theorem 2:** partly NOT VISIBLE, and superseded by D1 anyway.

### D3

- **Lemmas 1–5: checked, correct.** This includes the area bound 8·ρ_k·ρ_l/δ_kl, the geometric mean over pairs, the class count 4D(Λ+1)+1, and the constant 768 = 6·128.
- **Lemma 6 and Remark 6.2: checked, correct.**
- **Prop 7: checked, correct.**
- **Main proof:** the small/large pair split and v₀ ≥ √(2Ψn)/β are correct. The optimisation min over b of c₁b + (√(2c₁)/3)·b^{−1/2} = ((3/2)c₁²)^{1/3} is correct.
- **Caveats, both honestly labelled:**
  - (N2_r) is stated as a probability for each element without saying what is random.
  - The result covers only t = 2 and only the regime of (R_η) (GAPs G1 and G2).

## 4. Verdicts

**DRAFT D1: ACCEPT** — Every visible lemma checked out, and the (16/9)^{1/3} improvement over (8/9)^{1/3} follows from the visible lemmas: I re-derived the not-visible Case II and it holds. Conditions:
- C2, the ln r = o(L) part of C1, and Remark 4.2 are NOT VISIBLE and are not certified here.
- The "wait" scratch notes in Lemma 3 must be removed.
- (N1_r) for non-box sieved sets must stay labelled as an axiom.
- The stretch goal 1.9019 must be noted as belonging to a different cost model, as D2 shows.

**DRAFT D2: ACCEPT** — It meets its assigned direction in the upper-bound branch. It gives an explicit, admissible family (Eisenstein-irreducible, distinct, shared root, heights checked) reaching (3125/486)^{1/3} ≈ 1.8595 < 1.9019 under the stated smoothness heuristics. It also identifies the reason precisely: Prop 1 shows the gap comes from omitting the U² linear-algebra cost. Fixes that do not change any stated main result:
- Make the Lemma 1 bound consistent (6 vs 14 times n·ln n).
- Make the Lemma 3(4) coefficient bound consistent.
- Remove the scratch notes.
- Label the non-trivial-dependency step as a GAP.

Theorem 2 is weaker than D1 C1 and partly NOT VISIBLE.

**DRAFT D3: ACCEPT** — It honestly gives a partial result for its direction. Lemma 5 is a proved pair-form counting replacement for (N1) on arbitrary sieved sets at t = 2. The constant (3/2)^{1/3} is correctly derived under (R_η), and Prop 7 correctly shows that no per-side (N1) can hold for arbitrary sets when t > d_i + d_j. The direction is not fully achieved: t ≥ 3 (G1) and the large-r / small-B regime (G2) are open, and both are declared. The lower constant relative to D1 is explained by the π(B) budget versus D1's E budget.