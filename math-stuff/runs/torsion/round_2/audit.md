# Audit of rounds D1–D3: confirmed lemmas and exclusions

## How this audit was done

**Sources.**
- All of D2 and D3. Both drafts were accepted.
- From D1 (rejected only on scope grounds), every item its verifier listed under "CONFIRMED LEMMAS".

**What I re-checked.** I re-derived every constant below myself. Where something was wrong or a verifier asked for a change, I applied a one-line fix and marked it **[FIX]**.

**Citation convention.** Proofs may cite items already in the verified ledger (D1.2–D1.5, D2.0–D2.4) by name.

**Standing notation.**
- $\mathcal P(X)=\{p \text{ prime}: X\le p\le 2X\}$, a closed interval.
- $S(K)$ is the set of positive integers all of whose prime factors divide $K$.
- $\Psi(Z,y)=\#\{n\le Z: p\mid n\Rightarrow p\le y\}$.
- $B_\alpha=(1-2^{-\alpha})^{-1}$.
- $H_*(\Delta)=\sum_{d^2\mid\Delta,\ \Delta/d^2\equiv 0,1\ (4)} h(\Delta/d^2)/w(\Delta/d^2)$.
- $\mu_p(K)=\frac1p\sum_{|n-p-1|<2\sqrt p}H_*\big((p+1-n)^2-4p\big)\frac{\gcd(n,K^2)}{n}$.

=== LEMMA ===
### L1 (Rankin bounds over $S$-units; unconditional)

**Statement.** Let $s>0$, $1\le K\le 2^s$, and $P_\alpha(K):=\prod_{q\mid K}(1-q^{-\alpha})^{-1}$ for $\alpha\in(0,1)$. Then:

- **(a)** $P_\alpha(K)\le \exp\!\big(\tfrac{B_\alpha}{1-\alpha}y^{1-\alpha}\big)$ with $y=\max(2\cdot10^5,7s)$. If also $s\ge1$, the same holds with $y=\max(s,97)$.
- **(b)** For real $Z\ge1$ and $\beta\in(0,1)$: $\#\{d\in S(K): d\le Z\}\le Z^{1-\beta}P_{1-\beta}(K)$.
- **(c)** For real $T>0$ and $\beta\in(0,1)$: $\sum_{d\in S(K),\,d>T}d^{-1}\le T^{-\beta}P_{1-\beta}(K)$.

In particular, for $\beta\in(0,\tfrac12]$ we have $B_{1-\beta}\le B_{1/2}<3.42$, so $\sum_{d\in S(K),\,d>T}1/d\le T^{-\beta}\exp(3.42\,y^\beta/\beta)$.

**Proof.**
- **(a)** If $K=1$ the product is $1$. Otherwise list the prime divisors of $K$ as $q_1<\dots<q_r$, and let $p_i$ be the $i$-th prime. Then $p_i\le q_i$, so each factor satisfies $(1-q_i^{-\alpha})^{-1}\le(1-p_i^{-\alpha})^{-1}$.
  - By D1.3(4), $p_r\le\max(2\cdot10^5,7s)$.
  - By the first paragraph of the proof of D2.1, $p_r\le\max(s,97)$ when $s\ge1$.
  - Every additional factor is $\ge1$, so $P_\alpha(K)\le\prod_{p\le y}(1-p^{-\alpha})^{-1}$.
  - The displayed step in the proof of D1.5 bounds this by $\exp(B_\alpha y^{1-\alpha}/(1-\alpha))$.
- **(b)** $\#\{d\le Z\}\le\sum_{d\in S(K)}(Z/d)^{1-\beta}=Z^{1-\beta}P_{1-\beta}(K)$. The finite Euler product converges absolutely.
- **(c)** $\sum_{d>T}d^{-1}\le\sum_{d\in S(K)}(d/T)^\beta d^{-1}=T^{-\beta}P_{1-\beta}(K)$.
- **Constant.** $B_\alpha$ decreases in $\alpha$, and $B_{1/2}=3.414\ldots$ ∎

=== LEMMA ===
### L2 (Elementary facts)

**Statement.**
- **(i)** For a finite abelian group $G$ and $K\ge1$: $\#G[K]\mid\#G$ and $\#G[K]\in S(K)$.
- **(ii)** If $1\le m\le n$ and $n\ge2$, then $\frac{m-1}{n-1}\le\frac mn$.
- **(iii)** If $w_i>0$ and $u_i\ge0$ for $1\le i\le N$, then $\frac{\sum w_iu_i}{\sum w_i}\le\frac{\max w}{\min w}\cdot\frac1N\sum u_i$ and $\frac{\sum w_iu_i}{\sum w_i}\le\max u_i$.
- **(iv)** For $Z\ge1$ and $\beta\in(0,1)$: $\sum_{1\le n\le Z}\gcd(K,n)\le Z^{2-\beta}P_{1-\beta}(K)$.

**Proof.**
- **(i)** Divisibility is Lagrange's theorem. If a prime $\ell$ divides $\#G[K]$, Cauchy's theorem gives an element of order $\ell$ in $G[K]$, so $\ell\mid K$.
- **(ii)** The inequality is equivalent to $n(m-1)\le m(n-1)$, i.e. $m\le n$.
- **(iii)** $\sum w_iu_i\le\max w\sum u_i$ and $\sum w_i\ge N\min w$. The second inequality is immediate.
- **(iv)** By Gauss, $\gcd(K,n)=\sum_{d\mid(K,n)}\varphi(d)$. So the sum equals $\sum_{d\mid K}\varphi(d)\lfloor Z/d\rfloor\le Z\,\#\{d\mid K:d\le Z\}$. Apply L1(b). ∎

=== LEMMA ===
### L3 (Effective subpolynomiality and absorbing the exponent loss)

