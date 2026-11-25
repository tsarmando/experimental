# R2-C — second-pass audit of the Cogentic L[1/3] and L[3/4] papers

## Scope and method
- **Checked:** the five steps that P1 left unchecked. Line numbers refer to `sources/*/paper.txt`.
- **Checks script:** `scripts/r2c_checks.py`, with output in `out/r2c_checks.txt`.
- **Gemini:** an adversarial check on the QNR chain, given verbatim excerpts. Output is in
  `gemini/qnr_lemma51_63_64.txt`; see §6.

**Bottom line.** I found **no gap and nothing fatal** in any of the five items.
- The concerns P1 raised are each answered explicitly in the text.
- My main correction to the brief: **Lemma 6.3 is not the step that breaks the barrier.** It is a
  standard Burgess argument in 2-D, working inside the classical Burgess range. The new ingredient
  in the deterministic-QNR claim is Lemma 5.1 (Walsh–Hadamard positivity across 2^K quadratic
  fields). I re-verified Lemma 5.1 case by case and by brute force.
- Every theorem holds only for astronomically large inputs, though each is effective in principle.

## 1. L[1/3], Lemma 3.6 (l.1943–2283) and whether the moduli avoid F_bad — **SOUND (at audit depth)**

**Where the AP modulus comes from.** It arises in the second moment of the node weight (Lemma 4.4,
l.2962–2985). The coefficient shift is `3·P_anc·(b2X − a2Y)·Σ w_s X^s(−Y)^{n−s}`. At a1 this
evaluates to `z0 + m1·S_n(w)`, where:
- m1 = 3∏Δ_t(a1)·|b2a1 − a2b1|/q, on the f1 side;
- m2 = q·m1 = m_AP(a1, a2), on the f2 side.

So the modulus is a **deterministic function of the pair (a1, a2)** and the ancestors. It is not
random. The algorithm **never computes or checks F_bad**, which is analysis-only: Def 2.7 lists
θ_ls and T_Mel as "never computed".

**How it is handled.**
- **One fixed bad set.** S_bad is the union of F_bad(y_{k,ℓ}, u0) over the whole parameter grid.
  The tuned y* always lies on that grid (l.761, 968), so S_bad covers every (y1, u0) actually used.
  It depends only on N.
- **Most pairs are clean.** Lemma 3.6(4) proves that, for each a2, at most L(1/3, 1.50) points a1
  have an m_AP(a1, a2) divisible by some f ∈ S_bad. A box has |A0| ≥ L(1/3, 3.99) points.
- **Proof of that count.** I checked it:
  - write f'' := f/gcd(f, 3), which is coprime to q because q ∉ Q_exc;
  - pigeonhole over the V ≤ r+1 linear forms;
  - CRT, then the sublattice bound (3.2): one point per congruence modulo f0♭ > E_q²/q;
  - the alternative f♭ ≤ H0 = L(4.2) is impossible, because the product of the three classes is at
    most L(8.25) < L(10.6) ≤ f''. Here B = L(1/3, 18), so (B^0.99)^{3/5}/3 = L(10.69).
- **Where unclean pairs go.** Lemma 4.4 sorts pairs into classes (i)–(iii). Non-admissible pairs
  (class ii) cost L(1/3, −0.53)·µ²; close pairs (class iii) cost L(−0.05)·µ².
- **Exceptional special-q primes.** Q_exc is never checked either. Lemma 3.6(3) charges children
  whose primes fall in Q_exc to the bad set E_sk, at relative cost L(−0.93).

**Caveat: effectiveness only.** The count V^{ω(f0♭)} = L(1/3, 26·ln(0.6·lnlnN)/lnlnN) is o(1) only
very slowly. It is about L(1/3, 3.5) at P1's ParamsValid threshold (ln N ≈ 3.7·10^7), which would
break the stated L(1.50). The stated bound holds once lnlnN ≳ 100 (`out/r2c_checks.txt` §C). The
proof of Theorem 1.1 enlarges N0 to absorb this, so it is not a gap. But P1's "valid from
ln N ≈ 3.7·10^7" understates the true threshold.

## 2. L[1/3], Prop 2.4 (l.525; proof l.4242) and Lemma 4.3 (l.2603–2830) — **SOUND**

**Prop 2.4.** I verified the induction line by line. It writes S_k = (−b)·S_{k−1} + a^k·w_k, and
uses three facts:
- the solutions t of a^k·t ≡ z (mod |b|) form an AP with step C;
- a sum-versus-integral comparison for a unimodal function costs 5C‖g‖∞;
- ε_k ≤ (1 + C/2W0)·ε_{k−1} + 2C/W0, so ε_n ≤ 4nC/W0.

