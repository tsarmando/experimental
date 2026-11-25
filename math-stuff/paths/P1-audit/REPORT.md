# P1 — Audit of the Cogentic L[1/3] and L[3/4] factoring papers

Scope:
- **Read in full:** the load-bearing statements and proofs, each identified by its lemma or
  section number below. Line numbers point into `sources/*/paper.txt`.
- **Spot-checked only:** the supporting propositions.
- **Numerical checks:** `scripts/param_checks.py`, with output in `out/param_checks.txt`.
- **Gemini second opinion:** in `gemini/`.

**Bottom line.** I found **no fatal error** in the L[1/3] paper at any of the four steps I was
asked to check (§1). Each step is internally consistent, and each classical theorem it cites
is used within its stated hypotheses.

That is weaker than "the paper is correct". The paper is a ~4,500-line unrefereed proof of
what would be a landmark result: the first rigorous, unconditional L[1/3] factoring algorithm.
I did not check:
- Prop 2.2–2.4
- Lemma 3.6 ("bad-conductor geometry")
- Lemma 4.3

Treat the result as **plausible but unverified**.

For the L[3/4] paper:
- the main mechanism is algebraically sound;
- the analytic chain in Sec. 9–10 is the place to probe;
- the paper claims new deterministic theorems that would themselves be major results.

## 1. L[1/3] paper (`integer_factorization`)

### (1) Lemma 3.5 / hybrid large sieve — **SOUND (at audit depth)**
Lemma 3.5 (l.1359) is a "Siegel-free" asymptotic for the weight in arithmetic progressions;
its proof is at l.1650–1915, and it uses Lemma 3.2 (l.1134) and Prop 2.6 (l.593).

The weight (Def 3.4) is not "all smooth numbers". It counts the sparse, rigid set
n = m1·p1⋯p_{4u−1}, with every p_i in (y/2, y] and **m1 a free integer** in (y/2, y].

How the proof avoids Siegel zeros:
- **Few heavy characters.** There are at most (ln N)^83 "heavy" characters of conductor
  ≤ y^{3/5}. This follows from a 4th-moment hybrid large sieve; I re-derived the constant
  6000.
- **No zeros needed for those.** Each heavy character is killed by **Pólya–Vinogradov on m1**:
  the m1-interval has length ≥ y^{0.7}, and partial summation with T = L(1/3,1) still saves
  y^{−0.37}. No L-function zero is used.
- **The rest.** Every other character has one copy of the prime-power polynomial bounded
  pointwise and two copies bounded in mean square.

Exponent bookkeeping checks out:
- −3/5 + 1/5 + 0.25 + 0.01 = −0.14, as claimed.
- |F_bad| ≤ L(1.45 + o(1)).
- θ^{−1/u0} ≤ (ln N)^{18} holds with equality at u0 = Υ/30.
- The admissible u0-window is nonempty numerically: it spans [Υ/30, 0.25–0.34 Υ].

The price is an exceptional set F_bad of up to L(1/3, 1.46) conductors. Moduli divisible by
any of them are excluded. Whether the moduli the descent actually uses avoid F_bad is
delegated to **Lemma 3.6, which I did not check**. That is the most likely place for a
hidden gap.

### (2) Lemmas 4.2(3), 4.4, 4.6: adaptive conditioning and Laplace decoupling — **SOUND (at audit depth)**
Locations: Lemma 4.2 (l.2329), Lemma 4.4 (l.2867–3120), Def 4.5 and Lemma 4.6 (l.3141–3372).

**Adaptive conditioning is handled correctly.**
- Acceptance is an exact Bernoulli(X_a) coin, so P(a chosen | f) = X_a / Z̃. On the
  locally-good event this is ≤ (2/μ)·X_a. If a node is not locally good, its failure is
  charged to a shorter chain instead.
- X_{a*_t}, q_t and the child set are all functions of the path values
  (f1(a*_t), f2(a*_t)) alone.
- So the tower property only needs to condition on path values. Rejected trials and sibling
  subtrees enter only through an upper bound. I see no hidden dependence. Gemini, given the
  same summary, agrees this argument is valid.

**Laplace decoupling holds as claimed.**
- The fibre is P_anc times the forms of degree d−R. Because G^{d−J−4} > N, the mod-N
  sublattice has short vectors, of size about L(2/3, ≤3.8). That is far below the Lipschitz
  scale of the ℓ1-Laplace weight, about L(2/3, 8).
- Laplace is shift-invariant *uniformly in position*, which a Gaussian is not. This is why
  the paper uses Laplace.