**Statement.** Let $A>0$ and $\Lambda\ge1$. Put $Y(X)=\max(2\cdot10^5,7\Lambda(\log X)^A)$ and $\mathcal E_\beta(X)=\exp(B_{1-\beta}\beta^{-1}Y(X)^\beta)$.

- **(a)** If $0<\beta<1$ and $A\beta<1$, then for every $\eta>0$ we have $\mathcal E_\beta(X)\le X^\eta$ once
$$\log X\ge\max\Big(\frac{2B_{1-\beta}(2\cdot10^5)^\beta}{\beta\eta},\ \Big(\frac{2B_{1-\beta}(7\Lambda)^\beta}{\beta\eta}\Big)^{1/(1-A\beta)}\Big).$$
- **(b) [FIX]** Let $Q$ be a fixed polynomial with nonnegative coefficients, let $C_0\ge0$, and let $\gamma(\beta)\ge c-\varepsilon/2$. Then
$$Q(\log X)\,\mathcal E_\beta(X)X^{-\gamma(\beta)}+C_0X^{-\gamma(\beta)}\le X^{-(c-\varepsilon)}$$
for all $X$ beyond an effective threshold. The threshold comes from (a) with $\eta=\varepsilon/4$, together with $Q(\log X)+C_0\le X^{\varepsilon/4}$. (D3 used $\eta=\varepsilon/2$, which leaves no room for the polylog factor.)
- **(c) Choice of $\beta$.** Let $\beta_*=\min(1,1/A)$ and $0<\varepsilon<c$. Choose:
  - $\beta=\beta_*-\varepsilon/2$ if $\gamma(\beta)=\beta$ and $c=\beta_*$;
  - $\beta=\beta_*-\varepsilon$ if $\gamma=\beta/(2+\beta)$ and $c=\beta_*/(2+\beta_*)$;
  - $\beta=\beta_*-\varepsilon/g$ if $\gamma=\tfrac12(\tfrac12-g(1-\beta))$ and $c=\gamma(\beta_*)>0$.

  In each case $0<\beta<1$, $A\beta<1$ and $\gamma(\beta)\ge c-\varepsilon/2$.

**Proof.**
- **(a)** $Y^\beta\le(2\cdot10^5)^\beta+(7\Lambda)^\beta(\log X)^{A\beta}$. Under the stated condition, each of the two resulting terms of $\log\mathcal E_\beta$ is at most $\tfrac\eta2\log X$.
- **(b)** Immediate from (a) and the two conditions.
- **(c)** The derivatives of the three choices of $\gamma$ are $1$, $\le\tfrac12$ and $g/2$, so $\gamma(\beta)\ge c-\varepsilon/2$.
  - $\beta>0$: $\varepsilon<c\le\beta_*$ in the first two cases. In the third, $\gamma(\beta)>0$ forces $\beta>1-\frac1{2g}$.
  - $\beta<1$ and $A\beta<A\beta_*\le1$. ∎

=== LEMMA ===
### L4 (Deuring–Schoof upper bound on short-Weierstrass pairs)

**Statement.** Let $p\ge5$ be prime and $N_p=\{(a,b)\in\mathbb F_p^2:4a^3+27b^2\ne0\}$. Then:
- $|N_p|=p(p-1)$;
- every orbit of $u\cdot(a,b)=(u^4a,u^6b)$ ($u\in\mathbb F_p^\times$) on $N_p$ has size in $[(p-1)/6,(p-1)/2]$;
- for $|t|<2\sqrt p$, $\#\{(a,b)\in N_p:\#E_{a,b}(\mathbb F_p)=p+1-t\}\le3(p-1)H_*(t^2-4p)$;
- for every other $t$ the count is $0$.

**Proof.**
1. **Singular pairs.** These are exactly the pairs $(-3c^2,2c^3)$ with $c\in\mathbb F_p$.
   - If $a\ne0$, set $c=-3b/(2a)$. Then $-3c^2=-27b^2/(4a^2)=a$, and $2c^3=b$.
   - If $a=0$ then $b=0$.
   - The parametrisation is injective, so there are $p$ singular pairs and $|N_p|=p^2-p$.
2. **Orbits are isomorphism classes.** For $p\ge5$ every elliptic curve $E/\mathbb F_p$ has a short Weierstrass model. Two such models are $\mathbb F_p$-isomorphic iff they lie in one orbit (Silverman 2009, *AEC* 2nd ed., §III.1 and Prop. III.3.1(b)). Indeed, an $\mathbb F_p$-isomorphism has $u,r,s,t\in\mathbb F_p$, and preserving short form forces $r=s=t=0$.
3. **Orbit sizes.** The stabiliser contains $\pm1$. It has at most $4$ elements when $a\ne0$, and at most $6$ when $a=0$ (then $b\ne0$).
4. **Counting.** By Schoof (1987, *J. Combin. Theory A* 46, Thm. 4.6), the number of $\mathbb F_p$-classes with trace $t$, for $t^2<4p$, is $H(t^2-4p)=\sum h(\Delta/d^2)$. This covers $t=0$ and all $p\nmid t$. Since $w\le6$, $H\le6H_*$. So the count is at most $\frac{p-1}2\cdot6H_*$.
5. **Other $t$.** By Hasse (Silverman, Thm. V.1.1), $|t|\le2\sqrt p$. Equality is impossible because $4p$ is not a square. ∎

=== LEMMA ===
### L5 (Torsion divides $\gcd(n,K^2)$)

**Statement.** Let $E/\mathbb F_p$ be an elliptic curve and $K\ge1$. Then $\#E(\mathbb F_p)[K]$ divides $\gcd(\#E(\mathbb F_p),K^2)$.

**Proof.** By D2.4, $E(\mathbb F_p)\cong\mathbb Z/d_1\times\mathbb Z/d_2$ and $\#E(\mathbb F_p)[K]=\gcd(d_1,K)\gcd(d_2,K)$. This product divides $K\cdot K$ and divides $d_1d_2$. ∎

