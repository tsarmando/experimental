# R3 — Forced algebraic splitting vs Dickman ρ (Wall II experiment)

**Verdict.** Forced factorisation gives no smoothness gain once you measure the right size. A value
V = ∏V_i that splits for algebraic reasons is B-smooth about as often as *independent random integers
the sizes of its pieces* (after the Murphy-α correction). The large gain over ρ(u_total) is an artefact
of measuring against the total size. In an NFS setting the size that Lemma 1 / axiom N1 constrains is the
size of each irreducible piece, and N2 (Dickman) holds piece by piece within our resolution. What is
left is local (Murphy-α-type) structure. It moved log-size by ≤ 4.2 nats at degrees ≤ 16, did not grow
with degree, and is heuristically o(log V) asymptotically. So it can change neither 1/3 nor (heuristically)
the constant.

## Method
- Smoothness: gcd against the primorial of B (gmpy2), B = 2^16 and 2^20. Values are 55–112 bits (u ≈ 3.5–7).
- Every structured value V gets **size-matched controls**: uniform random integers within ±12.5% of
  |V| (C), of |V|e^{α} (Ca), and of each piece |V_i|e^{α_i} (Cpa, which requires every piece to be smooth).
  α is computed per binary form over coprime (a,b), with p ≤ 2^14.
- Samples are coprime (a,b) from a box calibrated so the median |V| ≈ 2^T: 10^3–4·10^5 per cell
  (cells with fewer than 20 hits are noise).
- Code is in `scripts/`; data and tables are in `out/`.

## 1. Cyclotomic and Aurifeuillian families (`out/exp1_table.txt`)
The families are a^k−b^k = ∏_{d|k}Φ_d(a,b) for k ∈ {2,3,4,6,8,12}, the Aurifeuillian splits
a^4+4b^4 = (a²+2ab+2b²)(a²−2ab+2b²) and a^6+27b^6 = (a²+3b²)(a²+3ab+3b²)(a²−3ab+3b²), and the
irreducible Φ_12(a,b) as a control.

| family (T=96, B=2^16) | hits | S/Ca (total size) | S/Cpa (pieces) |
|---|---|---|---|
| a^4−b^4 | 2420 | 807 | 0.90 |
| a^6−b^6 | 11717 | 1674 | 0.98 |
| a^12−b^12 | 4650 | 1550 | 1.14 |
| a^6+27b^6 | 5590 | 799 | 0.88 |
| Φ_12 (irreducible) | 5 | 0.5 | 0.8 |

- The gain against total size is large (×10 to ×1700) and grows with size. It is predicted by Dickman applied
  to the pieces: ln(S/Ca) = 1.07·ln(∏ρ(u_i)/ρ(u)) + 0.06 (corr 0.96, 24 cells).