**Close child pairs are handled.** Gemini argued that the second moment blows up for child
pairs at close angles. Lemma 4.4's case (iii) (l.3045–3056) already covers this:
- every pair has |det(a1,a2)| ≥ q, so its window satisfies H/z0 ≥ L(1/3, −4.05);
- Lemma 3.5(4)(b) is an *elementary* short-AP upper bound: fix all but u′+1 primes, and what
  remains lies in one interval and one residue class. It is valid for any window size;
- the loss is L(0.08), against a close-pair fraction of about L(−0.14).

Gemini's other complaint about evaluation counts is also wrong. The depth is at most ⌈J/2⌉
because every child jumps two rungs, so each polynomial sees at most ⌈J/2⌉ + 2 points.

**Still unchecked:** Prop 2.4, and the fraction bounds in Lemma 3.6(4)(b).

### (3) Lemma 5.1: Stark / Landau–Page / Chebotarev square certification — **SOUND**
Locations: l.3384–3545, using Prop 2.6(5).

**The text extraction misprints a key parameter.** "x_ch = 2Kch" really means
**x_ch = 2^{K_ch}**, with K_ch = L(1/3, 8/15). The character primes ℓ therefore have
L(1/3) *bits*. Two things confirm this reading: AKS costs O((log x)^{11}) = L(1/3, 5.87), and
κ_ch = 8/15 is compared against ln x. On the misread version the step would be FATAL.

The three ranges then hold:
- **Lagarias–Odlyzko Thm 1.3** needs ln x ≥ 10·n_L·(ln d_L)^2, and the right side is only
  ≲ (ln N)^5.
- **Stark's lemma** needs ln((2d)!)/Λ to stay below 8/15. It tends to 1/3; numerically it is
  0.21–0.32.
- **Landau–Page** is applied with conductors ≤ exp((ln N)^2).

All three hold numerically already at ln N = 10^4.

The kernel argument:
- d is odd, so K has no quadratic subfield;
- L = K·F gives [x] = [D_F], so at most one exceptional class survives per field;
- the kernel then has dimension ≤ 2, so 3 kernel vectors give a genuine square.

The union bound (32/81)^{(ln N)^2} also checks. Gemini independently rates this the
strongest part of the paper.

### (4) Recursion constants — **SOUND**
- Λ(√N/2)/Λ(N) < 2^{−1/3} for all N tested.
- 21.15 + 104·2^{−1/3} = 103.70 < 104; the fixed point of the recursion is 102.5.
- The cost of requiring both cofactors to be products of r0 primes, −2 ln ν/Λ, rises toward
  3.0 from below. It is 2.59 at ln N = 10^4 and 2.97 at ln N = 10^60, inside the 3.1 budget.

Gemini's "how do the cofactors reach the fields?" objection is answered in the paper:
- the root step uses a *rational-side* special-q relation (Def 4.5(1));
- fruitfulness comes from Dixon-style blinding, since z_m is sealed and only z_m² is exposed
  (Lemma 5.3).

**The theorem is purely asymptotic.** ParamsValid first holds near ln N ≈ 3.7·10^7, i.e. for N
with about 1.6·10^7 digits.

### What the mechanism buys
The ingredients are:
1. random polynomials, with the randomness *reused* across the descent, made legal by the
   selection-weight trick;
2. an artificial smooth weight with a free integer factor, combined with Pólya–Vinogradov and
   an exceptional-modulus set, to avoid Siegel zeros;
3. huge character primes, so that effective Chebotarev applies;
4. self-reduction on √N-size cofactors.

The result is **rigour, not speed**. α stays 1/3, and the constant (105) is far worse than
heuristic NFS (≈1.92).

## 2. L[3/4] paper (`deterministic_factoring_l34`)

### Core mechanism
The paper computes an M̃ that is a multiple of p−1 for every p | N. Part I then splits N
deterministically in L[1/2] time.

To build M̃:
1. For each prime ℓ ∈ (B/2, B], enumerate *exhaustively* all U^4 linear perturbations of two
   preconditioned, totally real polynomials, with U = e^{0.69(ln N)^{0.75}}. This enumeration
   is the L[3/4] cost; 4 ln 2 < 3 gives the exponent.
2. Find exact relations ∏(a−θ2)^{e_a} = ±1 and ∏(a−θ1)^{e_a} = ±ℓ^E, using exact integer
   linear algebra plus unit cancellation.
3. Map these to Z/N to get ℓ^{2E} ≡ 1 (mod N).
4. Use Konyagin–Pomerance counting to show the index is small.