=== LEMMA ===
### L6 (Per-$p$ comparison of ECM models with $\mu_p$)

**Statement.** Let $p\ge10^5$ be prime and $K\ge1$. Put $T_p=\sum_{N_p}m_{ab}$, where $m_{ab}=\#E_{a,b}(\mathbb F_p)[K]$ and $n_{ab}=\#E_{a,b}(\mathbb F_p)$. Then:
- $T_p\le3p(p-1)(\sqrt p+1)^2\mu_p(K)$;
- the success probability ($\mathrm{ord}P\mid K$) is at most $3.04\,\mu_p(K)$ in each of these models:
  - **M1:** uniform triples $(a,b,P)$;
  - **M1\*:** uniform triples with $P\ne O$;
  - **M2:** uniform $(a,b)\in N_p$, then uniform $P$;
  - **M2\*:** uniform $(a,b)\in N_p$, then uniform $P\ne O$;
  - **M3:** uniform $(a,x,y)\in\mathbb F_p^3$ with $b=y^2-x^3-ax$, where a singular $(a,b)$ counts as failure;
  - **ECM′:** uniform $(a,x,y)$ conditioned on $(a,b)\in N_p$;
- it is at most $10\,\mu_p(K)$ in **M4/M4\***: a uniform $\mathbb F_p$-isomorphism class, then a uniform point (respectively a uniform point $\ne O$).
- **[FIX]** If singular pairs in M3 count as success, add $2/p$.

**Proof.**
1. **Bound on $T_p$.** By Hasse, every $n_{ab}$ lies in $I_p$, and $n<(\sqrt p+1)^2$. L5 and L4 give
$$T_p\le\sum_{n\in I_p}3(p-1)H_*\gcd(n,K^2)\le3(p-1)(\sqrt p+1)^2\sum_{n\in I_p}H_*\frac{\gcd(n,K^2)}n=3p(p-1)(\sqrt p+1)^2\mu_p.$$
2. **M1, M1\*, M2, M2\*.** We have $n\ge(\sqrt p-1)^2$ and $n-1\ge p-2\sqrt p$, and L2(ii) handles the variants without $O$. So each probability is at most $T_p/(p(p-1)(p-2\sqrt p))\le3\rho\mu_p$, where $\rho=(1+p^{-1/2})^2/(1-2p^{-1/2})<1.0128$.
3. **M3.** The map $(a,x,y)\mapsto(a,b,(x,y))$ is a bijection onto (pair, affine point). Successes number $\sum(m-1)\le T_p$, so the probability is at most $T_p/p^3\le3(1+p^{-1/2})^2\mu_p$.
4. **ECM′.** The probability is $\sum(m-1)/\sum(n-1)\le T_p/(p(p-1)(p-2\sqrt p))$.
5. **Singular pairs in M3.** For each of the $p$ singular pairs, at most $2p$ affine $(x,y)$ solve the cubic. This gives probability at most $2p^2/p^3$.
6. **M4/M4\*.** Each class contains $(p-1)/|\mathrm{Stab}|\in[(p-1)/6,(p-1)/2]$ pairs. So for a class function $g\ge0$, $\mathbb E_{\rm class}[g]\le3\,\mathbb E_{(a,b)}[g]$, which gives at most $3\cdot3.04\le10$. ∎

=== LEMMA ===
### L7 (Weight ratios for flat averaging)

**Statement.** Let $X\ge10^5$. As $p$ ranges over $\mathcal P(X)$, each of the following has max/min ratio at most $9$: $p(p-1)$, $\sum_{N_p}n_{ab}$, $\sum_{N_p}(n_{ab}-1)$, $p^3$. The number of $\mathbb F_p$-isomorphism classes of elliptic curves has ratio at most $6$. Hence, by L2(iii), every flat average over pairs $(p,\omega)$ is at most $9$ (respectively $6$, for classes) times the hierarchical average.

**Proof.**
- $p(p-1)$: ratio $\le4X^2/(X(X-1))<4.001$.
- $p^3$: ratio $\le8$.
- The two point-count sums lie between $X(X-1)(X-2\sqrt X)\ge0.9936X^3$ and $(2X)^3(1+(2X)^{-1/2})^2\le8.036X^3$, so the ratio is below $8.1$.
- Classes: by L4 the number of classes lies in $[2p,6p]$, so the ratio is $\le12X/2X=6$. ∎

=== LEMMA ===
### L8 (Multiplicative groups; Theorem A of D3, with D2 Lemma 5)

**Statement.** Let $X\ge10^5$, $0<s\le\Lambda(\log X)^A$, $1\le K\le2^s$ and $\beta\in(0,1)$. Then:

- **(i), (ii)** $\frac1{|\mathcal P(X)|}\sum_p\frac{\gcd(K,p\mp1)}{p\mp1}\le21\log(2X)\mathcal E_\beta(X)X^{-\beta}$. Also, this average is at most $20\log(2X)\Psi(3X,\max(2\cdot10^5,7s))/X$.
  - These are the success probabilities for a uniform element of $\mathbb F_p^\times$, respectively of $T(\mathbb F_p)=\ker N_{\mathbb F_{p^2}/\mathbb F_p}$ (cyclic of order $p+1$).
  - The variants excluding the identity are no larger, by L2(ii).
- **(iii) Williams $p+1$.** For $u$ uniform in $\mathbb F_p$ and $\alpha$ a root of $z^2-uz+1$, the average of $\Pr[\alpha^K=1]$ is at most $43\log(2X)\mathcal E_\beta X^{-\beta}$.
- **(iv) Fixed base.** For an integer $2\le a<X$, $\#\{p\in\mathcal P(X):\mathrm{ord}_p a\mid K\}/|\mathcal P(X)|\le(5.4\log a+15\log(2X)\mathcal E_\beta)X^{-\beta/(2+\beta)}$.

