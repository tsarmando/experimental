# Theorem C holds with c = (8/9)^{1/3} ≈ 0.96, for every N and every r = r(N)

**Bottom line.** I prove Theorem C with the explicit constant c = (8/9)^{1/3} ≈ 0.9615. It holds for every N and every r = r(N), with no exceptional set. The proof needs the single-side smoothness axiom (N2-single); see §6. For non-exceptional N the constant rises to (16/9)^{1/3} ≈ 1.211, but that is conditional on t being small (GAP-1). The stretch constant 1.9019 is not reached (GAP-2).

## 0. The idea

1. Under (N1), any two sides together have norm size S_i + S_j ≥ (√2 − o(1))√(en). This follows from Mahler's discriminant inequality, applied to f_i·f_j.
2. So at most one side i₀ can be "weak", meaning S_i < (1/2)·min over pairs of (S_i + S_j).
3. Charge each element's k(a) − 1 relation rows to its smooth sides other than i₀. If R > Σ π(B_i), some strong side i ≠ i₀ must have more than π(B_i) smooth norms.
4. That is a single-side smoothness event at norm size ≥ √(en/2). The Dickman optimisation then gives the bound.

The number of rings r never enters a union bound, so r may be arbitrary.

## 1. Model 𝓜_r (fixed version)

**Polynomials and root.**
- r ≥ 2 irreducible f_i ∈ Z[x], pairwise non-associate, with d_i ≥ 1.
- They share a common projective root (m₁ : m₂) with gcd(m₁, m₂, N) = 1.

**Box.**
- t ≥ 2, A, s with A·s^{±(t−1)/2} ≥ 1.
- The sieved set 𝒮 ⊆ 𝓑_prim has size E = e^e, so e ≤ t(ln A + ln 3) by D1 Lemma 0 (confirmed).
- ln A → ∞.

**(N1), repaired as D1's verdict suggests.** Put L := ln A − η_A − C₁ with η_A = o(ln A). Define S_i := d_i·L + (t − 1)h_i(s), S_i⁺ := max(0, S_i), and u_i := S_i⁺/β_i. Here h_i(s) is the skewed log-Mahler measure (the problem's h_i) and β_i := ln B_i. The proofs below use only L = (1 − o(1)) ln A.

**(N2), stated deterministically in terms of u_i, for every 𝒮.**
- (N2-single): #{a : N_i(a) ≠ 0 is B_i-smooth} ≤ E·ρ(u_i)·e^{C₂(u_i+1)}.
- (N2-pair) and products over larger sets J may be assumed too, but the proof below does not use them.

**(N3), relations and cost.**
- T(a) ⊆ I is the (possibly adaptive) set of sides tested at a. J(a) is the set of tested sides on which a's norm is smooth, and k(a) = |J(a)|.
- R ≤ Σ_a max(0, k(a) − 1), and we need R > Σ_{i∈I} π(B_i).
- Cost ≥ E + Σ_a |T(a)|.

This charges Coppersmith's adaptive MNFS correctly (D1 §2.1).

## 2. Ingredients (all confirmed or classical)

- **(a) Resultant divisibility.** N | Res(f_i, f_j) ≠ 0, so |Res| ≥ N (D1 Prop. 1 / D2 Lemma 2.1, confirmed).
- **(b) Discriminants.** |disc f_i| ≥ 1, with disc = 1 for linear f. The discriminant and resultant are invariant under the skew normalisation f ↦ f̂_s.
- **(c) Product formula.** disc(fg) = disc(f)·disc(g)·Res(f, g)².
- **(d) Mahler's discriminant inequality** (Mahler 1964, *Michigan Math. J.* 11, 257–262). For G of degree D ≥ 2, |disc G| ≤ D^D·M(G)^{2D−2}. A self-contained proof is Hadamard's inequality applied to the row-normalised Vandermonde matrix, as in D3 Lemma 2.
- **(e) Dickman and prime estimates** (D1 Lemma 6, confirmed).
  - ln(ρ(u)e^{C₂(u+1)}) ≤ −u·ln max(u, 1) + K₁u + C₂.
  - π(B) ≥ B/(6 ln B).
  - Optimisation, part (3): suppose e ≤ 2n^{1/3}(ln n)^{2/3}, S ≥ √((2κ̃ − o(1))en), and e ≥ max(0, β − ln β − C₃) + ũ·ln max(ũ, 1) − C₃(ũ + 1) with ũ = S/β. Then e ≥ ((32κ̃/9)^{1/3} − o(1)) n^{1/3}(ln n)^{2/3}.

