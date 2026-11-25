# P2 — dlog-transfer: can the small-characteristic collapse transfer to integers?

Status: round 1. Nothing here is a proof. The sources are unreviewed Cogentic papers; only their
expository descriptions of the mechanism were used (DLP paper §1.2; factoring paper §1 and ladder (3)).

(Report text from the P2 agent's final reply; saved to the branch by the director after the user
approved agents' report files. Harness had blocked the agent's own write.)

## 1. Mechanism dissection

A quasi-polynomial descent needs (a) a polynomial-size factor base and (b) a step taking a target of
size D to children of size ≤ D/c (or ≤ D/B, B → ∞) that succeeds with probability 1/poly
**independent of D**. In small characteristic four features supply this:

1. **Additive Frobenius + low-height presentation.** F_{q^k} = F_q[x]/(h1 − x^q h0), deg h_i ≤ 2
   (Cogentic / Kleinjung–Wesolowski use an elliptic presentation φ_q(I0) = I0 + Q, where T^q becomes
   the degree-2 function x̃_P). Load-bearing identity:
   (A/B)^q − A/B = (A^(q)(x^q)B − A B^(q)(x^q))/B^{q+1}: the LHS splits into q+1 known factors and the
   numerator has degree O(deg A). What does the work is additivity, not the short SLP of x^q − x.
2. **Rational fixed locus.** x^q − x = ∏_{a∈F_q}(x − a): fixed points are the factor base; the PGL2(F_q)
   orbit gives ≈ q^3 completely split identities.
3. **Large constant field, small monodromy.** Pencils specialised over a big constant field split with
   probability ≈ 1/|G| (Chebotarev), G = PGL2(F_q) (BGJT/Bluher) or AGL_N(F_{q0}) × S_{N_R} (Cogentic).
4. **Additive size / subfield restriction.** Not special: integers have the same ρ(u) statistics; the
   Cogentic factoring ladder already shrinks log-size by (3/4)^2 per step with depth O(log log N).
   (Classical GNFS factoring has no descent tree; special-q descent appears in NFS-DL and Cogentic.)

**The integer bottleneck is the per-node success probability ρ(u) ⇒ L[1/3]. A transfer must supply
features 1–3; a better tree does not help.**

E2 (`out/e2_monodromy.txt`): fraction of B ∈ F_{p^4}* with X^{p+1}+BX+B splitting completely:
3.75e-2, 8.0e-3, 2.9e-3 for p = 3, 5, 7 — matches p^{-3}, vs 1/(p+1)! for a random polynomial
(118× advantage already at p = 7).

## 2. Analogue table