Hence, by L3, for $X\ge X_0(A,\Lambda,\varepsilon)$ (effective):
- (i)–(iii) are at most $X^{-(\beta_*-\varepsilon)}$;
- (iv) is at most $X^{-(\beta_*/(2+\beta_*)-\varepsilon)}$, uniformly in $a<X$.

**Proof.**
- **(i), (ii).** In a cyclic group of order $N$, $x^K=1$ has $\gcd(K,N)$ solutions. The numbers $p\mp1$ are distinct, lie in $[X-1,2X+1]$, and are at least $X-1$.
  - By L2(iv) and L1(a), $\sum\le(2X+1)^{2-\beta}\mathcal E_\beta/(X-1)\le4.001X^{1-\beta}\mathcal E_\beta$.
  - Divide by $|\mathcal P(X)|\ge X/(5\log2X)$ (D1.3(3)) to get the first bound.
  - For the second bound, count instead: the sum is $\le\frac1{X-1}\sum_{d\mid K,\,d\le2X+1}\varphi(d)(X/d+1)\le\frac{3X+1}{X-1}\#\{d\mid K:d\le3X\}\le4\Psi(3X,y)$, using the prime compression of D1.4.
- **(iii).** A successful $u$ equals $\alpha+\alpha^{-1}$ with $\alpha^K=1$. Here $\alpha\in\mathbb F_p^\times$ if the polynomial splits; otherwise its conjugate root is $\alpha^p=\alpha^{-1}$, so $\alpha\in T(\mathbb F_p)$. Hence there are at most $\gcd(K,p-1)+\gcd(K,p+1)$ successful $u$, out of $p$. Using $(p+1)/p\le1.00001$ and (i), (ii): $20.01\cdot2.00001\le43$.
- **(iv).** Let $T=X^{1/(2+\beta)}$ and $d=\mathrm{ord}_pa$; note $p\nmid a$ because $a<X\le p$.
  - **$d\le T$.** Then $p\mid a^d-1<a^d$, and $a^d-1$ has fewer than $d\log a/\log X$ prime factors $\ge X$. Summing over $d\le T$ gives at most $T^2\log a/\log X$ primes.
  - **$d>T$.** Then $d\mid K$ and $d\mid p-1\in[X-1,2X-1]$, which leaves at most $X/d+1\le3X/d$ candidates for each $d$. By L1(c) these contribute at most $3XT^{-\beta}\mathcal E_\beta$ primes.
  - Multiply by $5\log(2X)/X$ and use $\log(2X)/\log X\le1.061$. Since $T^2/X=T^{-\beta}=X^{-\beta/(2+\beta)}$, the bound follows. ∎

=== LEMMA ===
### L9 (T1, explicit form; D2 Theorem 1 and D3 Theorem B)

**Statement.** Let $X\ge10^5$, $s>0$, $1\le K\le2^s$, $y=\max(2\cdot10^5,7s)$ and $B>1$. Then for each model of L6, the average over primes in $[X,2X]$, or in $(X,2X]$, of the success probability is at most
$$F_B=4500\log(2X)(\log8X+2)^3X^{-1/B}\exp(BB_{1-1/B}\,y^{1/B}).$$
For flat averaging over $(p,\omega)$ the bound is $9F_B$ in M1, M1\*, M2, M2\*, M3 and ECM′, and $6F_B$ for $(p,\text{class})$ in M4.

Sharper constants, with $\beta\in(0,1)$ and $s\le\Lambda(\log X)^A$:
- M2 and M2\*: $1350\log(2X)(\log8X+2)^3\mathcal E_\beta X^{-\beta}$;
- M1 and ECM′: $1368\log(2X)(\log8X+2)^3\mathcal E_\beta X^{-\beta}$.

**Proof.**
1. **Per-$p$ step.** L6 gives a factor $10$ (and $3$ for M2: $\Pr_{M2}\le\frac1{p(p-1)}\sum_t3(p-1)H_*\gcd/n=3\mu_p$).
2. **Averaging.** D1.4 gives $\frac1{|\mathcal P|}\sum_p\mu_p\le150\log(2X)(\log8X+2)^3\Psi(3X,y)/X$.
   - Before normalisation the proof of D1.4 bounds $\sum_p\mu_p$ by $20(\log8X+2)^3\Psi$, and $\mu_p\ge0$. So restricting to $(X,2X]$ is harmless, with $\pi(2X)-\pi(X)\ge X/(5\log2X)$ from D1.3(3).
3. **Smooth numbers.** D1.5 gives $\Psi(3X,y)\le(3X)^{1-1/B}\exp(BB_\alpha y^{1/B})$. The constant is $10\cdot150\cdot3=4500$.
4. **Sharper constants.** $3\cdot150\cdot3=1350$, and for M1 and ECM′ the weight ratio of L2(iii) is $<1.013$.
5. **Flat versions.** Apply L7. ∎

=== LEMMA ===
### L10 (T1 asymptotic and T3 for mixed $\mathbb G_m$, $T_2$ and ECM)

**Statement.** Fix $A>0$, $D\ge0$ and $0<c<1/\max(A,1)$. Put $B=2/(c+1/\max(A,1))$ and $\eta=1/B-c>0$. Define
$$G(X)=9(\log X)^D\cdot4500\log(2X)(\log8X+2)^3\exp\!\big(BB_{1-1/B}\max(2\cdot10^5,7(\log X)^A)^{1/B}\big)X^{-\eta}.$$
Then $G\to0$, and an explicit admissible threshold $X_0(A,c,D)$ with $G\le1$ on $[X_0,\infty)$ can be written down from the elementary form of $G$. **[FIX: "explicit admissible threshold", not "computable infimum".]**

