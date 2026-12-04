# Torsion barrier for ECM-type SLPs: what this answer proves

## Summary

| Target | Status | Exponent |
|---|---|---|
| **T1**, all $A>0$, all models | Unconditional, effective | $c_*(A)=1/\max(A,1)$ |
| T1 sharpness | Unconditional | Exact for $A\le 1$; open for $A>1$ |
| **T3** (polylog families, mod $N$, affine chains) | Unconditional, effective | Same as T1 |
| **T2**, any fixed $E/\mathbb Q$, $0<A<2$ | Unconditional, effective | $\frac{2-A}{2A}$ for $1\le A<2$, and $1$ for $A<1$ |
| **T2**, fixed non-CM $E/\mathbb Q$, all $A>0$ | Conditional on GRH | $\frac{1}{30}\min(1,1/A)$ |

- **No counterexample exists in the averaged ECM model.** No short chain $K$ has divisors covering a non-negligible share of group orders.
- **Out of scope:**
  - unconditional T2 for $A\ge2$ with dense polylog prime support (for example the primorial);
  - fixed genus-2 Jacobians (only noted in §5);
  - a matching lower bound for T1 when $A>1$.

**Notation.** $\mathcal P(X)=\{p: X\le p\le 2X\}$ and $\mathcal P^\circ(X)=\{p: X<p\le 2X\}$. $S(K)$ is the set of integers whose prime factors all divide $K$. $s=\Lambda(\log X)^A$ with $\Lambda\ge 1$. "Chain length $\le s$" gives $K\le 2^s$, and only $K\le 2^s$ is used. Ledger results are cited by their labels.

---

## 1. T1: averaged ECM, all $A>0$

**Theorem 1.**
- **Hypotheses.** Let $A>0$, $\Lambda\ge1$ and $0<\varepsilon<c_*(A)$. Let $K\le 2^{\Lambda(\log X)^A}$; $K$ may depend on $X$.
- **Models covered.** M1, M1\*, M2, M2\*, M3 (singular counted as failure or as success), ECM′, M4 and M4\*. Each is taken hierarchically or flat, over either $\mathcal P(X)$ or $\mathcal P^\circ(X)$.
- **Conclusion.** For $X\ge X_0(A,\Lambda,\varepsilon)$, the success probability is $\le X^{-(c_*(A)-\varepsilon)}$.
- **Threshold.** $X_0=e^{L_0}$ is explicit, given in the proof.

**Proof.**

*Step 1: reduce to the average of $\mu_p(K)$.*
- Per prime $p\ge 10^5$, Ledger L6 (with its FIX) bounds the success probability by $10\,\mu_p(K)+2/p$.
- By L7 and L2(iii), flat averages are at most $9\times$ hierarchical averages.
- Passing from $\mathcal P(X)$ to $\mathcal P^\circ(X)$ costs a factor at most $3/2$, since $|\mathcal P^\circ(X)|>2$ and the two sets differ by at most one prime.

*Step 2: bound the average of $\mu_p(K)$.* Ledger D1.4, with $y=\max(2\cdot10^5,7s)$, and D1.5 give, for $\alpha\in(0,1)$:
$$\text{(any model)}\;\le\;61000\,(\log 8X+2)^4\,X^{\alpha-1}\exp\!\Big(M_\alpha y^{1-\alpha}\Big)+\frac{27}{X},\qquad M_\alpha=\frac{B_\alpha}{1-\alpha}.$$
The constant comes from $10\cdot150\cdot3\cdot9\cdot\tfrac32\le 61000$, using $\log 2X\le\log 8X+2$.

*Step 3: choose $\alpha$.*
- If $A>1$, take $\alpha=1-\frac1A+\frac\varepsilon2$. Then $A(1-\alpha)=1-\frac{A\varepsilon}2<1$.
- If $A\le1$, take $\alpha=\frac\varepsilon2$. Then $A(1-\alpha)\le1-\frac\varepsilon2<1$.
- In both cases $\alpha-1+\frac\varepsilon2=-(c_*(A)-\varepsilon)$.

