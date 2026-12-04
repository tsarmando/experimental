# Cross-draft verification, round 3

**Scope of this check.** The harness cut every draft at about 23k characters. I could therefore check only the visible parts:

- **D1:** Section 1 through the proof of Theorem 1. Theorems 2–3 are not visible.
- **D2:** up to Lemma R3.4.
- **D3:** up to the middle of the proof of Theorem 4.1(2).

The cut is not counted as a defect of any draft. Any claim whose proof lies past the cut is marked *unverified here* and must be confirmed by the per-draft verifiers.

## 1. Consistency between the drafts' exponents

| Setting | Draft | Exponent claimed | Mechanism |
|---|---|---|---|
| Averaged ECM (T1) | D3 Thm 4.1 | $1/\max(A,1)$, all $A>0$ | Ledger D1.4 (class-number short-interval averaging) + D1.5 + L6 |
| Fixed $E/\mathbb Q$ (T2) | D1 Thm 1 | $1$ for $A<1$; $\frac{2-A}{2A}$ for $1\le A<2$ | Gauss sum + D2.3(2) (Brun–Titchmarsh) + D2.1 |
| $g$-dim abelian varieties, any family | Ledger L12, $g=1$ | $\frac{2-A}{4A}$ | Case split on $m_p$ |
| $\mathbb G_m$ / $p+1$ torus | Ledger L8 | $\beta_*\to 1/\max(A,1)$ | — |
| Tori $\Phi_m(p)$, $m\ge3$ | D2 R3.4 | $\beta/2\to\frac1{2\max(A,1)}$ | Extracting a divisor in $(X^{1/2},X]$ |
| Genus 2, full moduli | D2 R3.11 | needs $A<4/3$ | Same as L12 with $g=2$ |

There are **no contradictions**:

- The fixed-curve exponent (D1) is below the averaged one (D3) by exactly the Brun–Titchmarsh loss of $X^{1/2}$ per group order. That is as expected: for a fixed curve there is no Deuring/class-number smoothing over curves.
- D1's exponent is exactly twice L12's at $g=1$, which matches its claim.
- D3's exponent matches the $\mathbb G_m$ barrier (L8), which is the natural heuristic ceiling.
- Every draft respects the ledger exclusions: all bounds have a threshold $X_0$ (or $X\ge10^5$ with sub-polynomial factors), and no draft claims an exponent above $1$.

**Observation on D3.** Its main upper bound follows almost immediately from results already in the ledger. D1.4 together with D1.5 gives $\mathrm{avg}\,\mu_p \ll X^{-1}(\log X)^4\,\Psi(3X,y) = X^{-1/A+o(1)}$, and L6 converts this to every ECM model. The round-2 exponent $\frac1{2\max(A,1)}$ was therefore never the limit of the ledger's own tools. This is not a defect, but D3's improvement is an assembly of existing results, not a new technique.

## 2. Blind spots shared by the drafts

1. **The same obstruction blocks both open problems (D1 and D2).** Every route to large $A$ needs a bound like
   $$\#\{p\in[X,2X] : n_p \in \mathcal N\} \le X^{1-c},$$
   where $\mathcal N$ is a set of about $X^{1-1/A}$ integers of the form ($S$-unit) × (small cofactor).
   - Per-value Brun–Titchmarsh gives $X^{1/2}\cdot|\mathcal N|$, which works only for $A<2$ (D1).
   - For genus 2, the missing per-order bound $p^{-3/2}$ is the same problem one dimension up (D2, R3.12).
   
   Neither draft tries an averaged or large-sieve bound over the *set* $\mathcal N$, which is what D1's assigned direction explicitly asked for. Neither tries a GRH/Chebotarev route through $\mathbb Q(E[d])$ for $d\in S(K)$, $d>X^{\eta}$, which would at least give a labelled conditional result for all $A$.
2. **None of the drafts uses the addition-chain structure.** All of them reduce to "$K\le 2^s$". That is fine for upper bounds. But it means no draft looks for a counterexample in which the chain structure matters. A counterexample can only beat the bounds through the $\Psi$ term, and D3's upper bound already caps that at $X^{-1/A+o(1)}$ for averaged ECM.
3. **The halving at the $(X^{1/2},X]$ split.** D2's torus bound (R3.4) and the round-2 T1 bound both lose a factor of 2 in the exponent by extracting a divisor $d\in(X^{1/2},X]$ (D2.2(2)). For tori $\Phi_m(p)$ with $m\ge3$, $\Phi_m(p)\asymp X^{\varphi(m)}$ is not a short-interval quantity. D3's Gauss-sum interchange does not carry over directly: residue-class counts with $d>X$ get no saving. So $\frac1{2A}$ may be a limit of the method, not the truth. D2 should say this rather than present $\beta/2$ as natural.
4. **The T3 affine-chain variant (D3 Thm 4.3, unverified here).** If $\gcd$ is taken with intermediate chord/tangent denominators, success at a step means
   - $\mathrm{ord}(P)\mid k_i$, or
   - $\mathrm{ord}(P)\mid(k_i\pm k_j)$ (an addition with equal $x$-coordinates), or
   - $\mathrm{ord}(P)\mid 2k_i$ (doubling a 2-torsion multiple).
   
   That is $O(s^2)$ exponents, each below $2^{s+1}$, so the union bound still works with $B_{\rm fam}$ raised by $2A$. The per-draft verifier should check that D3 counts the $\pm$ differences, not only the prefixes $k_i$.

## 3. Draft-specific findings