Summing over |z| ≤ R_n gives the error 9n(n+1)C/W0. The layer-cake decomposition into averages over
symmetric intervals is exact. In Lemma 4.4 it is used with C = a1, and the remark there gives
9n(n+1)a1/W0 ≤ L(2/3, −7).

**Lemma 4.3.** There are two AP moduli:
- **First moment:** the modulus is a ≤ E_q0. Pairs with a divisible by an element of S_bad are
  removed explicitly (B_bad-a, a fraction L(−9.1)). The condition gcd(g0, a) ≤ B^{1/4} fails only
  with probability L(−0.44).
- **Second moment:** the modulus is D ≤ L(4.01). This is below every element of S_bad (all exceed
  L(10.68)), so it is automatically clean.

The slope-bin bound feeds Lemma 4.4(2), class "adjacent bins" (l.3109).

## 3. L[3/4], Prop 9.3 → Sec. 10 full rank — **SOUND at audit depth (no GAP located)**

P1 marked this "likely GAP". The three concrete worries are each addressed in the text.

**(a) Moduli far beyond the prime range.**
- E_med and E_hi (l.3699–3702) are defined through zeros of L(z, χ*) in
  Ω0 = {Re z ≥ 1 − L^{−0.355}, |Im z| ≤ T*}. A Montgomery zero-density count gives
  |E_hi| ≤ e^{14L^{0.345}}.
