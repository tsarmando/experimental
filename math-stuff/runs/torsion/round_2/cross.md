# Cross-draft verification of D1, D2 and D3

## Verdicts

**DRAFT D1: ACCEPT**, as an honestly labelled partial result. The assigned goal was to remove the $A<2$ restriction unconditionally, and D1 does not do that; it says so in §0 and §4. Target T2 explicitly allows a labelled GRH version, and that is what D1 proves: for a fixed non‑CM $E/\mathbb Q$ and every $A>0$, the bound $X^{-1/(81\max(A,1))}$, assuming GRH for $\zeta_{\mathbb Q(E[d])}$. I checked every step and found no mathematical error:
- **Lemma 2.2 (Burnside).** The orbit count is at most $I$, and $|C|/|G|\le I/\varphi(d)$.
- **Lemma 2.3 (Frobenius criterion).** Reduction is injective on $d$-torsion for $p\nmid d$ (Silverman, Prop. VII.3.1(b)).
- **Lemma 2.4 (GRH count).** The error bookkeeping holds:
  - The sum over at most $d^4$ conjugacy classes gives $h\log d_L\le5d^8\log(dN_E)$, which is absorbed using $d^4\le x^{1/2}$.
  - The Hensel bound $\log d_L\le 5d^4\log(dN_E)$ is correct.
  - The endpoint $+1$ for a prime $X$ is included.
- **Type I.** $\beta=1/(2\bar A)\le\frac12$ is admissible in Lemma 2.1, $y^\beta\le\max(\sqrt{\log X},10)$, and $Y^{-\beta}=X^{-1/(80\bar A)}$.
- **Type III.** $\Omega(b)\le79$, and the count is $252X^{-1/4}(r+1)^{80}$.
- **Conclusion.** The margin $X^{-1/(6480\bar A)}$ is correct.