**Consequence of (a)–(d).** Apply (d) to G = f̂_{i,s}·f̂_{j,s}, using M(G) = e^{h_i+h_j}. Then N² ≤ |disc G| ≤ Σ^Σ·e^{(2Σ−2)(h_i+h_j)}, so for Σ = d_i + d_j and every s > 0:

  (Σ − 1)(h_i + h_j) ≥ n − (1/2)Σ ln Σ.  (★)

(★) also covers the case f_i = ±x, where h_i may be negative. Its error term is near-linear in Σ, so it avoids the vacuous-Lemma-1 artefact in D1 §2.2.

## 3. Lemma P (pair norm bound)

**Claim.** Suppose e ≤ 2n^{1/3}(ln n)^{2/3}. Then for all i ≠ j, uniformly in the pair and in r:

  S_i⁺ + S_j⁺ ≥ S_i + S_j ≥ (√2 − o(1))√(en).

**Proof.** We have L = (1 − o(1)) ln A > 0, and e ≤ t(ln A + ln 3). Hence tL ≥ (1 − o(1))e, and since t ≥ 2, (t − 1)L ≥ (1/2 − o(1))e. Let Σ = d_i + d_j.

- **Case Σ ≤ n/(ln n)².** By (★), h_i + h_j ≥ (1 − 1/ln n)·n/Σ. AM–GM then gives
  S_i + S_j ≥ ΣL + (t − 1)(1 − o(1))n/Σ ≥ 2√((t − 1)Ln(1 − o(1))) ≥ (√2 − o(1))√(en).
- **Case Σ > n/(ln n)².** By (★), h_i + h_j ≥ 0. So S_i + S_j ≥ ΣL ≥ n/(ln n)², which is far larger than n^{2/3}(ln n)^{1/3} ≳ √(en).
  - This case needs only L ≥ 1 eventually, not A ≫ d_i. ∎

Let σ := min over i ≠ j of (S_i⁺ + S_j⁺). If two sides had S⁺ < σ/2, their sum would be below σ. So at most one index i₀ has S_{i₀}⁺ < σ/2, and every i ≠ i₀ satisfies S_i⁺ ≥ σ/2 ≥ (1/√2 − o(1))√(en).

## 4. Charging lemma

For each a with k(a) ≥ 2, delete one element j*(a) from J(a): take j*(a) = i₀ if i₀ ∈ J(a), otherwise any element.

Then max(0, k(a) − 1) = |J(a) \ {j*(a)}|, and J(a) \ {j*(a)} ⊆ I \ {i₀}. Hence

  R ≤ Σ_{i ∈ I\{i₀}} n_i, where n_i := #{a : N_i(a) ≠ 0 is B_i-smooth}.

Since R > Σ_{i∈I} π(B_i) ≥ Σ_{i∈I\{i₀}} π(B_i), pigeonhole gives some i ≠ i₀ with n_i > π(B_i). If no i₀ exists, take any i. Note that pigeonhole works side by side, so the number of sides r never appears as a factor.

## 5. Theorem C

**Statement.** For every sequence of instances in 𝓜_r, with any r = r(N) and any N → ∞:

  ln Cost ≥ ((8/9)^{1/3} − o(1)) n^{1/3}(ln n)^{2/3}.