- For a character outside both sets, Lemma 9.2(1) (proof l.3797) bounds the prime sum over
  (B^{1/2}, B]. It uses a **local** zero-free rectangle of height 2H = 2L^{10}, plus
  Borel–Carathéodory (|L'/L| ≪ ln(d0·T)/ν) and Perron. The dependence on the conductor is
  logarithmic, which is the correct type. So conductors around e^{3L^{0.7}} are harmless once
  0.17·L^{0.005} beats ln of a polynomial in L.
- The Siegel-type character χ̃ is handled by "repulsion": a Landau–Page zero pushes χ̃(p) towards
  −1, which makes the twisted Euler product *small*, not large. The direction is right, and no
  lower bound on 1 − β is needed.

**(b) The shared deterministic m.** For both E_med and E_hi (l.4536–4570):
- the conductor must leave a large cofactor dividing |a−m|, |a′−m| or |a′−a|;
- its shortest prefix h0 has density about 1/h0 among the a's, because A = e^{0.69L^{0.44}} far
  exceeds h0;
- for prime factors larger than A, the bound 1/(Aw) applies;
- the sum Σ_{h|d0} h^{−1/2} ≤ e^{O(L^{0.35})}, which I checked.

So Gemini's earlier claim that "a fixed m lets E kill everything" is refuted: |E_hi|·(B^{−9} + …)
is negligible.

**(c) Conditioning of the log columns.** The paper does precondition them (l.4766–4779):
- A* is split into 2d+1 intervals, each placed next to a root θ_{i,s}/A;
- the averaged arch matrix M_avg has diagonal κL^{0.31} against off-diagonal Frobenius norm
  ≪ L^{0.30}·lnL;
- this gives a smallest eigenvalue ≥ L^{−3}, not e^{−0.69L^{0.75}}.

**Margins are asymptotic only** (`out/r2c_checks.txt` §C):

| step | holds only once |
|---|---|
| Lemma 9.2(1) / Prop 9.3: e^{−0.17L^{0.005}} must beat L^{5.4} | ln N ≳ 10^{970} |
| Sec. 10: diagonal dominance | ln N ≳ 10^{400} |
| Sec. 10(d): the E_hi bound | ln N ≳ 10^{134} |

**Not checked:** the Lemma 9.4/9.5 two-point bounds. The extracted Lemma 9.4(3) is still garbled,
so I could not verify it.

## 4. L[3/4], Lemma 6.3 (l.1794) — **SOUND; it does not exceed Burgess's range**

**Why the barrier is not broken here.** Lemma 6.3 bounds Σ χ(φ_F(γ)) over γ with |N(γ)| ≤ W.
Measured by the number of points (about W):
- the 2-D shift argument gives |S| ≪ W^{1−1/r}·q^{(r+1)/(4r²)};
- so the bound is nontrivial for W > q^{(r+1)/(4r)}, which is q^{0.281} at r = 8;
- the paper uses W ∈ [q^{0.3}, q^{0.4}], with saving q^{−0.0023} at q^{0.3};
- the claimed q^{−1/4000} is conservative. The paper's exponent sum is exactly −1/640, which I
  re-added.

**Steps checked.**
- **Collisions:** γ1β2 − γ2β1 ∈ b·q_F with norm ≤ 16·N_b·W·A² < N_b·q, so it must vanish.
- **16th-moment types I/II/III:** includes the semiprime q = p1·p2 with small p1. Type III gives
  q^{3/2}·p1^{−15/2}.
- **Hölder exponents:** (7/8, 1/16, 1/16).

**Where the novelty actually lies: Lemma 5.1(2).**
- I re-derived all four prime-power cases.
- I brute-forced Σ_ℓ b_ℓ(n) for K = 3, 4 over random n (§B):
  - with the compositum-forced F₂-linear signs: **0 negatives in 4,000** trials each;
  - with arbitrary signs: 116/4,000 and 212/4,000 negatives, minimum −224.

  So positivity rests exactly on the biquadratic identity χ*_ℓ1·χ*_ℓ2·χ*_ℓ3 = χ(r). That identity
  follows from (H2), which the algorithm verifies by enumerating units and short generators in every
  compositum E_{ℓ1,ℓ2}.
- **Lemma 6.4's arithmetic closes.** It needs:
  - K ≈ L^{1/2}/6, so 2^K ≈ e^{0.12L^{1/2}} beats u^u;
  - D ≤ e^{O(√L·lnL)} ≤ q^{1/200}.

  But the divisor constant C_* = ∏_{ℓ<2^{800}} … makes ln C_B′ ≈ 10^{234}, which forces
  m_thr ≈ 792. Theorem 1.2's L[1/2] bound therefore only applies for **ln p ≳ 10^{238}**. It is
  still an honest O()-statement.

**Not checked, but needed:**
- Lemma 3.1(3): compatible square roots via the 2-Sylow subgroup (the idea is sound);
- Lemma 4.2: deterministic unit and generator enumeration in biquadratic fields within L[1/2];
- Lemma 2.3(3): Ψ_{P_K q}(X, Y) > X·(25 lnX)^{−u}.

**Toy check (§D).** Sums Σχ(a+bs) over Gaussian integers cancel; this is consistent with
Lemma 6.3 but is not evidence for it.

**Net.** If deterministic QNR in L[1/2] is wrong, the error is not in Lemma 6.3, and I could not find
one in Lemma 5.1 or 6.4. The remaining candidates are the algorithmic lemmas 3.1(3) and 4.2, and
Lemma 2.3(3). The idea itself is novel and coherent: multiquadratic Walsh–Hadamard positivity
removes Vinogradov's tail cancellation for any u.

## 5. Lean formalizations — **NOT RELEASED**
- The repo
  https://github.com/google-research/google-research/tree/master/cogentic_research_papers/{integer_factorization,deterministic_factoring_l34,discrete_logarithm}
  holds only `README.md` and `paper.pdf`. The last commit is 2026-11-25.
- The READMEs say a "complete, unconditional, Mathlib-only Lean 4 (v4.35.0 / v4.33.0 for L[3/4])
  formalization … will be released in a companion submission."
- GitHub searches and arXiv 2609.40324 / https://sites.google.com/view/cogentic show no Lean link.

There is nothing to install yet.

## 6. Gemini adversarial check
- The prompt gave verbatim excerpts of Lemma 5.1, Prop 6.2, Lemma 6.3 with its proof, and
  Lemma 6.4. It asked Gemini to refute (a) "6.3 lies within Burgess's range" and (b) "5.1(2) has no
  error". Output is in `gemini/qnr_lemma51_63_64.txt`.
- The first run was cut off by a quota reset, and I re-ran it.
- Verdict: **NO ERROR FOUND**, with confidence ≈ 90–95%. Gemini independently confirms that
  Lemma 6.3 stays inside Burgess technology. It also confirms the semiprime case, the real-quadratic
  unit-domain decomposition, and D-uniformity (near D ≈ q^{1/200} the bound becomes trivial, not
  false).
- Gemini agrees that the method does not bound the least nonresidue n_p. It finds QNRs among
  residues a + b·s_ℓ that are *large* mod p, so no known barrier is contradicted.
- It points to the same remaining risk I found: Lemma 3.1(3), which produces compatible square roots
  mod N from M̃ through the 2-Sylow subgroup, and Lemma 4.2 (enumeration).
- My view after this round: deterministic QNR in L[1/2] is the most likely of these claims to be
  **correct and new**. It deserves expert attention.

## Summary table
| item | verdict | location |
|---|---|---|
| L13 Lemma 3.6 + avoidance of F_bad | SOUND (effective N0 ≫ ParamsValid) | l.1943–2283; used at l.2985–3080 |
| L13 Prop 2.4 | SOUND | l.525, l.4242 |
| L13 Lemma 4.3 | SOUND | l.2603–2830 |
| L34 Prop 9.3 → Sec. 10 | SOUND at audit depth; Lemma 9.4/9.5 not checked | l.4029, 4536–4570, 4766–4779 |
| L34 Lemma 6.3 | SOUND, classical range; the novelty is Lemma 5.1 | l.1794–2110; l.1562–1700 |
| Lean release | not released | READMEs |

Neither paper lowers α below 1/3: they buy rigour and determinism, not speed.
