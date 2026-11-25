# R2-A — A barrier for the NFS family: why α = 1/3

Status: round 2. **Theorems inside a stated heuristic model, not unconditional bounds.** The analysis
is folklore (BLP/Coppersmith read backwards); new here is isolating which assumption carries 1/3.
Notation: n = ln N, L[1/3,c] = exp(c·n^{1/3}(ln n)^{2/3}).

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

## 2. Statements

**Lemma 1 (resultant).** N | Res(f₁,f₂) ≠ 0. Equivalently, |Z[x]/(f₁,f₂)| ≥ N, because this ring
surjects onto Z/NZ. Mahler's bound |Res| ≤ 2^{d₁d₂}·M₁^{d₂}·M₂^{d₁} is invariant under the shared skew,
which gives **d₂h₁ + d₁h₂ ≥ n − d₁d₂ ln 2**. At the relevant Σ = o(√n), the correction is o(n).
Hence h₁ + h₂ ≥ (n − o(n))/(Σ−1).

**Lemma 2 (counting).** Pairs with (d₁+1)h₁ + (d₂+1)h₂ ≤ (1−δ)n serve ≤ X^{1−δ+o(1)} moduli
N ∈ [X,2X]: each pair serves only divisors of its resultant (split ln|Res| ≤ 2n or > 2n), union over
e^{o(n)} discretised shapes (d, h, s). So outside an X^{1−δ} set (far below RSA-moduli density):
**(Σ+1)(h₁+h₂) ≥ 2n − o(n)**.

κ = 1 (all N), κ = 2 (non-exceptional N).

**Theorem A (all N; inside 𝓜).** ln cost ≥ ((32/9)^{1/3} − o(1))·n^{1/3}(ln n)^{2/3}. Tight: SNFS.

**Theorem B (two rings; all N outside an X^{1−δ} set; inside 𝓜).** The same bound with constant
(64/9)^{1/3} − ε. Tight: GNFS.

*Proof.*
1. Use ln A = (1−o(1))e/t. By (N1) and the lemmas,
   S ≥ (Σ−1)e/t + (t−1)κn/Σ ≥ 2√(κ(t−1)/t · en) ≥ √(2κ·en). So t = 2 is optimal.
2. By (N2) and (N3), e ≥ β + u ln u − O(u), where u ≥ √(2κen)/β. Minimising over β gives
   e³ ≥ 32κ·n·(ln u)².
3. β ≤ e gives u ≥ √(2κn/e). So either e ≥ 2n^{1/3}(ln n)^{2/3} (and we are done), or
   ln u ≥ (1/3 − o(1)) ln n.
4. Steps 2–3 give e³ ≥ (32κ/9)(1 − o(1))·n(ln n)².

(Uses ρ(u) ≤ 1/Γ(u+1), ρ(u)ρ(v) ≤ ρ(u+v)e^{O(u+v)}; the optimum lands on E = B² unforced.) ∎

**Conjecture C (r rings).** For every r: ≥ L[1/3, c], explicit c > 0; truth near Coppersmith's
1.9019 < (64/9)^{1/3} (so Thm B is two-ring only). My sketch (pair union bound + column count ⇒
18^{−1/3}) is broken: one element gives up to r−1 rows, and dependencies can live on primes ≤ Y ≪ B;
unfixed, the crude model admits L[1/4]-shaped artifacts (few elements, huge r). Needed: lattice-point
bound on small-height polynomials with root m mod N, and charging Σᵢπ(Bᵢ) unknowns.

**Proposition D (t = 2: (N1) from geometry; conditional).** Take F = F₁F₂ homogenised, primitive
(a,b), and Σ ≥ 3.
- Bean (Compositio 1994): A_F·|D_F|^{1/(Σ(Σ−1))} ≤ 3B(1/3,1/3) ≈ 15.90.
- D_F = D₁D₂Res² and |Res| ≥ N, so area{|F| ≤ X} ≤ 15.9·N^{−2/(Σ(Σ−1))}·X^{2/Σ}.
- *If* the number of lattice points is ≤ O(area) uniformly, then any E primitive pairs have
  max ln|F| ≥ (Σ/2)e + n/(Σ−1) − O(Σ). That is the κ = 1 shape, for arbitrary sieved sets, not just
  boxes.

**Gap (serious, per Gemini).** The Mahler/Thunder cusp error O(X^{1/(Σ−1)}) is of the same order as E
at the SNFS optimum. Closing it needs Stewart (JAMS 1991) / Thunder (Annals 2001)-type small-X bounds
for reducible F. For t > 2 and non-box sets, no such volume bound exists, so (N1) is genuinely an
assumption there.

## 3. Which assumption breaks to go below 1/3

- **Lemma 1 cannot be relaxed; it is a theorem.** "Norms of size L[2/3−ε] for L[1/3] elements" would
  contradict Lemma 1 for boxes. Proposition D extends this to all sets, conditionally.