| Feature (char p) | Integer / Z/NZ analogue | Status |
|---|---|---|
| Frobenius ring endomorphism (power = substitution) | a ↦ a^N on Z/NZ-algebras | Additive iff N prime (binom(N,k) ≡ 0 mod N). In char 0, A(x)^q ≠ A(x^q). **Fails.** |
| Low-height presentation x^q ≡ h1/h0 | N = F(m), F small height (SNFS) | Special N only; still L[1/3, 1.53]. Galois automorphisms have degree 1 ⇒ constant-factor gains (Galois NFS, TNFS). |
| Fixed points of high-degree map are base-rational | x→x^k, CM endomorphisms, Chebyshev/Lattès over Q | Fixed points in cyclotomic/ray-class fields of growing degree; Mazur–Merel bounds rational torsion. **Fails.** |
| x^q − x = ∏(x−a) with polylog SLP | F ∈ Z[x], short SLP, many small integer roots | Sparse impossible (Descartes). Short SLP open (τ-conjecture, "d-gems"). Factors only if roots are *dense* (∏_{i≤n}(x−i), n ≳ p^{1/2}; Lipton '94, Cheng). No height collapse without feature 1. |
| Kummer x^e ≡ h(x) | x^e − 1 = ∏(x − ζ^j) in Z[ζ_e] | Factors are Galois conjugates: norms don't shrink, degree φ(e) grows; no additive collapse. **Fails.** |
| Implicit Frobenius mod unknown p | identities holding only in the F_p component | A relation true mod p but not mod N is itself a gcd factoring event ⇒ p−1, Bach–Shallit Φ_k, ECM (P4). |
| Large constant field, 1/\|G\| splitting | Z has constants {0, ±1} ("F_1") | Hilbert irreducibility: split specialisations thin. Prime-field DLP has k = F_p, but linear factors force factor base of size p. |
| Subfield tower | none in Z/pZ; TNFS/exTNFS towers | Only the constant changes; still L[1/3]. |

**Literature.** No credible L[α<1/3] heuristic for general factoring or prime-field DLP. GNFS, MNFS,
SNFS, TNFS/exTNFS are all L[1/3]. BGJT degrades as characteristic approaches L(1/3)
(GKZ survey, arXiv:1604.03837). Schnorr 2021 refuted (Ducas).

## 3. What an integer descent would need

**Additive-Frobenius presentation lemma (needed; open; expected false).** For every N, computable in
poly(log N): a ring R → Z/NZ, θ ∈ R, endomorphism Φ of R with polylog cost and degree D ≫ polylog, with
- (P1) Φ additive and multiplicative, Φ(A) = A^D;
- (P2) Φ(θ) = h(θ), h of bounded height;
- (P3) fixed locus of Φ splits into poly(log N) bounded-size elements;
- (P4) pencils split w.p. ≥ 1/poly(|G|) over a parameter set of size ≥ |G|^2.

(P1) holds for Z/NZ-algebras only when N is prime, and is impossible in characteristic 0 for D > 1.
Only (P3) survives as a separate object: short SLPs with dense integer roots (P3's territory).

**E1** (`scripts/e1*.py`, `out/e1*.txt`): squaring towers f_1 = x², f_{k+1} = monic quadratic in f_k
(SLP length ≈ 2K). Depth 4: 16 integer roots, s = 67405, roots ±{106,126,141,178,189,218,227,237},
verified (`out/e1_verify.txt`). Depth 5 (32 roots): none for s ≤ 10^9 (306 depth-4 and 5.4M depth-3
cases with ≥ 8 representations). Gemini claims depth 5 ⇔ open size-16 ideal PTE problem (record size 12,
Borchert–McKenzie–Reinhardt 2013) — **unverified**.

## 4. Candidates considered

- CM curves over Z/NZ: Frobenius only per component ⇒ ECM. **Dead.**
- Z[ζ_m]: norms don't shrink. **Dead.**
- Λ-rings / Borger F_1: ψ_k on Z[x] not additive. **Long-shot**, no computational handle.
- Z/NZ as constant field of a curve: no field, no Chebotarev, no Frobenius. **Dead.**
- Reduction factoring → DLP in F_{2^n}: none known; lifting destroys additivity.

## 5. Adversarial check (Gemini; `gemini/candidate_critique.txt`)

Accepted corrections: mechanism is additivity, not SLP length; Lipton needs dense roots; AKS phrasing
fixed (binomial-coefficient statement); X^3+BX+B example uninformative (thin-set claim stands);
F_p-DLP has a large constant field but fails on factor-base size; "descent tree" applies to NFS-DL and
Cogentic, not classical GNFS. PTE record / BMR citation unverified. Gemini agrees: no sub-L[1/3]
classical algorithm known.

## 6. Verdict

**Dead as a standalone path; live residue merges into P3 and P4.**
1. P3: non-symmetric / mixed-degree towers; target dense-root SLPs; check PTE and d-gem records.
2. P4: lemma "a mod-p-only relation is a gcd event" ⇒ implicit-Frobenius methods = group-order info.
3. Optional: short note proving no additive power map in char 0 or over composite Z/NZ.

Sources: GKZ "Indiscreet logarithms" (arXiv:1604.03837); BGJT (arXiv:1306.4244);
Lipton, ANTS 1994 (doi:10.1007/3-540-58691-1_45); Regan, "Getting to the Roots of Factoring".