Two fixes are needed, both citation-level only:
- The numbering of Serre (1972) and Serre (1981) is flagged by the draft itself and is unverified. The content (adelic open image; Hensel's discriminant bound) is standard.
- "Effective in $I_E$" should say "with $I_E$ bounded via Lombardo (2015)", so that $X_0$ is effective in $E$.

**DRAFT D2: ACCEPT.** It proves T1 for all $A>0$, with any exponent $c<1/\max(A,1)$, for models M1–M4\*, for both hierarchical and flat averaging (flat as claimed), and T3 for mixed unions. I checked the following:
- **Lemma 1.** The Schoof (1987) Thm 4.6 case analysis is right: $p\nmid t$ for $t\neq0$, and $t=0$ with $n$ odd gives $H(-4p)$. The orbit size is at most $(p-1)/2$, and $H\le6H_*$.
- **Lemma 3.** $\rho<1.0128$ and $3\rho\le3.04$. M3 counts affine successes $\sum(m-1)$. For M4 the factor-3 class comparison is correct.
- **Lemma 5.** The constant $(3X+1)/(X-1)\le4$ holds.
- **Theorem 1.** The constant chain $10\cdot150\cdot3^{1-1/B}\le4500$ holds.
- **T1.** $B>\bar A\ge1$, so $\alpha\in(0,1)$, and $A/B<1$, so $G\to0$.

**DRAFT D3: ACCEPT.** I checked:
- **Theorem A.** In (iv), $\sum_{d\le T}d\le T^2$, $X/d+1\le3X/d$, and $5\cdot1.061\le5.4$.
- **Theorem B.** It gets $\Pr_H\le3\mu_p$ exactly (sharper than D2's $3.04$). The weight ratios are below $1.013$.
- **Theorem C.** It needs only the Weil bounds and the trivial count of $9\sqrt X$ integers per value of $n$, so it is uniform over arbitrary families. The balancing $\delta+g(1-\beta)-\frac12=-\delta$ is correct.
- **Theorem C♯.** It is correctly labelled as conditional on Hypothesis H, not on GRH.
- **Prop. S and Theorem U.** These are fine.

D3's "0 GAPs" is accurate for its claimed results. However, two of its *unclaimed* remarks look wrong or weak; see heuristic discrepancies (b) and (c) below.

## Contradictions and consistency between drafts

- **No contradictions among claimed results.**
  - D2 Theorem T1 and D3 Theorem B give the same exponent, $\min(1,1/A)-\varepsilon$, from the same Deuring–Schoof lemma (D2 Lemma 1 is the same as D3 Lemma B.1).
  - D2's Proposition (no $c>1$, from $\Pr\ge1/(3X)$) matches D3 Prop. S ($X^{-1+\varepsilon}$ for $A<1$). So for $A\le1$, T1 is settled up to $\varepsilon$.
  - D3 Theorem C with $g=1$ gives exponent $(2-A)/(4A)$, which strictly improves ledger D2.1's $(2-\tilde A)/(5\tilde A)$. It is consistent with D1's remark that unconditional tools stop at $A=2$.
- **Heuristic discrepancies (not claimed, but they should be corrected):**
  - **(a) Sharp exponent for $\mathbb G_m$.** D2 suggests that $K=\mathrm{lcm}(1,\dots,y)$ with $y\asymp(\log X)^A$ gives success $X^{-1/A+o(1)}$, which would make $1/A$ sharp. D3 only puts the exponent in $[1/A,\,1/(A-1)]$, using a weaker construction. D2's heuristic is the better one. Proving either needs smooth values of $p-1$ (or smooth numbers in Hasse intervals) at $y=(\log X)^A$, which is open (GAP).
  - **(b) Adversarial families.** D3 says the barrier "fails for $A>3$" when an adversary picks the curve for each $p$. By Deuring, every $n$ in the open Hasse interval occurs. An interval of length $4\sqrt X$ should contain about $\sqrt X\cdot X^{-1/A}$ smooth (powersmooth) integers, which tends to infinity once $A>2$. So the heuristic threshold is $A>2$, not $3$. More generally, a window of width about $X^{g-1/2}$ heuristically contains smooth values iff $A>2g/(2g-1)$.
  - **(c) Consequence.** D3 Theorem C's range $A<2g/(2g-1)$ is therefore heuristically *sharp* for arbitrary families.

## Shared blind spots

1. **Structural barrier.** Following (b)/(c), no argument that sees only one value $n_p$ per prime and the Hasse window can pass $A=2$ for elliptic curves, or $A=4/3$ in genus 2. This covers D3 Theorem C and ledger D2.1. Going further unconditionally *must* use the arithmetic of the fixed curve: the distribution of $d\mid\#E(\mathbb F_p)$ through division fields, as D1 does under GRH. D1's §4 GAP points the same way. A possible unconditional lead is a Chebotarev Brun–Titchmarsh theorem (Thorner–Zaman). Its admissible range, about $\log x\gg n_L$, only reaches $d\le(\log X)^{O(1)}$, far short of $Y=X^{1/40}$. So this remains open.
2. **CM curves.** D1 excludes them because the Cartan-normaliser image has infinite index. The problem statement calls fixed CM curves elementary, but in the $\mathbb G_m$ sense, not for all $A$ in this averaged formulation. A GRH version should follow: the proportion of Cartan elements fixing a vector of order $d$ is $\ll\tau(d)/d$. No draft does this.
3. **Singular reductions in T1.** D2's M3 counts singular $(a,b)$ as failures. In the real algorithm a singular cubic mod $p$ gives a $\mathbb G_m$, $\mathbb G_a$ or torus group, where $[K]P$ can hit the identity. D3's ECM model conditions on nonsingularity instead. In both cases the effect is at most $\Pr[\text{singular}]=1/p\le1/X$, which is negligible against $X^{-c}$ for $c<1$. A one-line remark should be added.
4. **Practical ECM variants are out of scope everywhere.** This includes:
   - Suyama, Montgomery and Edwards families with forced torsion;
   - points obtained from a random $x$-coordinate (bias at most a factor of 2, but unproved);
   - stage 2, which is not a single $[K]P$.

   D2 lists these as out of scope; D3 does not mention them.
5. **Reduction from $\mathbb Z/N\mathbb Z$ to $\mathbb F_p$.** All drafts model randomness mod $p$. Uniformity mod $p$ follows from uniformity mod $N$ by CRT, but no draft states this.

## Relative strength

- **T1:** D2 and D3 are equivalent in exponent. D2 covers more models (M4, isomorphism-class sampling) and states flat-over-$(p,\omega)$ bounds. D3 has cleaner constants.
- **T2, unconditional:** D3 is best. It gives $(2-A)/(4A)$ for $A<2$ and extends to every $g$, including genus 2 for $A<4/3$.
- **T2, conditional:** only D1 reaches all $A>0$ (GRH, non‑CM). Its exponent $1/(81\bar A)$ is weak but positive.
- **T3:** D3 Theorem U is the broadest. It mixes $\mathbb G_m$ (random and fixed base), the $p+1$ torus, Williams' $p+1$ method, ECM and abelian varieties. D2's version is a subset, and D1's covers only its own setting.
- **Still open across all three drafts:**
  - unconditional T2 for $A\ge2$;
  - any GRH result for CM curves at large $A$ (no draft attempts this);
  - lower bounds or counterexamples for $A>1$.