- **Lemma 2:** special N buys a constant (κ = 1 vs 2), never α.
- **(N2) is the only load-bearing *heuristic*.** Below 1/3 inside 𝓜 needs ≥ L[1/3] elements whose
  norms (of size ≥ √(2en)) are smooth with probability ≫ ρ(u) *by construction*.
- **Structural pillars (Gemini's Q4; accepted).** 1/3 also rests on parts of 𝓜's *structure* that are
  not heuristics:
  - (i) *Bilinear geometry.* A relation is one element with two norms, giving ln norm ≈ √(en),
    i.e. γ = 1/2 and α = γ/(1+γ). A genuinely multilinear mechanism with γ < 1/2 would beat 1/3 with
    (N2) intact. None is known, and Lemma 1 forbids it for two rings.
  - (ii) *Global dependency (N3).* Factoring needs a congruence of squares, hence ≥ #unknowns
    relations. Descent sidesteps this only for discrete logarithms, and P2 showed descent with (N2)
    intact stays at L[1/3].
- **Validation (not vacuous).** The function-field translation keeps Lemmas 1–2. BGJT/Joux break
  **(N2)**: the PGL₂(F_q)-orbit of x^q − x has degree-(q+1) norms that split w.p. ≈ 1 vs ρ(q+1)
  (P2's E2: p^{−3} vs 1/(p+1)!), and *also* (N3) via descent over a poly-size factor base. Enablers
  (additive Frobenius, large constant field) are absent over Z (P2).
- **Filter for new ideas.** An integer sieve beats 1/3 only via (a) ≥ L[1/3] elements with
  *structurally* split norms (→ P3's τ/SLP question), or (b) a non-bilinear relation mechanism. Not via
  polynomial selection, skew, t > 2, special-q (shifts u by ≤ 1) or free relations.

## 4. Numerics (`scripts/r2a_*.py` → `out/r2a_*.txt`)

- Asymptotic optimiser recovers **1.5263 = (32/9)^{1/3}** (κ=1) and **1.9230 = (64/9)^{1/3}** (κ=2) for
  linear-algebra exponent 1 or 2; t = 3, 4 give 1.68/1.75 (κ=1), 2.12/2.20 (κ=2).
- Finite n with numerical ρ, 512 → 8192 bits: c_eff 1.10 → 1.28 (κ=1), 1.55 → 1.75 (κ=2) — the known
  slow o(1); optimal GNFS degree 5 at 512 bits, as in practice.
- Bean on base-m GNFS (40–200 bits) and SNFS pairs: A_F|D_F|^{1/(Σ(Σ−1))} ∈ [6.3, 9.2] ≤ 15.90;
  |Res| = N exactly. Lattice-point vs area counts not done reliably (the Prop. D gap).

## 5. Adversarial check (`gemini/r2a_barrier_critique.txt`)

**Accepted (fixes already above):** (1) tiny A / huge t escapes old (N1) ⇒ ln A → ∞ condition
(in reality norms gain (Σ/2) ln t, so no real escape); (2) Mahler measure, not ℓ², in (N1)
(counterexample (x+1)^d + 2); (3) Claim C proof broken ⇒ conjecture; (4) shared skew; (5) primitivity,
Σ ≥ 3, cusp gap critical; (6) explicit exceptional set; (7) MNFS beats Thm B's constant ⇒ two-ring
only, and (N3) needs "> #unknowns" (free relations); Q4 pillars (i), (ii).
**Rejected/qualified:** "breaking N3 alone gives L[1/5]" assumes O(1) relations suffice — false for
factoring (a square congruence needs a full dependency). Neither of us knows a prior theorem of this form.

## 6. Literature (no novelty claimed for the analysis)

Buhler–Lenstra–Pomerance, LNM 1554 (1993); Coppersmith, J. Cryptology 6 (1993); Pomerance, Math.
Centre Tracts 154 (1982). Closest rigorous lower bound: Croot–Granville–Pemantle–Tetali, *On sharp
transitions in making squares*, Annals 175 (2012) — random squares, (N2) by fiat, L[1/2].
Lee–Venkatesan, J. Number Theory 187 (2018). Bean, Compositio 92 (1994); Stewart, JAMS 4 (1991);
Thunder, Annals 153 (2001). Surveys give 1/3 as best known, not optimal (GKZ, arXiv:1604.03837).

## 7. Verdict and next steps

**Verdict: the barrier holds at the model level.**
- Two-ring smoothness sieves cost ≥ L[1/3, 1.526] for every N and ≥ L[1/3, 1.923 − ε] off a
  power-saving exceptional set. Both bounds are tight.
- Getting below 1/3 requires either norms that are smooth by construction (what small-characteristic
  descent has and Z lacks) or a non-bilinear relation mechanism.
- Not a proof that factoring ∉ P; only that tuning NFS cannot reach P.

**Next steps.**
1. Close the cusp gap in Proposition D with Stewart/Thunder-type bounds. Then (N2) becomes the sole
   assumption for t = 2 with arbitrary sieved sets.
2. Prove Conjecture C via lattice counting of rings.
3. Hand P3 the precise target: L[1/3] small elements of a fixed ring pair with structurally split norms.