- **Residual** ln(S/Cpa): mean −0.08, sd 0.09. The fit gives −0.0024·T + 0.04·(#pieces), with no
  significant trend. Pieces show no correlation bonus. The small
  negative bias is second-order: α corrects only the mean valuation.

## 2. NFS-like norms in fields with many subfields (`out/exp2_table.txt`, `out/exp2_B20_table.txt`)
We took norms F(a,b) = b^n f(a/b) for f = Φ_m (n = 2…16; m = 24, 48, 60 have many subfields),
Q(√2,√3), Q(√2,√3,√5), and generic S_n forms x^n+x±1 on the same (a,b). Results:

- S/C (raw size) is 0.3–1.0, and the shortfall matches α > 0. Cyclotomic polynomials have *no* roots
  mod p ≢ 1 (mod m), so small primes are scarcer. For S/Ca (α-corrected), the hit-weighted means are
  −0.23, −0.13 and +0.06 nats (T = 64, 80, 112). The slope in n is −0.002, +0.006 and −0.02 per degree
  (`out/exp2_fit.txt`): **no growth with degree or size**. Generic S_n fields match.
- Subfields cause no splitting: if θ generates K, the norm form of a−bθ is irreducible. For a subfield
  element, N_K = N_L^{[K:L]}. The ×75–×1000 "gain" for a−b√3 in Q(ζ_12) is just sieving in Q(√3).

## 3. How the advantage scales, and whether it can change α (`out/exp3.log`)
For pieces of sizes v_i (in units of log B) with Σv_i = u, the gain is
ln∏ρ(v_i) − ln ρ(u) ≈ Σ v_i log(u/v_i). This is exp(Ω(u log u)) exactly when a constant fraction of the
size sits in pieces with v_i ≤ u^{1−ε}. In the GNFS parameter regime, 2^k−1 with highly composite k gives
gain/(u ln u) = 0.84–0.95 for log₂N = 512…2^20. **Against total size, forced splitting does reach
exp(Ω(u log u)).** This changes nothing, for three reasons:

1. **Wrong yardstick.** V is smooth iff every V_i is, and the measured probability is ∏P(V_i smooth)
   to within e^{±0.1}. Splitting is therefore equivalent to having the pieces as separate values. The
   question is whether each *useful* piece is small, and Lemma 1 / N1 governs exactly that.
2. **Which piece carries the relation.** If f = ∏f_i is reducible, any ring map Z[x]/(f) → F_p factors
   through one component. Only that irreducible piece's smoothness matters, and the other pieces are
   waste. If several components
   map to Z/N (multiple-field NFS), each pair (f_i, g) obeys Lemma 1 separately. MNFS uses an
   **OR** (g together with any one f_i), which adds probabilities and changes only the constant
   (1.923 → 1.902, Coppersmith). It stays L[1/3]. 
   Splitting that happens only on a thin set (where F(φ(s,t)) factors) means φ₁−φ₂θ = u·v in K[s,t],
   with u and v of degree up to n−1 in θ. That is higher-degree sieving, whose rational images are larger, not a
   free set of linear relations.
3. **Local structure (α) is lower order.** α shifts ln V, so it changes ln P by about (α/ln B)·ln u;
   it is not a probability multiplier. Measured |α| ≤ 4.2 nats against ln V ≈ 40–78 nats, flat in n.
   Asymptotically, forcing n roots mod every p ≤ P by CRT raises ln‖f‖ by about P and lowers α by about
   (n−1)ln P. The optimum P ≈ n gives a net change of ln V = O(n log n), or O(n log log N) in Gemini's
   variant. With n ≍ (log N/log log N)^{1/3}, that is o(log V) with log V ≍ (log N)^{2/3}(log log N)^{1/3},
   so it changes o(1) of the constant. **Caveat (Gemini, correct):** the trivial bound
   −α ≤ n·ln B is Θ(ln V) and *would* move the constant. Ruling it out for arbitrary f needs the CRT
   cost model, or GRH-type explicit-formula bounds on how many small primes split completely. This is
   heuristic, not proved.

**Fit summary.** Gain ≈ 1.07·[Dickman on the pieces], residual −0.08±0.09 nats, flat in size, piece count
and degree. Constants only.

## Gemini critique (`gemini/r3_forced_splitting_critique.txt`), weighed
- *Accepted:* (a) My first draft treated e^{−α} as a probability factor. Fixed above. (b) The α bound
  is heuristic and needs GRH or the CRT cost model; I added the caveat. (c) MNFS uses OR, not AND. Fixed;
  the conclusion is unchanged. (d) The thin-set factors are degree ≤ n−1 elements, not linear ones. Fixed.
  (e) u ∈ [3.5, 7] is far from the asymptotic regime, and the residual bias of −0.08 is comparable to
  Dickman's O(1/log B) error. Hence I used empirical controls rather than ρ.
- *Partly accepted:* in small characteristic, Frobenius additivity drives the descent, not just X^q−X
  splitting. Still, over Z no forced splitting yields *linear, low-height* pieces: only Φ_1 is linear.
- *Noted:* Kleinjung's negative α, MPQS and MNFS beat naive ρ only by constant-level amounts.

## Consequence for Wall II
Axiom N2 survives this test. Values with forced factorisation are Dickman-random *piecewise*, and the
pieces are what N1/Lemma 1 bound. Going below L[1/3] would need a family where the **relation-carrying**
irreducible norm beats ρ at its own size by exp(Ω(u log u)). Forced splitting into independent-sized
pieces cannot supply that, and field structure (subfields, abelian Galois group) changes only α.

**Limits:** small u; only linear (a−bθ) sieving; only abelian and S_n fields; the α asymptotics are heuristic.