For $X\ge X_0$, let $\Pi_1,\dots,\Pi_L$ be a family with $L\le(\log X)^D$. Each $\Pi_i$ is an elliptic SLP in a model of L6, a $\mathbb G_m$ SLP, or a $T_2$ SLP, with exponent $K_i\le2^{(\log X)^A}$. The randomness may be coupled in any way, provided each member keeps its marginal. Then:
- the average over $p$ of $\Pr_p[\exists i\ \text{success}]$ is at most $X^{-c}$;
- for $L=1$, the flat versions of L9 are at most $X^{-c}$.

This also holds with singular curves counted as success in M3 (add $2/X\le X^{-c}$ times the slack).

**Proof.**
- **$G\to0$.** $\log G=O(\log\log X)+O((\log X)^{A/B})-\eta\log X$, and $A/B<1$.
- **Union bound.** At each $p$, $\Pr[\bigcup]\le\sum\Pr_i$. Elliptic members contribute at most $F_B$ each (L9). $\mathbb G_m$ and $T_2$ members contribute at most $20\log(2X)\Psi/X\le F_B$ each (L8 and D1.5).
- **Total.** $LF_B\le X^{-c}G/9$ (the factor $9$ also covers the flat versions). The singular term $2/X$ is absorbed because $c<1$ and $G$ carries the slack $X^{-\eta}$. ∎

=== LEMMA ===
### L11 (The exponent cannot exceed 1)

**Statement.** In M1 and M2, for every $K$ and every prime $p\in[X,2X]$, $\Pr_p\ge1/(p+2\sqrt p+1)>1/(3X)$. Hence no bound $X^{-c}$ with $c>1$ holds for all large $X$.

**Proof.**
- In M1, $\Pr[P=O]=\#N_p/\#\Omega_p\ge1/\max n$.
- In M2, $\Pr[P=O]=\mathbb E[1/n]\ge1/\max n$.
- Finally $2X+2\sqrt{2X}+1<3X$. ∎

=== LEMMA ===
### L12 (Abelian varieties of dimension $g$, arbitrary families; Theorem C of D3; unconditional)

**Statement.** Let $g\ge1$, $X\ge\max(10^5,16g^2)$, $0<s\le\Lambda(\log X)^A$ and $1\le K\le2^s$. Let $\beta\in(1-\frac1{2g},1)$ and $\delta=\frac12(\frac12-g(1-\beta))$.

For every family $(\mathcal A_p)_{p\in\mathcal P(X)}$ of $g$-dimensional abelian varieties over $\mathbb F_p$, with $n_p=\#\mathcal A_p(\mathbb F_p)$ and $m_p=\#\mathcal A_p(\mathbb F_p)[K]$:
$$\frac1{|\mathcal P(X)|}\sum_p\frac{m_p}{n_p}\le\big(2+45\cdot4^{g+1}\log(2X)\mathcal E_\beta(X)\big)X^{-\delta}.$$
The same bound holds for:
- $P$ uniform on the nonzero points;
- any law of $(\mathcal A_p,P)$ with $P$ uniform given $\mathcal A_p$ (a convex combination of values $m/n$).

If $A<\frac{2g}{2g-1}$, let $c_g(A)=\frac12(\frac12-g(1-\beta_*))$. This equals $\frac{2g-(2g-1)A}{4A}$ for $A\ge1$ and $\frac14$ for $A\le1$. Then the average is at most $X^{-(c_g(A)-\varepsilon)}$ for $X\ge X_0(g,A,\Lambda,\varepsilon)$, effective and uniform over all families.

**Proof.**
1. **Weil bound.** $n_p=\prod_{i=1}^{2g}(1-\alpha_i)$ with $|\alpha_i|=\sqrt p$ (Milne 1986, *Arithmetic Geometry*, Thm. 19.1; Mumford 1970, §21). So $(\sqrt p-1)^{2g}\le n_p\le(\sqrt p+1)^{2g}$.
2. **Size of $n_p$.** For $\sqrt X\ge4g$, Bernoulli gives $n_p\ge X^g(1-2g/\sqrt X)\ge X^g/2$. Also $n_p\le(2X)^ge^{2g/\sqrt{2X}}\le(2X)^ge^{0.354}\le U:=2^{g+1}X^g$.
3. **Primes per value.** If $n_p=n$, then $\sqrt p\in[n^{1/2g}-1,n^{1/2g}+1]$. So $p$ lies in an interval of length $4n^{1/2g}\le4U^{1/2g}\le8\sqrt X$, which contains at most $9\sqrt X$ integers.
4. **Torsion.** By L2(i), $m_p\in S(K)$ and $m_p\mid n_p$.
5. **Case $m_p\le X^{g-\delta}$.** Then $m_p/n_p\le2X^{-\delta}$.
6. **Case $m_p>X^{g-\delta}$.** Write $n_p=km_p$ with $k<2^{g+1}X^\delta$.
   - By L1(b), with $U^{1-\beta}\le2^{g+1}X^{g(1-\beta)}$, there are at most $4^{g+1}X^{\delta+g(1-\beta)}\mathcal E_\beta$ possible values of $n$.
   - Each value is taken by at most $9\sqrt X$ primes, and each such prime contributes at most $1$.
   - Divide by $X/(5\log2X)$. The exponent is $\delta+g(1-\beta)-\frac12=-\delta$.
7. **Variants.** L2(ii), using $n_p\ge2$.
8. **Asymptotics.** Apply L3(b),(c). An admissible $\beta$ with $A\beta<1$ exists iff $\beta_*>1-\frac1{2g}$, i.e. $A<\frac{2g}{2g-1}$. ∎

=== LEMMA ===
### L13 (Fixed curves and Jacobians over $\mathbb Q$; corollary of L12)