*Step 4: absorb the remaining factors.* Write $L=\log X$. We need
$$\log 61000+4\log(L+5)+M_\alpha y^{1-\alpha}+\log 2\le\tfrac{\varepsilon}{2}L.$$
The last term doubles the main term so that it absorbs $27/X$.
- $\log61000<11.1$.
- For $L\ge12$, $4\log(L+5)\le 4\log(2L)<12\sqrt L$.
- $y^{1-\alpha}\le(2\cdot10^5)^{1-\alpha}+(7\Lambda)^{1-\alpha}L^{A(1-\alpha)}$.

So it suffices that each of these terms is $\le\varepsilon L/8$:
$$L_0=\max\Big(12,\ \tfrac{95}{\varepsilon},\ \big(\tfrac{96}{\varepsilon}\big)^2,\ \tfrac{8M_\alpha(2\cdot10^5)}{\varepsilon},\ \big(\tfrac{56\Lambda M_\alpha}{\varepsilon}\big)^{1/(1-A(1-\alpha))}\Big).$$
Then for $X\ge e^{L_0}$ the bound is $2X^{-(c_*-\varepsilon/2)}\cdot X^{-\varepsilon/2}\le X^{-(c_*-\varepsilon)}$. ∎

**Theorem 2 (the exponent is exact for $A\le1$).** Take $K=2$, which has chain length $1$. In every model above the success probability is $\ge\frac{1}{6.2X}$ for every $p\in\mathcal P(X)$, including the $P\ne O$ models. Hence $c(A)\le1$ for all $A$, and $c(A)=1$ for $A\le1$.

**Proof.**
1. *Many curves have a rational 2-torsion point.* Fix $a$. The map $r\mapsto -r^3-ar$ has fibres of size at most $3$, so its image has at least $p/3$ elements.
2. For each $b$ in that image, $x^3+ax+b$ has a root $r$, and $(r,0)$ is a point of order $2$.
3. Removing the $p$ singular pairs (L4) leaves at least $p^2/3-p$ nonsingular pairs with $m=\#E[2]\ge2$.
4. *Bound per curve.* On such a curve, $(m-1)/(n-1)\ge 1/(p+2\sqrt p)$.
5. *M2\*.* This gives $\ge\frac{1/3-1/p}{p+2\sqrt p}\ge\frac1{3.1p}\ge\frac1{6.2X}$.
6. *M1\* and M3.* The counts are $\sum(m-1)$ divided by $p(p-1)(p+2\sqrt p)$, respectively by $p^3$, which gives the same bound.
7. *M4.* Orbits have size in $[\frac{p-1}6,\frac{p-1}2]$ (L4). So the class average is at least $\frac13$ of the pair average for the indicator of having 2-torsion. Combined with step 4, this is still $\gg 1/X$.
8. *Flat averages* are weighted averages of these per-prime bounds, so they obey them too. ∎

**On $A>1$.** Heuristically, Lenstra's Prop. 1.9 combined with $\Psi(X,(\log X)^A)=X^{1-1/A+o(1)}$ predicts $X^{-1/A+o(1)}$ for $K=\mathrm{lcm}(1..y)$. Proving it needs smooth numbers in Hasse intervals with $y$ polylog, which is open. So sharpness for $A>1$ is not claimed.

---

## 2. T3: families, reduction mod $N$, affine chains

**Families.** For a family of $L\le\Lambda_2(\log X)^D$ exponents, success means $P\in\bigcup_K E[K]$. The union bound gives $L\cdot X^{-(c_*-\varepsilon/2)}\le X^{-(c_*-\varepsilon)}$ once $D\log\log X+\log\Lambda_2\le\frac\varepsilon2\log X$. This holds for arbitrary coupling between trials, because the bound is applied to each $K$ separately before averaging.

**Random parameters mod $N$.** If $(a,x,y)$ is uniform mod $N$, then by CRT its reduction mod $p$ is uniform on $\mathbb F_p^3$. This is model M3, where a singular curve counts as success via $\gcd(4a^3+27b^2,N)$.

**Affine chains.** Suppose the chain $1=k_0<\dots<k_\ell=K$ is run with affine formulas, and every denominator is tested by a gcd. A non-invertible denominator mod $p$ at step $k_i=k_j+k_h$ (or $2k_j$) forces one of:
- $[k_j]P=\pm[k_h]P$, i.e. $\mathrm{ord}\mid k_j\mp k_h$;
- $\mathrm{ord}\mid 2k_j$;
- $\mathrm{ord}\mid k_j$.