**Proof.**
1. ln Cost ≥ e. If e > 2n^{1/3}(ln n)^{2/3}, we are done, since 2 > (8/9)^{1/3}. So assume e ≤ 2n^{1/3}(ln n)^{2/3}.
2. Take the side i from §4. By (N2-single) and π(B) ≥ B/(6 ln B):

   E·ρ(u_i)·e^{C₂(u_i+1)} > B_i/(6β_i).

3. Taking logarithms and using (e):

   e ≥ β_i − ln β_i − ln 6 + g(u_i) − C₂, where g(u) := u·ln max(u, 1) − K₁u.

   (If β_i − ln β_i − ln 6 < 0, use n_i ≥ 1 instead; that gives e ≥ g(u_i) − C₂.)
4. Let S := σ/2 and ũ := S/β_i ≤ u_i. On [0, ∞), g is bounded below by −K₁e^{K₁−1} and is increasing for u ≥ e^{K₁−1}. Hence g(u_i) ≥ g(ũ) − K₁e^{K₁−1}, so the hypothesis of the optimisation in (e) holds with a constant C₃.
5. By Lemma P, S ≥ √((1/2 − o(1))en), i.e. κ̃ = 1/4. The optimisation then gives e ≥ ((32/36)^{1/3} − o(1)) n^{1/3}(ln n)^{2/3}. ∎

**Direct check of the constant.** Write e = c·n^{1/3}(ln n)^{2/3} and β = b·n^{1/3}(ln n)^{2/3}. With S = √(c/2)·n^{2/3}(ln n)^{1/3}, we get u·ln u ≈ (√(c/2)/(3b))·n^{1/3}(ln n)^{2/3}. The requirement c ≥ b + √(c/2)/(3b), at the best b, becomes c² ≥ (4/3)√(c/2), i.e. c³ ≥ 8/9. With κ̃ = 1, the same computation recovers Theorem A's 32/9.

**Uniformity.** The o(1) depends only on how fast ln A → ∞ and on η_A, C₁, C₂. It does not depend on r or on the degrees.

**The L[1/4] artefact is excluded.** In the artefact, n_i ≤ E = n². So π(B_i) < n², which forces β_i = O(ln n). Then u_i ≥ n^{1/6}, and ρ(u_i) kills it. The exclusion comes from charging the unknowns per side, not from a union over the r sides.

## 6. Scope, gaps and remarks

- **Axiom (N2-single) is essential.** With only (N2-pair), the bound n_i ≤ Σ_{j≠i} M_ij brings in a factor r. Bounding ln r via Cost ≥ Σ|T(a)| ≥ |I| gives only a weaker constant, about (32/9)^{1/3}/2 ≈ 0.76 for equal B_i. That route is unchecked when the B_i differ (GAP-0).
- **Non-exceptional N (GAP-1).** Use confirmed D1 Lemma 5: (Σ + 1)(h_i + h_j) ≥ (2 − ε)n for Σ ≤ (√ε/4)√(ln X), outside a set of size X^{1−ε/5}. That set depends only on pairs, so it is independent of r.
  - If t = o(n^{1/6}(ln n)^{1/3}), D3 Lemma 4(2) applies: (★) handles Σ ≤ ln n, and the case Σ > c_ε√(ln X) uses ΣL ≫ √(en). This gives σ ≥ (2√(1 − ε/2) − o(1))√(en), hence κ̃ = (1 − ε/2)/2 and c = ((16/9)(1 − ε/2))^{1/3} → 1.211.
  - **Gap:** the regime with large t and Σ ≫ √(ln n), the same corner D1 flagged.
- **Stretch constant 1.9019 (GAP-2).** Reaching it needs pair smoothness on the strong sides that is not weak-side smoothness. The rows of a with i₀ ∉ J(a) require two strong smooth sides, but bounding them without a factor r needs a cost argument tied to adaptive testing. I have no proof. The loss of a factor √2 inside S comes exactly from the rows charged through i₀.
- **Use of (N1).** No o(E)-exception argument is needed: (N2) is stated in terms of the deterministic S_i, so (N1) only fixes those thresholds. D1's FATAL point is therefore avoided by using L = ln A − η_A − C₁.