**Statement.**
- **Elliptic curves.** Let $E/\mathbb Q$ be any elliptic curve, CM or not. For $X$ exceeding its bad primes and $A<2$, the average over $p\in\mathcal P(X)$ of $\Pr_{P}[\mathrm{ord}P\mid K]$ is at most $X^{-(c_1(A)-\varepsilon)}$ for $X\ge X_0$. Here $P$ is uniform in $E(\mathbb F_p)$ or nonzero, and $c_1=\frac{2-A}{4A}$ for $1\le A<2$ and $\frac14$ for $A\le1$.
- **Genus-2 Jacobians.** For the Jacobian $J$ of a genus-2 curve over $\mathbb Q$ and $A<4/3$, the same holds with $c_2=\frac{4-3A}{4A}$ for $1\le A<\frac43$ and $\frac14$ for $A\le1$.

This improves ledger D2.1.

**Proof.** Apply L12 with $\mathcal A_p$ the good reduction, for $g=1$ and $g=2$. ∎

=== LEMMA ===
### L14 (Conditional on Hypothesis H(𝒜,θ); not GRH)

**Statement.** Fix $\mathcal A/\mathbb Q$ of dimension $g$ and $\theta\in[0,\frac12]$.

**H(𝒜,θ):** for every $\eta>0$ there is $X_\eta$ such that $\#\{p\in\mathcal P(X)\text{ good}:\#\mathcal A_p(\mathbb F_p)=n\}\le X^{\theta+\eta}$ for all $n$ and all $X\ge X_\eta$.

Under H, for $A<\frac g{g-1+\theta}$, the averaged success probability is at most $X^{-(c-\varepsilon)}$ for large $X$, where $c=\frac12(1-\theta-g(1-\beta_*))$.

**Proof.** Repeat L12 with $X^{\theta+\eta}$ in place of $9\sqrt X$. Case 2 then contributes at most $5\cdot4^{g+1}\log(2X)\mathcal E_\beta X^{\theta+\eta+\delta+g(1-\beta)-1}$. Take $\delta=\frac12(1-\theta-g(1-\beta))$, $\eta=\varepsilon/4$, and $\beta$ as in L3(c) with $\varepsilon/2$ replaced by $\varepsilon/4$. ($\theta=\frac12$ is proved unconditionally in L12.) ∎

=== LEMMA ===
### L15 (Small $A$, pointwise; Proposition S)

**Statement.** Let $0<A<1$. For $X\ge X_S$ (so that $K<X$), and for every $p\in\mathcal P(X)$:
- $\mathbb G_m$ and $T_2$: $\Pr\le K/(X-1)$;
- Williams $p+1$: $\Pr\le2K/X$;
- every ECM model of L6: $\Pr\le2K^2/X$;
- $g$-dimensional $\mathcal A_p$: $\Pr\le2K^{2g}/X^g$;
- fixed base $a<X$: fraction of successful $p$ at most $5.4K^2\log a/X$.

Since $\log K\le\Lambda(\log X)^A\log2=o(\log X)$, these are $X^{-1+\varepsilon}$, and $X^{-g+\varepsilon}$ for abelian varieties.

**Proof.**
- **$\mathbb G_m$, $T_2$, Williams.** $\gcd\le K$, together with L8(iii).
- **ECM.** $m\le K^2$ by D2.4, and $n\ge X/2$; then L2(ii),(iii).
- **Abelian varieties.** $p\nmid K$, so $\#\mathcal A[K](\bar{\mathbb F}_p)=K^{2g}$ (Mumford 1970, §4).
- **Fixed base.** $d=\mathrm{ord}_pa\mid K$ forces $p\mid a^d-1$. This gives at most $\sum_{d\mid K}d\log a/\log X\le K^2\log a/\log X$ primes. Then normalise as in L8(iv). ∎

=== LEMMA ===
### L16 (T3: non-adaptive unions; Theorem U)

**Statement.** Fix $A$, $\Lambda$, $\Lambda'\ge1$, $D\ge0$ and $g_{\max}$. Take $M\le\Lambda'(\log X)^D$ SLPs, chosen independently of $p$ (except through the family $\mathcal A_{i,p}$). Each has $K_i\le2^{\Lambda(\log X)^A}$ and one of these types:
- $\mathbb G_m$, $T_2$, Williams;
- fixed base $a_i<X$;
- ECM in any model of L6;
- an abelian family of dimension $g_i\le g_{\max}$.

The randomness at each $p$ may have any joint law with the stated marginals. Let $c_\cup=\min_ic_i$, where $c_i$ is:
- $\beta_*$ for $\mathbb G_m$, $T_2$, Williams and ECM;
- $\beta_*/(2+\beta_*)$ for the fixed base;
- $c_{g_i}(A)$ for abelian families.