The existence of good perturbations is proved by averaging over a Gaussian distribution and
then found by brute force. Gemini agrees the algebraic mechanism is sound.

### Part I (deterministic QNR in L[1/2] via Walsh–Hadamard positivity, Lemma 5.1, l.1562)
It is cleanly argued, and I found no error. Well-definedness comes from units,
multiplicativity from short auxiliary ideals, and the χ(r) = −1 cases are absorbed by
b0(n) ≤ τ(n). Gemini rates it "genuinely promising".

Caution is still warranted. It would beat the Burgess/Vinogradov p^{1/(4√e)} barrier for
deterministic QNR finding. It rests on a new quadratic-field Burgess bound at X = q^{1/3} for
*semiprime* q (Lemma 6.3, l.1794), which I did not check.

### Most suspicious step: Prop 9.3 → Sec. 10 (likely GAP, not confirmed)
This chain runs from unconditional AP equidistribution (Prop 9.3, l.4029) to Gram-matrix
full rank (Sec. 10).

**Moduli far beyond the prime range.** The moduli reach e^{3(ln N)^{0.70}}, so
ln Q ≈ (ln B)^{2}. Character sums over primes up to B cannot be controlled individually at
such conductors (the least-nonresidue barrier). So the paper must:
- exclude moduli divisible by exceptional conductors (|E_hi| ≤ e^{14L^{0.345}});
- treat a possible Landau–Page character by "Dirichlet-series repulsion";
- use local zero-free discs that save only e^{−cL^{0.005}}.

**Fixed m.** The deterministic moduli P0·ℓ·|a−m| all share the same m, so they are not
random. Gemini claims this lets the exceptional set kill every (a, ℓ). I think that claim
overstates the risk:
- A = e^{0.69L^{0.44}} is much larger than |E_hi|;
- the paper handles E_med-divisibility explicitly (l.4535).

**Close pairs.** Gemini argued that the second moment needs short-interval bounds for smooth
numbers. The paper handles pairs with |a−a′| ≤ Δ_close = A·K1^{−1/2} (l.4526) using a 2-point
bound with loss e^{8L^{0.34}·lnL}, against a gain of K1^{−0.48} = e^{−0.48κL^{0.35}}. This
appears to be the same elementary fix-the-other-primes device as in the L[1/3] paper. Two
caveats:
- it only wins once L^{0.01} ≫ ln L;
- the extracted statement of Lemma 9.4(3) looks dimensionally garbled, so I could not verify it.

**Full rank.** Gram-matrix full rank must include archimedean log columns. Gemini notes these
are badly conditioned (singular values about e^{−0.69L^{0.75}}) unless preconditioned. I did
not check whether the paper preconditions them.

**Asymptotic only.** My crude relation-count check first succeeds for ln N ≳ 10^{45}.

## 3. Gemini second opinion — weighed

Files: `gemini/q1_L13.txt`, `gemini/q2_L34.txt`.

**L[1/3] paper.**
- Gemini calls (C) and (D) correct and (B)'s conditioning valid, and says there is no known
  barrier to this paradigm.
- Its claimed fatal gap (close-angle pairs) and serious gap (uniformity over path values) are
  both **already addressed in the paper**: Lemma 4.4(iii), Q_exc, and the wedge checks in
  AlgNode. Gemini only saw my summary.
- Its "Brun sieve gap" misreads Lemma 3.3, whose error term is 2ω(m′)/z, not 2^{ω}.

**L[3/4] paper.** Gemini says "reject, ~90%", based on two obstructions. Per §2, the paper
addresses both at least on paper. What remains are concrete checkpoints, not confirmed
fatal errors.

I do not adopt Gemini's rejections. I do adopt its checklist.

## 4. Implications for building toward P
- **No α-reduction is available.** Both papers are smoothness/index-calculus methods whose α
  comes from size-versus-smoothness balancing. Even if both are correct, they add rigour or
  determinism, **not a smaller α**. Neither suggests a route below L[1/3].
- **Tools worth reusing, if correct:**
  - selection-weight path telescoping, which rigorously reuses one random object across an
    adaptive descent;
  - Pólya–Vinogradov on a free factor as a Siegel bypass;
  - elementary short-AP upper bounds obtained by fixing most of a product of many primes;
  - Chebotarev certification with huge primes;
  - Walsh–Hadamard positivity for QNR.

  These would help *make a heuristic descent rigorous*, for example if a quasi-polynomial
  descent for Z were ever found (path P2).
- **Before building on these papers,** have experts verify Lemma 3.6, Prop 2.4, Prop 9.3,
  Sec. 10 and Lemma 6.3. Cite both papers as "claimed".
