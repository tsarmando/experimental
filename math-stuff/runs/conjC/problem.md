# Problem: many-ring barrier for NFS-type smoothness sieves (Conjecture C)

## Background model 𝓜 (two rings) — established
## 1. Model 𝓜 (two-ring smoothness sieve)

1. The algorithm picks distinct irreducible f₁, f₂ ∈ Z[x] with a common root m (affine or projective)
   mod N. Their degrees are d₁, d₂ ≥ 1, and Σ = d₁ + d₂.
2. It enumerates E = e^e elements a ∈ Z[x] of degree < t (t ≥ 2). They come from a box
   |a_j| ≤ A·s^{j−(t−1)/2}, with one skew s shared by the box and the fᵢ. So E ≈ (2A)^t.
3. It keeps the elements whose norms Nᵢ(a) = Res(a, fᵢ) are B-smooth (β = ln B), then does linear
   algebra.
4. hᵢ = ln M(f̂ᵢ,s), the Mahler measure of fᵢ after the skew normalisation.

Free: N special or not, degrees, t, s, Bᵢ per side, characters, linear-algebra exponent.

- **(N1) norm size.** For all but o(E) elements, S(a) := ln|N₁N₂| ≥ Σ·ln A + (t−1)(h₁+h₂) − O(Σ).
  We require ln A → ∞ and A ≫ Σ.
- **(N2) smoothness heuristic.** P(both norms B-smooth) ≤ ρ(u)·e^{O(u)}, where u = S/β and ρ is
  Dickman's function. This must hold *however the sieved set was chosen*.
- **(N3) cost.** Cost ≥ E. The number of relations needed is greater than the number of unknowns,
  which is ≥ π(B).

**Coverage.** Dixon/QS (f₁ = x² − kN, f₂ = x; Σ = O(1) ⇒ L[1/2]), GNFS, SNFS, Kleinjung selection,
t > 2, rigorous random-field L[1/3] (Lee–Venkatesan; Cogentic). TNFS is irrelevant to factoring.

For boxes with A ≫ Σ, (N1) is a theorem (Gemini's sketch: vary the coordinate dominating a(α), then Markov).


Known inside 𝓜 (two rings): Lemma 1 (resultant): N | Res(f1,f2) ≠ 0 ⇒ d2·h1 + d1·h2 ≥ n − d1·d2·ln 2,
n = ln N. Lemma 2 (counting): outside an exceptional set of N ∈ [X,2X] of size X^{1−δ},
(Σ+1)(h1+h2) ≥ 2n − o(n). Theorem A: ln cost ≥ ((32/9)^{1/3} − o(1)) n^{1/3}(ln n)^{2/3} for all N.
Theorem B: constant (64/9)^{1/3} − ε outside the exceptional set. Proof: S ≥ √(2κ e n) via (N1)+lemmas,
then e ≥ β + u ln u − O(u), u = S/β, optimise. ρ(u) ≤ 1/Γ(u+1), ρ(u)ρ(v) ≤ ρ(u+v)e^{O(u+v)}.

## Model 𝓜_r (r rings) — to be made precise as part of the task
Polynomials f_1,…,f_r ∈ Z[x], irreducible, pairwise distinct, all with a common root m mod N
(as in Coppersmith's multiple NFS, where f_1 is often linear and f_2..f_r share it). r may grow with N.
Sieved elements a as in 𝓜 (degree < t, box, shared skew). A relation arises when the norms of a on at
least two sides i ≠ j are B_i-, B_j-smooth (or any rule the model specifies; state it). Unknowns: at least
Σ_i π(B_i) over the sides actually used. Cost ≥ (number of sieved elements) + (smoothness tests: an element
tested on k sides costs ≥ k, or state otherwise) . (N1) per side, (N2) per side jointly as ρ products.

## Target
**Theorem C (goal).** There is an explicit c > 0 such that every algorithm in 𝓜_r (any r = r(N)) has
ln cost ≥ (c − o(1)) n^{1/3}(ln n)^{2/3}, for all N (or for all N outside a power-saving exceptional set).
Stretch: c = Coppersmith's MNFS constant ≈ 1.9019 for non-exceptional N.

Known pitfalls (from a failed earlier sketch): one element can give up to r−1 relations (rows); linear
dependencies can live on primes ≤ Y ≪ B; a crude model admits L[1/4]-shaped artefacts with few elements and
huge r — so the model must charge correctly for (i) the size/height constraints on r polynomials sharing a
root mod N (a lattice-point bound on small-height polynomials with root m mod N is likely needed: the
polynomials of degree ≤ d with root m mod N form a lattice of determinant N), and (ii) the unknowns
Σ π(B_i). A valid answer may also be a **counterexample**: a parameter regime that is genuinely allowed by
the honest model and reaches α < 1/3 — if so, it must be checked against the lattice/height constraints.