If $c_\cup>0$, then for $0<\varepsilon<c_\cup$ and $X\ge X_0(A,\Lambda,\Lambda',D,g_{\max},\varepsilon)$ (effective), the average of $\Pr_p[\exists i\ \text{success}]$ is at most $X^{-(c_\cup-\varepsilon)}$. For $A<1$, the exponents of L15 apply instead.

**Proof.**
- **Union bound.** It holds for any coupling.
- **Per-member bounds.** For member $i$, apply L8, L9 or L12 with $\varepsilon_i=c_i-c_\cup+\varepsilon/2\in(0,c_i)$. This gives at most $X^{-(c_\cup-\varepsilon/2)}$ beyond a threshold that depends only on (type, $g_i$, $A$, $\Lambda$, $\varepsilon$); the fixed-base bound is uniform in $a<X$. There are finitely many types, so one threshold works for all members.
- **Sum.** $MX^{-(c_\cup-\varepsilon/2)}\le\Lambda'(\log X)^DX^{-\varepsilon/2}\cdot X^{-(c_\cup-\varepsilon)}\le X^{-(c_\cup-\varepsilon)}$ for large $X$. ∎

=== LEMMA ===
### L17 (Burnside bound; unconditional)

**Statement.** Let $d\ge2$ and let $G\le GL_2(\mathbb Z/d)$ have index $\le I$. Let $C$ be the set of $g\in G$ that fix some vector of exact order $d$ in $(\mathbb Z/d)^2$. Then $C$ is closed under $G$-conjugation and $|C|/|G|\le I/\varphi(d)$.

**Proof.**
1. **$SL_2$ acts transitively on $V^*$ (the vectors of exact order $d$).** For $v=(a,b)$ with $\gcd(a,b,d)=1$, pick $ax+by\equiv1\pmod d$. Then $\begin{pmatrix}a&-y\\b&x\end{pmatrix}$ lies in $SL_2(\mathbb Z/d)$ and sends $e_1\mapsto v$.
2. **At most $I$ orbits.** $|Gv|\ge|G|/|\mathrm{Stab}_{GL_2}(v)|=|G||V^*|/|GL_2(\mathbb Z/d)|\ge|V^*|/I$.
3. **Fixed vectors come in blocks.** If $g$ fixes $v$, it fixes the $\varphi(d)$ distinct vectors $uv$, $u\in(\mathbb Z/d)^\times$, all in $V^*$.
4. **Burnside.** $|C|\varphi(d)\le\sum_g|\mathrm{Fix}(g)|=|G|\cdot\#\text{orbits}\le I|G|$.
5. **Conjugation.** If $g$ fixes $v$, then $hgh^{-1}$ fixes $hv\in V^*$. ∎

=== LEMMA ===
### L18 (Frobenius criterion and Serre index; unconditional)

**Statement.** Let $E/\mathbb Q$ have conductor $N_E$, and let $L_d=\mathbb Q(E[d])$ with $G_d=\mathrm{Gal}(L_d/\mathbb Q)\hookrightarrow GL_2(\mathbb Z/d)$.
- For $p\nmid dN_E$, $L_d$ is unramified at $p$. Moreover, $E(\mathbb F_p)$ has a point of exact order $d$ iff $\mathrm{Frob}_p\in C_d$, the set $C$ of L17 for $G=G_d$.
- If $E$ is non-CM, then $[GL_2(\mathbb Z/d):G_d]\le I_E:=[GL_2(\hat{\mathbb Z}):\rho_E(G_\mathbb Q)]<\infty$.

**Proof.**
1. **Unramified.** Silverman 2009, Prop. VII.4.1, applied over the completion at $\mathfrak P\mid p$, where good reduction persists.
2. **Reduction is a bijection on $d$-torsion.** Reduction is injective on $E[d]$ (Prop. VII.3.1(b)), and both $E[d]$ and $\tilde E[d]$ have $d^2$ elements.
3. **Frobenius.** Reduction commutes with the decomposition group, and $\mathrm{Frob}_\mathfrak P$ acts as $x\mapsto x^p$. So $\tilde E(\mathbb F_p)[d]$ corresponds to $\mathrm{Fix}(\mathrm{Frob}_\mathfrak P)$. Independence of $\mathfrak P$ follows from the conjugation invariance in L17.
4. **Index.** Serre (1972, *Invent. Math.* 15, §4, Théorème 3) gives $I_E<\infty$. The map $GL_2(\hat{\mathbb Z})\to GL_2(\mathbb Z/d)$ is onto. ∎

=== LEMMA ===
### L19 (GRH–Chebotarev count of points of order $d$; conditional on GRH for $\zeta_{L_d}$)

**Statement.** Let $E/\mathbb Q$ be non-CM, $X\ge\max(21,N_E+1)$ and $2\le d\le X^{1/20}$. Then
$$\#\{p\in\mathcal P(X):E(\mathbb F_p)\text{ has a point of exact order }d\}\le\frac{I_EX}{\varphi(d)\log X}+81c_0d^4X^{1/2}\log X,$$
where $c_0\ge1$ is the effective constant of Lagarias–Odlyzko (1977, "Effective versions of the Chebotarev density theorem", in *Algebraic Number Fields*, ed. Fröhlich, pp. 409–464, Thm. 1.1).

**Proof.**
1. **Chebotarev under GRH.** For a class $C$: $|\pi_C(x)-\frac{|C|}{|G|}\mathrm{Li}(x)|\le c_0\big(\frac{|C|}{|G|}x^{1/2}\log(d_Lx^{n_L})+\log d_L\big)$. Sum over the $h\le d^4$ classes in $C_d$.
2. **Degree and discriminant.** $n_L\le d^4$. Hensel's bound (Serre 1981, *Publ. IHÉS* 54, §1.4, Prop. 6 — **proposition number not verified**) gives $\log d_L\le(n_L-1)\sum_{p\mid d_L}\log p+n_L\log n_L\le5d^4\log(dN_E)$, since every ramified prime divides $dN_E$.
3. **Error at $x\in\{X,2X\}$.** Using $h\log d_L\le5d^4x^{1/2}\log(dN_E)$ (because $d^4\le x^{1/2}$), the error is at most $c_0d^4x^{1/2}(10\log(dN_E)+\log x)\le11c_0d^4x^{1/2}\cdot3\log X$.
4. **Assembling.** Every $p\in\mathcal P(X)$ is unramified. The count on the closed interval is at most $\pi_{C_d}(2X)-\pi_{C_d}(X)+1$. Then:
   - $\mathrm{Li}(2X)-\mathrm{Li}(X)\le X/\log X$;
   - $|C_d|/|G_d|\le I_E/\varphi(d)$ by L17 and L18;
   - $33(\sqrt2+1)<80$, and $1\le c_0d^4X^{1/2}\log X$. ∎

=== LEMMA ===
### L20 (Unconditional reduction for a fixed curve; any $E/\mathbb Q$, CM or not)

**Statement.** Let $A>0$, $X\ge\max(3^{40},21,N_E+1)$, $1\le K\le2^{(\log X)^A}$ and $Y=X^{1/40}$. Write $E(\mathbb F_p)[K]\cong\mathbb Z/m_1\times\mathbb Z/m_2$ with $m_1\mid m_2$, and let $a_2(p)$ be the $Y$-smooth part of $m_2$. Then:
$$\frac1{|\mathcal P(X)|}\sum_{p\in\mathcal P(X),\,a_2(p)\le Y}\Pr_P[\mathrm{ord}P\mid K]\le2X^{-1/5}+252X^{-1/4}\big(29(\log X)^{\max(A-1,0)}\big)^{80}.$$
Every remaining $p$ (with $a_2(p)>Y$) has a point of exact order $d$ for some $d\in S(K)\cap(Y,Y^2]$.

**Proof.**
1. **Points of order $d$ for the remaining primes.** If $Y<a_2\le Y^2$, take $d=a_2$. Otherwise D2.2(2) gives $d\mid a_2$ with $Y<d\le Y^2$. Since $d\mid m_2$, D2.4(3) gives a point of exact order $d$.
2. **Primes with $m(p)\le X^{4/5}$.** By D2.3, $\Pr\le X^{4/5}/(X/2)$.
3. **Primes with $m(p)>X^{4/5}$ and $a_2\le Y$.** The smooth part $a=a_1a_2$ of $m(p)$ is at most $Y^2$, since $a_1\mid a_2$. The cofactor $b$ has all its primes in $\{q\mid K:q>Y\}$, a set of size $r<28(\log X)^{A-1}$ by D2.2(1). Also $\Omega(b)\le79$, so $b$ takes at most $\binom{r+79}{79}\le(r+1)^{80}$ values.
   - Writing $n=kab$ with $k<3X^{1/5}$, $n$ takes at most $3X^{1/5}X^{1/20}(r+1)^{80}$ values.
   - Each value comes from at most $28X^{1/2}/\log X$ primes (D2.3).
   - Divide by $X/(3\log X)$ (D2.0).
   - Finally $r+1\le29(\log X)^{\max(A-1,0)}$. ∎

=== LEMMA ===
### L21 (Fixed non-CM curve, every $A>0$; conditional on GRH for all $\zeta_{\mathbb Q(E[d])}$, $d\le X^{1/20}$)

**Statement.** Let $E/\mathbb Q$ be non-CM, $A>0$ and $\bar A=\max(A,1)$. Then for $X\ge X_0(E,A)$ (effective in $A$, $N_E$, $I_E$, $c_0$) and every $1\le K\le2^{(\log X)^A}$:
- $\frac1{|\mathcal P(X)|}\sum_p\Pr_P[\mathrm{ord}P\mid K]\le X^{-1/(81\bar A)}$, with $P$ uniform in $E(\mathbb F_p)$ or in $E(\mathbb F_p)\setminus\{O\}$;
- for $\le(\log X)^B$ exponents on the same $E$, the union is at most $X^{-1/(82\bar A)}$ for $X\ge X_0(E,A,B)$.

Out of scope: a fixed rational point $P\in E(\mathbb Q)$, and mixed-group families.

**Proof.**
1. **Split.** By L20, it remains to handle primes with a point of order $d\in\mathcal D=S(K)\cap(Y,Y^2]$.
2. **Applying L19.** Sum L19 over $d\in\mathcal D$ and divide by $X/(3\log X)$:
   - use $1/\varphi(d)<2(1+\frac{\log X}{20})/d$ (D2.0) and L1(c) with $\beta=1/(2\bar A)$ and $y=\max(s,97)$, noting $y^\beta\le\max(\sqrt{\log X},10)$;
   - use $|\mathcal D|\le X^{1/20}$ and $d^4\le X^{1/5}$.

   This gives
$$6I_E\Big(1+\frac{\log X}{20}\Big)X^{-1/(80\bar A)}e^{6.84\bar A\max(\sqrt{\log X},10)}+243c_0X^{-1/4}(\log X)^2.$$
3. **Comparison.** $X^{-1/(80\bar A)+1/(81\bar A)}=X^{-1/(6480\bar A)}$, which beats $e^{O(\sqrt{\log X})}\log X$. The remaining terms are $X^{-1/5+o(1)}$.
4. **Variants.** For $P\ne O$, use L2(ii).
5. **Union.** Use the union bound and $(\log X)^B\le X^{1/(81\bar A)-1/(82\bar A)}$. ∎

## EXCLUDED

EXCLUDED: An averaged ECM torsion barrier $\Pr\le X^{-c(A)}$ holding for all $X\ge2$ with no threshold $X_0$. It fails at $X=5$, $A=7$, $K=\mathrm{lcm}(1..13)=360360$ (chain length $25$, success probability $1$).

EXCLUDED: Any T1 exponent $c>1$ in the models uniform $(a,b,P)$ or two-stage (curve, then point). It fails because $\Pr[P=O]>1/(3X)$ for every $K$ (L11).

EXCLUDED (dead approach): An unconditional proof for a fixed $E/\mathbb Q$ with $A\ge2$ that handles the order-$d$ primes only through Brun–Titchmarsh divisibility (D2.3(2)). That bound is trivial for $d<X^{1/2}$, while the Type III count needs $Y^2\le X^{1/2-\delta}$, and the two requirements are incompatible. A level-of-distribution input for $d\mid\#E(\mathbb F_p)$ would be needed.

EXCLUDED (method limit): The method "count values of $n$, then use $\le9\sqrt X$ primes per value of $\#\mathcal A_p(\mathbb F_p)$" cannot give a barrier for $A\ge2g/(2g-1)$. It covers $A<2$ for elliptic curves and $A<4/3$ for genus 2, and no more without a hypothesis like H(𝒜,θ) with $\theta<\frac12$.

EXCLUDED (unsupported claim): That H(𝒜,θ) with some $\theta<\frac12$ follows from GRH. This was never proved and must not be used.

EXCLUDED (proof step): D3's "choice of $\beta$" with $\eta=\varepsilon/2$ in Lemma 1.4 does not absorb the polylog factors. Use $\eta=\varepsilon/4$ (L3(b)).