That is at most $3\ell+1$ exponents, each $\le 2^{s+1}$. This is again a polylog family with $s$ replaced by $s+1$, so the same exponent holds.

---

## 3. T2 unconditionally for $0<A<2$ (any fixed $E/\mathbb Q$, and its twists)

**Theorem 3.** Let $X\ge\max(10^5,2N_E+1)$ and $\beta\in(0,1)$. Then
$$\frac1{\pi(2X)-\pi(X)}\sum_{p\in\mathcal P(X)}\frac{\#E(\mathbb F_p)[K]}{\#E(\mathbb F_p)}\le 4536\,X^{1/2-\beta}P_{1-\beta}(K).$$

**Proof.**
1. Write $m=\#E(\mathbb F_p)[K]$ and $n=\#E(\mathbb F_p)$. By L5, $m\mid\gcd(n,K^2)$, and by D2.3, $n>X/2$.
2. Gauss's identity gives $m=\sum_{d\mid m}\varphi(d)$. Hence
$$\sum_p \frac mn\le\frac2X\sum_{d\in S(K),\,d<3X}\varphi(d)\,\#\{p: d\mid n_p\}.$$
3. D2.3(2) bounds the inner count by $84X^{3/2}/(d\log X)$. So the sum is $\le\frac{168X^{1/2}}{\log X}\#\{d\in S(K): d<3X\}$.
4. L1(b) bounds that cardinality by $(3X)^{1-\beta}P_{1-\beta}(K)$.
5. Divide by $\pi(2X)-\pi(X)>X/(3\log X)$ (D2.0(1)). The constant is $168\cdot3\cdot3\cdot3=4536$. ∎

**Consequences.**
- Take $\beta<1/A$. By L1(a), $P_{1-\beta}(K)=X^{o(1)}$ effectively, since $A\beta<1$. This gives the exponent $\frac1A-\frac12-\varepsilon=\frac{2-A}{2A}-\varepsilon$ for $1\le A<2$.
- For $A<1$, the trivial bound $m\le K^2$ already gives the exponent $1-\varepsilon$.
- The extension to all eight averages and to the quadratic twist goes through the model comparison C1 (×9).
- Families: union bound as in §2.
- Effectivity: thresholds as in the proof of Theorem 1.

---

## 4. T2 for all $A>0$, conditional on GRH (fixed non-CM $E/\mathbb Q$)

**Hypotheses.**
- GRH for the Dedekind zeta functions of the division fields $\mathbb Q(E[d])$.
- $I_E:=[\mathrm{GL}_2(\hat{\mathbb Z}):\rho_E(G_{\mathbb Q})]<\infty$. This is Serre (1972), *Invent. Math.* 15, Théorème 3 (open image for non-CM $E/\mathbb Q$). It is effective via Masser–Wüstholz (1993), but I do not track its size.

**Cited tools.**
- **Chebotarev under GRH.** Lagarias–Odlyzko (1977), in the form of Serre (1981), *Publ. IHÉS* 54, Théorème 4, with the discriminant bound from Prop. 6 there. I believe these are the correct theorem numbers, but this should be checked. Let $L/\mathbb Q$ be Galois with group $G$ and $C\subseteq G$ stable under conjugation. Then
$$\big|\pi_C(x)-\tfrac{|C|}{|G|}\mathrm{Li}(x)\big|\le c_0|C|\sqrt x\Big(\tfrac{\log d_L}{n_L}+\log x\Big),$$
with an absolute effective constant $c_0$. Also $\frac{\log d_L}{n_L}\le\sum_{\ell\ \text{ramified}}\log \ell+\log n_L$.
- For $L=\mathbb Q(E[d])$: $n_L<d^4$, and ramification only occurs at primes dividing $dN_E$.

**Theorem 4.**
- **Hypotheses.** Let $0<\beta<\min(1,1/A)$. Let $K$ be a family member as in T3, with $K\le2^{\Lambda(\log X)^A}$.
- **Conclusion.** For $X\ge X_0(E,A,\Lambda,\beta)$, every one of the eight averages is $\le X^{-\beta/30+o(1)}$.
- **Exponent.** This gives $c_{\rm GRH}(A)=\frac1{30}\min(1,1/A)-\varepsilon$.

**Proof.** Set $Y=X^{1/30}$ and $\delta=1/30$. Write $E(\mathbb F_p)[K]\cong\mathbb Z/m_1\times\mathbb Z/m_2$ (D2.4), so that $m=m_1m_2$, and write $m_2=R\cdot S_2$, where $R$ is the part of $m_2$ built from primes $>Y$.

Primes with ratio $\varpi_p=m/n\le 2X^{-\delta}$ contribute at most $3X^{-\delta}$. Any other prime has $m>X^{1-\delta}$ (because $n<3X$ and $\varpi_p<2m/X$) and lies in one of the following sets.

**(a) $m_1>Y$.**
- By D2.4(2), $m_1\mid p-1$, with $m_1\in S(K)$ and $m_1<\sqrt{3X}$.
- So the count is $\le\sum_{d\in S(K),\,d>Y}(X/d+1)\le 2X\sum_{d>Y}1/d\le 2X\,Y^{-\beta}P_{1-\beta}(K)$ by L1(c).
- This step is unconditional.

**(b) $m_1\le Y$ and $R>X^{1/2+1/30}$.**
- $R\mid n<3X$ and every prime factor of $R$ exceeds $Y$, so $\Omega(R)\le 33$.
- By D2.2(1), at most $r\le 21\Lambda(\log X)^{A-1}$ primes of $K$ exceed $Y$. So there are $\le(r+1)^{33}$ possible values of $R$, which is polylogarithmic.
- By D2.3(2), each value of $R$ allows $\le 84X^{1-1/30}/\log X$ primes.
- This step is unconditional.

**(c) Neither (a) nor (b).**
- Then $S_2>X^{1-\delta-1/30-1/2-1/30}=X^{2/5}>Y^2$.
- By D2.2(2) there is $d\mid S_2$ with $Y<d\le Y^2$ and $d\in S(K)$.
- By D2.4(3), $E(\mathbb F_p)$ has a point of exact order $d$.
- Since $p\nmid dN_E$, this means $\mathrm{Frob}_p\in C_d$, the set of elements fixing a vector of exact order $d$ in $\mathrm{Gal}(\mathbb Q(E[d])/\mathbb Q)\le\mathrm{GL}_2(\mathbb Z/d)$, a subgroup of index $\le I_E$.
- By L17, $|C_d|/|G|\le I_E/\varphi(d)$.
- Chebotarev on $[X,2X]$ gives
$$\#\{p\}\le\sum_{d\in S(K)\cap(Y,Y^2]}\Big[\tfrac{I_E}{\varphi(d)}\tfrac{X}{\log X}+2c_0d^4\sqrt{2X}\,(9\log X+\log N_E)\Big].$$
- *Main term.* Using D2.0(2) and L1(c), it is $\le I_E\frac{X}{\log X}(2+\tfrac2{15}\log X)\,Y^{-\beta}P_{1-\beta}(K)$.
- *Error term.* There are at most $Y^2$ values of $d$, each contributing $\ll Y^8\sqrt X\log X$. The total is $\ll X^{10/30+1/2}\log X=X^{5/6}\log X$.

**Combining.** Divide by $\pi(2X)-\pi(X)>X/(3\log X)$. The total is
$$\ll X^{-1/30}+(\log X)^2X^{-\beta/30}P_{1-\beta}(K)+(\log X)^{O(1)}X^{-1/30}+(\log X)^2X^{-1/6}.$$
Since $A\beta<1$, L1(a) gives $P_{1-\beta}(K)=X^{o(1)}$. The extension to families, twists and the eight averages is as in §§2–3. ∎

The constants are deliberately not optimised. The real content is that the result holds for every $A$ under GRH.

---

## 5. Open items

1. **Unconditional T2 for $A\ge2$ when $K$ has dense small prime support.** Step (c) needs Chebotarev for $d$ up to $X^{1/15}$, which is not available unconditionally. Steps (a) and (b) are unconditional for every $A$.
2. **Fixed genus-2 Jacobians.** The same argument should work using $\mathrm{GSp}_4$ open image (Serre, for $\mathrm{End}=\mathbb Z$, $g=2$) together with an analogue of L17. This is not proved here.
3. **T1 lower bound $X^{-1/A-o(1)}$ for $A>1$.** This requires smooth numbers in short intervals, which is open.