**D1, visible part.**
- I re-derived the following and they are correct:
  - Lemma 1: constants $504$ and $9$, and both weight ratios (6 and 9).
  - Lemma 2: the bound on $N/R$, the final collection of exponents, and the role of $\log3<\log X/\log\log X$.
  - Lemma 3.
  - Theorem 1: both cases. That covers the choice of $B$ at $A=1$, the check $\tfrac12-(1-\tfrac1B)\ge c^*-\tfrac\varepsilon2$, the product $9\cdot504\cdot3=13608$, and every $X_0$ formula.
- **Summary vs. statement.** The summary's Theorem 2(a) rate is $X^{-\eta/(3\max(A,1))}$, while the theorem gives $X^{-(\eta/(2\tilde A)-\varepsilon)}$. This is consistent only after fixing $\varepsilon=\eta/(6\tilde A)$; the summary should say so.
- **Not a mathematical statement.** Theorem 3's claim that "$c^*(1)=\tfrac12$ cannot be improved by any argument using only the Hasse bound and abelian group structure" is a meta-claim. It needs a precise formalisation (for example an explicit counter-model satisfying those constraints) or it must be removed.
- **Assigned direction.** The direction was T2 for all $A>0$, or pushing the general-$K$ range past $A<2$. Neither is achieved. The range stays $A<2$, and the extensions to $A\ge2$ (rough or split $K$) only cover restricted classes of $K$.

**D2, visible part.**
- I re-derived the following and they are correct:
  - Lemma R3.1, including the $L_1$ clause.
  - Lemma R3.2.
  - Lemma R3.3: the cocharacter presentation, the exactness argument, and $\varphi(m)^2\ge m/2$. Whether $\sigma$ or $\sigma^{-1}$ is used does not matter, since a finite-order integer matrix has the same characteristic polynomial as its inverse.
  - Lemma R3.4: $\rho_{\Phi_m}(d)\le(2m)^{\omega(d)}$; the inequality $(1-z)^{M-1}(1+(M-1)z)\le1$; the constants $22$ and $2$.
- The "8-Weil-polynomial finiteness per order $n$" claim (R3.12) is plausible. Given $n=P(1)$, $a_2$ moves in steps of $p+1$ inside a window of width about $6p$, so there are $O(1)$ choices of $a_1$. The proof is past the cut.
- **Bielliptic family (unverified here).** The isogeny $\mathrm{Jac}(C_{u,v})\to E_1\times E_2$ has kernel $(\mathbb Z/2)^2$, so $\#J[K]\le 4\,\#E_1[K]\,\#E_2[K]$; the proof must carry this factor of 4. The family $y^2=t^3+ut^2+vt+1$ also needs its own Deuring-type count, because it is not the short-Weierstrass family of L4. Check whether the count misses a twist class or weights $j$-invariants unevenly.
- **Assigned direction.** The tori part is done for every $A$. The genus-2 core (a Deuring/class-number count over $\mathcal M_2$, giving full-moduli bounds for all $A$) is only reduced to an unproved per-order hypothesis. The full-moduli range $A<4/3$ is just ledger L12 with $g=2$.

**D3, visible part.**
- I re-derived the following and they are correct:
  - Lemma 3.1: the constants $100/99$, $61$, $9150$, and all model and weight-ratio cases.
  - Lemma 3.2.
  - Theorem 4.1(1): $A\beta\le1-\varepsilon/2$, $y\le M_1u^A$, the $X_0$ formula, and the final combination of terms.
- **Theorem 4.2.** It is plausible and gives the matching lower bound: with $K=2$, at least a constant fraction of the curves have a rational 2-torsion point, so the probability is $\gtrsim 1/X$ even when $P\neq O$. This makes $c=1$ exact for $A\le1$. The proof is past the cut.
- **Assigned direction.** The direction was to prove the $X^{-1/A}$ lower bound or to raise the upper exponent to $1/\max(A,1)$. The second option is achieved. The lower bound for $A>1$ is correctly labelled out of scope.

## 4. Verdicts

**DRAFT D1: REJECT** — The draft does not do what its direction asked. T2 is not proved for all $A>0$, and the unconditional range for general $K$ stays $A<2$; only restricted classes of $K$ go beyond it. It also has the summary/statement exponent mismatch in Theorem 2(a) and the non-mathematical meta-claim in Theorem 3. **Salvage:** Lemma 1, Lemma 2, Lemma 3 and Theorem 1 check out in full. Theorem 1 is the sharp unconditional fixed-curve result for $A<2$, with exponent $\frac{2-A}{2A}$ (and $1$ for $A<1$). It covers T3 families, flat and hierarchical averaging, and twists, and should go into the ledger.

**DRAFT D2: REJECT** — The tori part (all $A>0$) and the bielliptic genus-2 part answer part of the direction. The core requirement does not: there is no unconditional Deuring-type count for genus-2 Jacobians over the full moduli, and the full-moduli range ($A<4/3$) adds nothing beyond ledger L12. **Salvage:** Lemmas R3.1–R3.4 check out and can go into the ledger. The tori theorems, the bielliptic theorems and the R3.12 reduction need per-draft checking. In particular, check the factor of 4 from the isogeny kernel and the Deuring count for the family $t^3+ut^2+vt+1$.

**DRAFT D3: ACCEPT** (for the visible part, subject to per-draft confirmation of 4.1(2), 4.2 and 4.3 past the cut) — It achieves its direction's second option. The averaged-ECM upper exponent rises to $1/\max(A,1)$ in all 12 models, both prime intervals and both averaging modes, unconditionally and with explicit thresholds. With Theorem 4.2, this makes $c=1$ exact for $A\le1$. Caveats:
- The main improvement comes directly from ledger D1.4, D1.5 and L6.
- Theorem 4.3 must count the $\pm$-difference exponents from the chain's intermediate denominators.
- The lower bound $X^{-1/A-o(1)}$ for $A>1$ remains open and is correctly labelled.