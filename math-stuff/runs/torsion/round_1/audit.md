### Lemma D1.1 (Torsion Subgroup Bound and Reduction of Averaged ECM Models to $\mu_p(K)$)

**Statement.** For a prime $p \ge 5$, let $\mathcal{S}_p := \{(a,b) \in \mathbb{F}_p^2 : 4a^3 + 27b^2 \neq 0\}$, and for $(a,b) \in \mathcal{S}_p$ let $E_{a,b}/\mathbb{F}_p$ be the smooth elliptic curve $y^2 = x^3 + ax + b$ with identity $O$. Let $\mathcal{T}_p := \{(a,b,P) : (a,b) \in \mathcal{S}_p,\, P \in E_{a,b}(\mathbb{F}_p) \setminus \{O\}\}$, and let $N_{\mathrm{iso}}(p)$ be the number of $\mathbb{F}_p$-isomorphism classes of elliptic curves over $\mathbb{F}_p$. For an integer $K \ge 1$, define the single-prime success probability $q_p \in [0, 1]$ in the following models:
- **Model 1:** Sample $(a, x_0, y_0) \in \mathbb{F}_p^3$ uniformly, set $b := y_0^2 - x_0^3 - ax_0$ and $P := (x_0, y_0)$; succeed iff $4a^3 + 27b^2 = 0$ or ($4a^3 + 27b^2 \neq 0$ and $\operatorname{ord}_{E_{a,b}(\mathbb{F}_p)}(P) \mid K$).
- **Model 1':** Sample $(a,b,P) \in \mathcal{T}_p$ uniformly; succeed iff $\operatorname{ord}_{E_{a,b}(\mathbb{F}_p)}(P) \mid K$.
- **Models 2a / 2b:** Sample $(a,b) \in \mathcal{S}_p$ uniformly, then sample $P$ uniformly from $E_{a,b}(\mathbb{F}_p)$ (**2a**) or $E_{a,b}(\mathbb{F}_p) \setminus \{O\}$ (**2b**); succeed iff $\operatorname{ord}_{E_{a,b}(\mathbb{F}_p)}(P) \mid K$.
- **Models 3a / 3b:** Sample an $\mathbb{F}_p$-isomorphism class $[E]$ of elliptic curves over $\mathbb{F}_p$ uniformly from all $N_{\mathrm{iso}}(p)$ classes, then sample $P$ uniformly from $E(\mathbb{F}_p)$ (**3a**) or $E(\mathbb{F}_p) \setminus \{O\}$ (**3b**); succeed iff $\operatorname{ord}_{E(\mathbb{F}_p)}(P) \mid K$.

For an integer $\Delta < 0$ with $\Delta \equiv 0 \text{ or } 1 \pmod 4$, define the half-Hurwitz Kronecker class number
$$H_*(\Delta) := \sum_{\substack{d \ge 1, \, d^2 \mid \Delta \\ \Delta/d^2 \equiv 0, 1 \pmod 4}} \frac{h(\Delta/d^2)}{w(\Delta/d^2)},$$
where $h(D)$ and $w(D) = \#\mathcal{O}_D^\times \in \{2, 4, 6\}$ denote the ideal class number and unit group order of the imaginary quadratic order $\mathcal{O}_D$ of discriminant $D$. Let $I_p := \{ n \in \mathbb{Z} : |n - (p+1)| < 2\sqrt{p} \}$, and define
$$\mu_p(K) := \frac{1}{p} \sum_{n \in I_p} H_*\bigl((p + 1 - n)^2 - 4p\bigr) \frac{\gcd(n, K^2)}{n}.$$
Then:
1. For every elliptic curve $E/\mathbb{F}_p$ ($p \ge 5$) with $\#E(\mathbb{F}_p) = n$, one has $n \in I_p$, $2 \le n \le 2p$, $\#E(\mathbb{F}_p)[K] \mid \gcd(n, K^2)$, and
   $$\frac{\#E(\mathbb{F}_p)[K] - 1}{n - 1} \le \frac{\#E(\mathbb{F}_p)[K]}{n} \le \frac{\gcd(n, K^2)}{n}.$$
2. At every prime $p \ge 5$, $|\mathcal{S}_p| = p(p-1)$, $2p \le N_{\mathrm{iso}}(p) \le 2p + 6$, $|\mathcal{T}_p| \ge p^3 - 3p^2$, and:
   - $q_p \le \mu_p(K)$ in **Models 2a, 2b**;
   - $q_p \le 3\mu_p(K)$ in **Models 3a, 3b**;
   - $q_p \le \frac{3}{p} + 2\mu_p(K)$ in **Model 1**, and $q_p \le \frac{2p}{p - 3}\mu_p(K)$ in **Model 1'**.
3. Let $X \ge 10^5$ be real, let $\mathcal{P}(X) := \{p \text{ prime} : X \le p \le 2X\}$ (which is non-empty), and let $K \ge 1$. Under hierarchical averaging $Q^{\mathrm{hier}}(X; K) := \frac{1}{|\mathcal{P}(X)|} \sum_{p \in \mathcal{P}(X)} q_p$ in any of **Models 1, 1', 2a, 2b, 3a, 3b**, as well as under flat averaging $\frac{\sum_{p \in \mathcal{P}(X)} W_p q_p}{\sum_{p \in \mathcal{P}(X)} W_p}$ with weights $W_p = p^3$ (**Model 1** uniform on $\bigsqcup_{p \in \mathcal{P}(X)} \mathbb{F}_p^3$), $W_p = |\mathcal{T}_p|$ (**Model 1'** uniform on $\bigsqcup_{p \in \mathcal{P}(X)} \mathcal{T}_p$), $W_p = |\mathcal{S}_p| = p(p-1)$ (curve-weighted **Models 2a, 2b**), or $W_p = N_{\mathrm{iso}}(p)$ (class-weighted **Models 3a, 3b**), the succeeding probability is bounded above by
   $$Q(X; K) := \frac{3}{X} + \frac{27}{|\mathcal{P}(X)|} \sum_{p \in \mathcal{P}(X)} \mu_p(K).$$

**Proof.**
**(1)** By Hasse's theorem (H. Hasse, 1936, *J. Reine Angew. Math.* **175**, 55–62, 69–88, 193–203; J. H. Silverman, 2009, *The Arithmetic of Elliptic Curves*, 2nd ed., Springer, Theorem V.1.1, p. 138), $|\#E(\mathbb{F}_p) - (p + 1)| \le 2\sqrt{p}$; since $p$ is prime, $4p$ is not a square in $\mathbb{Z}$, so strict inequality holds and $n \in I_p$. For $p \ge 5$, $n > 6 - 2\sqrt{5} > 1.52$, so $n \ge 2$ as an integer. For the upper bound, $n \le p + 1 + \lfloor 2\sqrt{p} \rfloor$: at $p = 5$, $\lfloor 2\sqrt{5} \rfloor = 4$ gives $n \le 10 = 2p$, while for $p \ge 7$, $(p-1)^2 - 4p = p(p-6) + 1 > 0$ gives $2\sqrt{p} < p - 1$ and $n < 2p$. Thus $2 \le n \le 2p$.

By Silverman (2009, Corollary III.6.4, p. 86), $E[\ell^k](\overline{\mathbb{F}_p}) \cong (\mathbb{Z}/\ell^k\mathbb{Z})^2$ for primes $\ell \neq p$ and $E[p^k](\overline{\mathbb{F}_p}) \cong \{O\}$ or $\mathbb{Z}/p^k\mathbb{Z}$, so the finite abelian group $E(\mathbb{F}_p)$ has rank at most $2$: $E(\mathbb{F}_p) \cong \mathbb{Z}/d_1\mathbb{Z} \times \mathbb{Z}/d_2\mathbb{Z}$ with $1 \le d_1 \mid d_2$ and $d_1 d_2 = n$. Hence $m := \#E(\mathbb{F}_p)[K] = \gcd(d_1, K)\gcd(d_2, K)$ divides both $d_1 d_2 = n$ and $K^2$, so $m \mid \gcd(n, K^2)$ and $1 \le m \le \gcd(n, K^2) \le n$. Since $n \ge 2$ and $m \le n$, $n(m - 1) - m(n - 1) = m - n \le 0$, giving $\frac{m - 1}{n - 1} \le \frac{m}{n} \le \frac{\gcd(n, K^2)}{n}$.

**(2)** Since $p \ge 5$ ($\operatorname{char}(\mathbb{F}_p) \neq 2, 3$), every elliptic curve over $\mathbb{F}_p$ is $\mathbb{F}_p$-isomorphic to some $E_{a,b}$ with $(a,b) \in \mathcal{S}_p$, two models $E_{a,b}, E_{a',b'}$ are $\mathbb{F}_p$-isomorphic iff $(a',b') = (u^4 a, u^6 b)$ for some $u \in \mathbb{F}_p^\times$, and $\#\operatorname{Aut}_{\mathbb{F}_p}(E) \in \{2, 4, 6\}$ since $\{\pm 1\} \le \operatorname{Aut}_{\mathbb{F}_p}(E) \le \operatorname{Aut}_{\overline{\mathbb{F}_p}}(E)$ (Silverman 2009, §III.1, pp. 42–45, Proposition III.1.4, Proposition A.1.1, and Proposition A.1.2). In $\mathbb{F}_p^2$, $4a^3 + 27b^2 = 0$ holds at $(0,0)$ and, for $a \in \mathbb{F}_p^\times$, has $2$ solutions $b$ when $-3a \in (\mathbb{F}_p^\times)^2$ and $0$ otherwise; since $a \mapsto -3a$ permutes $\mathbb{F}_p^\times$ and $\#(\mathbb{F}_p^\times)^2 = \frac{p-1}{2}$, there are $1 + 2\cdot\frac{p-1}{2} = p$ singular pairs, so $|\mathcal{S}_p| = p(p-1)$. Under $(a,b) \mapsto (u^4 a, u^6 b)$, the orbit of $[E]$ in $\mathcal{S}_p$ has size $\frac{p-1}{\#\operatorname{Aut}_{\mathbb{F}_p}(E)}$.

By Deuring's theorem in Kronecker class-number form (M. Deuring, 1941, *Abh. Math. Sem. Univ. Hamburg* **14**, 197–272; R. Schoof, 1987, *J. Combin. Theory Ser. A* **46**, 183–211, §2, Theorem 4.6, and Theorem 4.9; H. W. Lenstra, Jr., 1987, *Ann. of Math.* (2) **126**, 649–673, eq. (1.7), p. 654, where Hurwitz's $H(\Delta) = 2 H_*(\Delta)$ is normalized by $w'(D) = w(D)/2$), for every prime $p \ge 5$ and every integer $t$ with $|t| < 2\sqrt{p}$,
$$\sum_{\substack{[E]/\mathbb{F}_p \\ \#E(\mathbb{F}_p) = p + 1 - t}} \frac{1}{\#\operatorname{Aut}_{\mathbb{F}_p}(E)} = \frac{1}{2} H(t^2 - 4p) = H_*(t^2 - 4p).$$
- *Models 2a, 2b:* Uniform $(a,b) \in \mathcal{S}_p$ selects $[E]$ with probability $\frac{(p-1)/\#\operatorname{Aut}_{\mathbb{F}_p}(E)}{p(p-1)} = \frac{1}{p \, \#\operatorname{Aut}_{\mathbb{F}_p}(E)}$. Part (1) and Deuring's formula yield $q_p \le \sum_{n \in I_p} \frac{1}{p} H_*((p+1-n)^2 - 4p) \frac{\gcd(n, K^2)}{n} = \mu_p(K)$.
- *Models 3a, 3b:* Classifying $(a,b) \in \mathcal{S}_p$ by $j(E_{a,b}) = 1728 \frac{4a^3}{4a^3 + 27b^2} \in \mathbb{F}_p$, $j = 0$ ($a = 0, b \in \mathbb{F}_p^\times$) gives $[\mathbb{F}_p^\times : (\mathbb{F}_p^\times)^6] = \gcd(p-1, 6) \in \{2, 6\}$ classes, $j = 1728$ ($b = 0, a \in \mathbb{F}_p^\times$) gives $[\mathbb{F}_p^\times : (\mathbb{F}_p^\times)^4] = \gcd(p-1, 4) \in \{2, 4\}$ classes, and each $j \in \mathbb{F}_p \setminus \{0, 1728\}$ (putting $c := \frac{j}{1728-j} \in \mathbb{F}_p^\times \setminus \{-1\}$ and $(a_0, b_0) := (3c, 2c) \in \mathcal{S}_p$) has fiber $\{(d^2 a_0, d^3 b_0) : d \in \mathbb{F}_p^\times\}$, which splits into $[\mathbb{F}_p^\times : (\mathbb{F}_p^\times)^2] = 2$ classes. Hence $2p \le 2(p-2) + 2 + 2 \le N_{\mathrm{iso}}(p) \le 2(p-2) + 6 + 4 = 2p + 6$. Since $\#\operatorname{Aut}_{\mathbb{F}_p}(E) \le 6$, $\frac{1}{N_{\mathrm{iso}}(p)} \le \frac{1}{2p} \le \frac{3}{p \, \#\operatorname{Aut}_{\mathbb{F}_p}(E)}$, giving $q_p \le 3\mu_p(K)$.
- *Models 1 and 1':* The map $(a, x_0, y_0) \mapsto (a, y_0^2 - x_0^3 - ax_0, (x_0, y_0))$ is a bijection from smooth triples in $\mathbb{F}_p^3$ onto $\mathcal{T}_p$. For each $(x_0, y_0) \in \mathbb{F}_p^2$ with $c_0 := y_0^2 - x_0^3$, $4a^3 + 27(c_0 - x_0 a)^2 \in \mathbb{F}_p[a]$ has degree $3$ (as $4 \neq 0$ in $\mathbb{F}_p$), hence at most $3$ roots $a \in \mathbb{F}_p$; summing over $(x_0, y_0) \in \mathbb{F}_p^2$ gives at most $3p^2$ singular triples and $p^3 - 3p^2 \le |\mathcal{T}_p| \le p^3$. Each $(a,b) \in \mathcal{S}_p$ with $\#E_{a,b}(\mathbb{F}_p) = n$ contributes $\#E_{a,b}(\mathbb{F}_p)[K] - 1 < \gcd(n, K^2) \le 2p \frac{\gcd(n, K^2)}{n}$ succeeding triples in $\mathcal{T}_p$ (using $n \le 2p$). Summing over $(a,b) \in \mathcal{S}_p$ gives fewer than
  $$\sum_{n \in I_p} (p - 1) H_*\bigl((p+1-n)^2 - 4p\bigr) \cdot 2p \frac{\gcd(n, K^2)}{n} < 2p^3 \mu_p(K)$$
  succeeding smooth triples. Dividing by $p^3$ (after adding $\le 3p^2$ singular triples) yields $q_p \le \frac{3}{p} + 2\mu_p(K)$ in Model 1; dividing by $|\mathcal{T}_p| \ge p^3 - 3p^2$ yields $q_p \le \frac{2p}{p-3}\mu_p(K)$ in Model 1'.

**(3)** For $X \ge 10^5$, $\mathcal{P}(X) \neq \emptyset$ (for instance by Rosser and Schoenfeld, 1962, *Illinois J. Math.* **6**, 64–94, Corollary 1, p. 69: $\pi(2X) - \pi(X) > \frac{2X}{\log(2X)} - \frac{1.25506 X}{\log X} > 0$, or elementarily by Lemma D1.3(3)). For every $p \in \mathcal{P}(X)$, $p \ge X \ge 10^5$ implies $\frac{2p}{p-3} < 3$ and $\frac{3}{p} \le \frac{3}{X}$, so $q_p \le \frac{3}{X} + 3\mu_p(K)$ in all six models, giving $Q^{\mathrm{hier}}(X; K) \le \frac{3}{X} + \frac{3}{|\mathcal{P}(X)|}\sum_{p \in \mathcal{P}(X)} \mu_p(K) \le Q(X; K)$. For the four flat weighting schemes $W_p$ on $p \in [X, 2X]$ ($X \ge 10^5$):
- $W_p = p^3 \in [X^3, 8X^3]$ has $\frac{\max W_p}{\min W_p} \le 8$;
- $W_p = |\mathcal{T}_p| \in [X^3(1 - 3/X), 8X^3]$ has $\frac{\max W_p}{\min W_p} \le \frac{8}{1 - 3 \cdot 10^{-5}} < 9$;
- $W_p = p(p-1) \in [X(X-1), 2X(2X-1)]$ has $\frac{\max W_p}{\min W_p} \le \frac{4X - 2}{X - 1} < 5$;
- $W_p = N_{\mathrm{iso}}(p) \in [2X, 4X + 6]$ has $\frac{\max W_p}{\min W_p} \le 2 + \frac{3}{X} < 3$.

In all four cases $\frac{\max_{p \in \mathcal{P}(X)} W_p}{\min_{p \in \mathcal{P}(X)} W_p} \le 9$, so
$$\frac{\sum_{p \in \mathcal{P}(X)} W_p q_p}{\sum_{p \in \mathcal{P}(X)} W_p} \le \frac{3}{X} + 3 \cdot \frac{9}{|\mathcal{P}(X)|} \sum_{p \in \mathcal{P}(X)} \mu_p(K) = Q(X; K). \qquad \blacksquare$$

=== LEMMA ===

### Lemma D1.2 (Explicit Upper Bound on the Half-Hurwitz Kronecker Class Number $H_*(\Delta)$)

**Statement.** For an integer $\Delta < 0$ with $\Delta \equiv 0 \text{ or } 1 \pmod 4$, define
$$H_*(\Delta) := \sum_{\substack{d \ge 1, \, d^2 \mid \Delta \\ \Delta/d^2 \equiv 0, 1 \pmod 4}} \frac{h(\Delta/d^2)}{w(\Delta/d^2)},$$
where $h(D)$ and $w(D) = \#\mathcal{O}_D^\times \in \{2, 4, 6\}$ are the ideal class number and unit group order of the imaginary quadratic order $\mathcal{O}_D$ of discriminant $D$. Then
$$H_*(\Delta) \le \frac{1}{2}\sqrt{|\Delta|}\bigl(\log|\Delta| + 2\bigr)^3.$$

**Proof.** Every imaginary quadratic discriminant $\Delta < 0$ ($\Delta \equiv 0, 1 \pmod 4$) factors uniquely as $\Delta = D_0 f^2$, where $D_0 < 0$ is a fundamental discriminant (so $k := |D_0| \ge 3$) and $f \ge 1$ is an integer; the integers $d \ge 1$ with $d^2 \mid \Delta$ and $\Delta/d^2 \equiv 0, 1 \pmod 4$ are precisely the divisors $d \mid f$, and setting $c = f/d$ re-indexes the sum over $c \mid f$ (D. A. Cox, 2013, *Primes of the Form $x^2 + ny^2$*, 2nd ed., Wiley, Lemma 7.2, p. 133).

Let $\chi(n) := \left(\frac{D_0}{n}\right)$ be the Kronecker symbol, which is a real non-principal primitive Dirichlet character modulo $k = |D_0|$ (H. Davenport, 2000, *Multiplicative Number Theory*, 3rd ed., GTM **74**, Springer, Chapter 5, pp. 37–40). By periodicity and non-principality, $\sum_{n=1}^k \chi(n) = 0$. For $m \ge k$, set $A(m) := \sum_{n=k+1}^m \chi(n)$ (with $A(k) = 0$) and write $m \equiv r \pmod k$ with $0 \le r < k$; then $A(m) = \sum_{n=1}^r \chi(n) = -\sum_{n=r+1}^k \chi(n)$, so $|A(m)| \le \min(r, k - r) \le \frac{k}{2}$. Summation by parts for $M > k$ gives
$$\sum_{n=k+1}^M \frac{\chi(n)}{n} = \frac{A(M)}{M} + \sum_{m=k+1}^{M-1} A(m)\left(\frac{1}{m} - \frac{1}{m+1}\right).$$
Letting $M \to \infty$ and bounding $|\chi(n)| \le 1$ for $1 \le n \le k$ yields
$$L(1, \chi) \le \sum_{n=1}^k \frac{1}{n} + \frac{k}{2}\sum_{m=k+1}^\infty \left(\frac{1}{m} - \frac{1}{m+1}\right) \le 1 + \int_1^k \frac{dt}{t} + \frac{k}{2(k+1)} < \log k + \frac{3}{2}.$$
By Dirichlet's class number formula (Davenport 2000, Chapter 6, eq. (15), p. 51), $\frac{h(D_0)}{w(D_0)} = \frac{\sqrt{k}}{2\pi} L(1, \chi) \le \frac{\sqrt{|D_0|}}{2\pi}\bigl(\log|D_0| + \frac{3}{2}\bigr)$.

By Dedekind's conductor formula (Cox 2013, Theorem 7.24, p. 146), since $w(D_0) = [\mathcal{O}_{D_0}^\times : \mathcal{O}_{D_0 c^2}^\times] w(D_0 c^2)$, for every $c \mid f$,
$$\frac{h(D_0 c^2)}{w(D_0 c^2)} = \frac{h(D_0)}{w(D_0)} c \prod_{q \mid c}\left(1 - \left(\frac{D_0}{q}\right)\frac{1}{q}\right) \le \frac{h(D_0)}{w(D_0)} c \prod_{q \mid c}\left(1 + \frac{1}{q}\right) = \frac{h(D_0)}{w(D_0)} \sum_{e \mid c} \mu^2(e)\frac{c}{e} \le \frac{h(D_0)}{w(D_0)} \sigma(c),$$
where $\sigma(c) = \sum_{a \mid c} a$. Summing over $c \mid f$ and writing $f = c u$, $c = a v$ (so $a = \frac{f}{u v}$),
$$\sum_{c \mid f} \sigma(c) = \sum_{u v a = f} a = f \sum_{u v \mid f} \frac{1}{u v} \le f \left(\sum_{u=1}^f \frac{1}{u}\right)^2 \le f (\log f + 1)^2.$$
Since $|D_0| f^2 = |\Delta|$ with $|D_0| \ge 3$, we have $\sqrt{|D_0|} f = \sqrt{|\Delta|}$, $\log|D_0| + \frac{3}{2} < \log|\Delta| + 2$, $\log f + 1 \le \frac{1}{2}\log(|\Delta|/3) + 1 < \log|\Delta| + 2$, and $\frac{1}{2\pi} < \frac{1}{2}$. Multiplying gives
$$H_*(\Delta) = \sum_{c \mid f} \frac{h(D_0 c^2)}{w(D_0 c^2)} \le \frac{\sqrt{|\Delta|}}{2\pi}\left(\log|D_0| + \frac{3}{2}\right)(\log f + 1)^2 \le \frac{1}{2}\sqrt{|\Delta|}\bigl(\log|\Delta| + 2\bigr)^3. \qquad \blacksquare$$

=== LEMMA ===

### Lemma D1.3 (Elementary Chebyshev Bounds)

**Statement.** Let $\pi(x) := \#\{p \le x : p \text{ prime}\}$, $\vartheta(x) := \sum_{p \le x} \log p$, and $\psi(x) := \sum_{p^k \le x} \log p$ for real $x \ge 1$, and let $\mathcal{P}(X) := \{p \text{ prime} : X \le p \le 2X\}$.
1. For all real $x \ge 1$, $\vartheta(x) \le (2\log 2)x$ and $0 \le \psi(x) - \vartheta(x) \le 2\sqrt{x}\log x$.
2. For every integer $N \ge 10^5$, $\vartheta(2N) - \vartheta(N) \ge \frac{1}{4}N$.
3. For every real $X \ge 10^5$, $|\mathcal{P}(X)| \ge \pi(2X) - \pi(X) \ge \frac{X}{5\log(2X)}$ (with $|\mathcal{P}(X)| = \pi(2X) - \pi(X)$ whenever $X$ is not prime).
4. Let $s > 0$ and let $K \in \mathbb{Z}$ satisfy $1 \le K \le 2^s$. If $K$ has $r \ge 1$ distinct prime factors and $p_r$ denotes the $r$-th prime ($p_1 = 2, p_2 = 3, \dots$), then $p_r \le \max\bigl(2 \cdot 10^5, \, 7s\bigr)$.

**Proof.**
**(1)** We prove $\vartheta(m) \le (2\log 2)m$ for all integers $m \ge 1$ by strong induction on $m$. For $m = 1, 2$, $\vartheta(1) = 0$ and $\vartheta(2) = \log 2 \le 4\log 2$. For $m = 2k$ ($k \ge 2$), $2k$ is composite, so $\vartheta(2k) = \vartheta(2k-1) \le (2\log 2)(2k-1) < (2\log 2)m$. For $m = 2k + 1$ ($k \ge 1$), every prime $p \in (k+1, 2k+1]$ divides $\binom{2k+1}{k+1}$; since $\binom{2k+1}{k} = \binom{2k+1}{k+1}$ appear twice in $(1+1)^{2k+1} = 2^{2k+1}$, we have $\binom{2k+1}{k+1} \le 2^{2k}$, whence $\vartheta(2k+1) - \vartheta(k+1) \le \log\binom{2k+1}{k+1} \le (2\log 2)k$, and adding $\vartheta(k+1) \le (2\log 2)(k+1)$ completes the induction. For real $x \ge 1$, $\vartheta(x) = \vartheta(\lfloor x \rfloor) \le (2\log 2)\lfloor x \rfloor \le (2\log 2)x$. Moreover, only primes $p \le \sqrt{x}$ can have $p^2 \le x$, and for each such $p$ there are $\lfloor \frac{\log x}{\log p} \rfloor - 1 < \frac{\log x}{\log p}$ integers $k \ge 2$ with $p^k \le x$; hence
$$0 \le \psi(x) - \vartheta(x) = \sum_{p \le \sqrt{x}} \bigl(\lfloor \log_p x \rfloor - 1\bigr)\log p \le \pi(\sqrt{x})\log x \le \sqrt{x}\log x \le 2\sqrt{x}\log x.$$

**(2)** Let $N \ge 10^5$ be an integer. Since $\binom{2N}{N}$ is the largest of the $2N + 1$ terms in $\sum_{j=0}^{2N} \binom{2N}{j} = 2^{2N}$, $\log\binom{2N}{N} \ge (2\log 2)N - \log(2N + 1)$. By Legendre's formula, $v_p\binom{2N}{N} = \sum_{k \ge 1} \bigl(\lfloor \frac{2N}{p^k} \rfloor - 2\lfloor \frac{N}{p^k} \rfloor\bigr)$, where every summand lies in $\{0, 1\}$ and vanishes for $p^k > 2N$. In particular:
- for $N < p \le 2N$, $v_p\binom{2N}{N} = 1$;
- for $\frac{2}{3}N < p \le N$, $\lfloor \frac{2N}{p} \rfloor = 2 = 2\lfloor \frac{N}{p} \rfloor$ and $p^2 > \frac{4}{9}N^2 > 2N$, so $v_p\binom{2N}{N} = 0$;
- for $\sqrt{2N} < p \le \frac{2}{3}N$, $p^2 > 2N$ so $v_p\binom{2N}{N} \le 1$;
- for $p \le \sqrt{2N}$, $p^{v_p\binom{2N}{N}} \le 2N$, contributing at most $\pi(\sqrt{2N})\log(2N) \le \sqrt{2N}\log(2N)$.

Using $\vartheta(\frac{2}{3}N) \le \frac{4\log 2}{3}N$ from (1), we obtain
$$\vartheta(2N) - \vartheta(N) \ge \log\binom{2N}{N} - \vartheta\left(\frac{2}{3}N\right) - \sqrt{2N}\log(2N) \ge \frac{2\log 2}{3}N - \sqrt{2N}\log(2N) - \log(2N + 1).$$
Now $\log 2 = \sum_{m=1}^\infty \frac{1}{m 2^m} > \frac{1}{2} + \frac{1}{8} + \frac{1}{24} + \frac{1}{64} = \frac{131}{192} > 0.682$, so $\frac{2\log 2}{3} > 0.454$. Also $e > 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} = \frac{65}{24} > 2.7$, so $e^2 > 7.29 > 7$ and $e^{13} = e(e^2)^6 > 2.7 \times 7^6 = 317652.3 > 2\cdot 10^5 + 1$. Since $u \mapsto \frac{\log u}{\sqrt{u}}$ and $u \mapsto \frac{\log(u+1)}{u}$ decrease on $[e^2, \infty)$, for all $N \ge 10^5$ ($u = 2N \ge 2\cdot 10^5$, $\sqrt{2\cdot 10^5} < 448$, $\log(2\cdot 10^5 + 1) < 13$),
$$\frac{\sqrt{2N}\log(2N) + \log(2N + 1)}{N} \le \frac{448 \times 13 + 13}{10^5} < 0.059,$$
giving $\vartheta(2N) - \vartheta(N) \ge (0.454 - 0.059)N = 0.395 N > \frac{1}{4}N$.

**(3)** For real $X \ge 10^5$, set $N := \lfloor X \rfloor \ge 10^5$. Because primes are integers, $\vartheta(X) = \vartheta(N)$, while $2X \ge 2N$ gives $\vartheta(2X) \ge \vartheta(2N)$. By (2) and $N > X - 1$,
$$\bigl(\pi(2X) - \pi(X)\bigr)\log(2X) \ge \sum_{X < p \le 2X} \log p = \vartheta(2X) - \vartheta(X) \ge \vartheta(2N) - \vartheta(N) \ge \frac{N}{4} > \frac{X - 1}{4} \ge \frac{X}{5}$$
(since $\frac{X - 1}{4} - \frac{X}{5} = \frac{X}{20} - \frac{1}{4} > 0$ for $X \ge 10^5$). Dividing by $\log(2X)$ gives $|\mathcal{P}(X)| \ge \pi(2X) - \pi(X) \ge \frac{X}{5\log(2X)}$.

**(4)** If $p_r \le 2\cdot 10^5$, the bound holds. Suppose $p_r > 2\cdot 10^5$, and set $N := \lfloor p_r / 2 \rfloor \ge 10^5$, so $2N \le p_r \le 2N + 1$ and $N \ge \frac{p_r - 1}{2}$. Listing the prime factors of $K$ as $q_1 < \dots < q_r$, we have $p_i \le q_i$, so by (2),
$$s \log 2 \ge \log K \ge \sum_{i=1}^r \log q_i \ge \vartheta(p_r) \ge \vartheta(2N) - \vartheta(N) \ge \frac{N}{4} \ge \frac{p_r - 1}{8} \ge 25000.$$
Using $\log 2 = 2\sum_{k=0}^\infty \frac{1}{(2k+1)3^{2k+1}} < 2\bigl(\frac{1}{3} + \frac{1}{81(1 - 1/9)}\bigr) = \frac{25}{36}$, we get $s > 25000 \cdot \frac{36}{25} = 36000 > 1$ and $p_r \le 8(\log 2)s + 1 < \frac{50}{9}s + 1 < 6s + 1 < 7s$. $\blacksquare$

=== LEMMA ===

### Lemma D1.4 (Short-Interval-to-Global Averaging, Gauss Divisor Sum, and Prime Compression)

**Statement.** For a prime $p \ge 5$ and integer $K \ge 1$, let $I_p := \{n \in \mathbb{Z} : |n - (p+1)| < 2\sqrt{p}\}$ and
$$\mu_p(K) := \frac{1}{p}\sum_{n \in I_p} H_*\bigl((p + 1 - n)^2 - 4p\bigr)\frac{\gcd(n, K^2)}{n}, \qquad H_*(\Delta) := \sum_{\substack{d \ge 1,\, d^2 \mid \Delta \\ \Delta/d^2 \equiv 0, 1 \pmod 4}} \frac{h(\Delta/d^2)}{w(\Delta/d^2)}.$$
For real $Z \ge 1$ and $y \ge 1$, let $\Psi(Z, y) := \#\{n \in \mathbb{Z} \cap [1, Z] : p \mid n \implies p \le y\}$, and let $\mathcal{P}(X) := \{p \text{ prime} : X \le p \le 2X\}$. Then for every real $X \ge 10^5$, every $s > 0$, and every integer $K$ with $1 \le K \le 2^s$, setting $y := \max\bigl(2 \cdot 10^5, \, 7s\bigr)$, one has
$$\frac{1}{|\mathcal{P}(X)|} \sum_{p \in \mathcal{P}(X)} \mu_p(K) \le \frac{150 \log(2X)\bigl(\log(8X) + 2\bigr)^3}{X} \, \Psi(3X, y).$$

**Proof.** Fix $X \ge 10^5$. For every $p \in \mathcal{P}(X) \subseteq [X, 2X]$ and $n \in I_p$, the discriminant $\Delta := (p + 1 - n)^2 - 4p < 0$ satisfies $\Delta \equiv 0, 1 \pmod 4$ and $|\Delta| \le 4p \le 8X$. By Lemma D1.2,
$$\frac{H_*(\Delta)}{p} \le \frac{\frac{1}{2}\sqrt{4p}\bigl(\log(4p) + 2\bigr)^3}{p} = \frac{\bigl(\log(4p) + 2\bigr)^3}{\sqrt{p}} \le \frac{\bigl(\log(8X) + 2\bigr)^3}{\sqrt{X}}.$$
Moreover, since $\sqrt{X} \ge \sqrt{10^5} > 316$, every $n \in I_p$ ($p \in [X, 2X]$) satisfies
$$n > X + 1 - 2\sqrt{X} > \frac{9}{10}X \qquad \text{and} \qquad n < 2X + 1 + 2\sqrt{2X} < 3X.$$
For each fixed integer $n \in [1, 3X]$, any $p \in \mathcal{P}(X)$ with $n \in I_p$ satisfies $|p - (n - 1)| < 2\sqrt{p} \le 2\sqrt{2X}$, so $p$ lies in an open interval of length $4\sqrt{2X}$, which contains at most $4\sqrt{2X} + 1 < 6\sqrt{X}$ integers (as $4\sqrt{2} < 5.7$ and $1 < 0.3\sqrt{X}$). Interchanging sums gives
$$\sum_{p \in \mathcal{P}(X)} \mu_p(K) \le \frac{\bigl(\log(8X) + 2\bigr)^3}{\sqrt{X}} \cdot \frac{10}{9X} \cdot 6\sqrt{X} \sum_{1 \le n \le 3X} \gcd(n, K^2) = \frac{20\bigl(\log(8X) + 2\bigr)^3}{3X} \sum_{1 \le n \le 3X} \gcd(n, K^2).$$
Let $\mathcal{S}_K$ be the set of positive integers all of whose prime factors divide $K$. Using Gauss's identity $g = \sum_{d \mid g} \varphi(d)$ and $\varphi(d) \le d$,
$$\sum_{1 \le n \le 3X} \gcd(n, K^2) = \sum_{\substack{d \mid K^2 \\ d \le 3X}} \varphi(d)\left\lfloor \frac{3X}{d} \right\rfloor \le 3X \sum_{\substack{d \mid K^2 \\ d \le 3X}} \frac{\varphi(d)}{d} \le 3X \, \#\{d \in \mathcal{S}_K : d \le 3X\}.$$
If $K = 1$, $\#\{d \in \mathcal{S}_K : d \le 3X\} = 1 \le \Psi(3X, y)$. If $K > 1$ has distinct prime factors $q_1 < \dots < q_r$ ($r \ge 1$), let $p_1 < \dots < p_r$ be the first $r$ primes; by Lemma D1.3(4), $p_r \le y$. Since $p_i \le q_i$, the prime-compression map $\prod_{i=1}^r q_i^{e_i} \mapsto \prod_{i=1}^r p_i^{e_i}$ injects $\{d \in \mathcal{S}_K : d \le 3X\}$ into $\{m \in \mathbb{Z} \cap [1, 3X] : p \mid m \implies p \le y\}$, so $\#\{d \in \mathcal{S}_K : d \le 3X\} \le \Psi(3X, y)$. Dividing by $|\mathcal{P}(X)| \ge \frac{X}{5\log(2X)}$ (Lemma D1.3(3)) gives constant $20 \times 5 = 100 \le 150$, proving the claim. $\blacksquare$

=== LEMMA ===

### Lemma D1.5 (Explicit Smooth-Number Bound via Rankin's Method)

**Statement.** For real numbers $Z \ge 1$ and $y \ge 2$, let $\Psi(Z, y) := \#\{ n \in \mathbb{Z} \cap [1, Z] : p \mid n \implies p \le y \}$. Then for every $\alpha \in (0, 1)$, setting $B_\alpha := (1 - 2^{-\alpha})^{-1}$, one has
$$\Psi(Z, y) \le Z^\alpha \exp\left(\frac{B_\alpha}{1 - \alpha} y^{1 - \alpha}\right).$$

**Proof.** Every $n \in \mathbb{Z} \cap [1, Z]$ whose prime factors are all $\le y$ satisfies $1 \le (Z/n)^\alpha$. By unique factorization and absolute convergence of the finite Euler product for $\alpha > 0$,
$$\Psi(Z, y) \le \sum_{\substack{n \ge 1 \\ p \mid n \implies p \le y}} \left(\frac{Z}{n}\right)^\alpha = Z^\alpha \prod_{p \le y} \left(1 - p^{-\alpha}\right)^{-1}.$$
For every prime $p \ge 2$, $0 < p^{-\alpha} \le 2^{-\alpha} < 1$, so
$$-\log(1 - p^{-\alpha}) = \sum_{k=1}^\infty \frac{p^{-k\alpha}}{k} \le p^{-\alpha} \sum_{k=0}^\infty 2^{-k\alpha} = B_\alpha p^{-\alpha}.$$
Since $t \mapsto t^{-\alpha}$ is strictly decreasing on $[1, \infty)$, summing over primes $p \le y$ gives
$$\sum_{p \le y} p^{-\alpha} \le \sum_{n=2}^{\lfloor y \rfloor} n^{-\alpha} \le \int_1^{\lfloor y \rfloor} t^{-\alpha}\,dt \le \int_1^y t^{-\alpha}\,dt = \frac{y^{1-\alpha} - 1}{1 - \alpha} < \frac{y^{1-\alpha}}{1 - \alpha}.$$
Multiplying by $B_\alpha$ and exponentiating yields $\prod_{p \le y}(1 - p^{-\alpha})^{-1} \le \exp\bigl(\frac{B_\alpha}{1 - \alpha} y^{1 - \alpha}\bigr)$, completing the proof. $\blacksquare$

=== LEMMA ===

### Theorem D1.6 (Unconditional Averaged ECM Torsion Barrier — T1 for Verified Models)

**Statement.** Let $\mathcal{P}(X) := \{p \text{ prime} : X \le p \le 2X\}$. For each prime $p \ge 5$, let $\mathcal{S}_p$, $\mathcal{T}_p$, $N_{\mathrm{iso}}(p)$, Models 1, 1', 2a, 2b, 3a, 3b, $H_*(\Delta)$, $\mu_p(K)$, and
$$Q(X; K) := \frac{3}{X} + \frac{27}{|\mathcal{P}(X)|}\sum_{p \in \mathcal{P}(X)} \mu_p(K)$$
be defined as in Lemma D1.1.
1. Let $A > 0$ and $\varepsilon \in \bigl(0, \min(1, 1/A)\bigr)$, set $c(A, \varepsilon) := \min(1, 1/A) - \varepsilon > 0$, and define $X_0(A, \varepsilon)$ by:
   - for $0 < A \le 1$, with $B_{\varepsilon/2} := (1 - 2^{-\varepsilon/2})^{-1}$,
     $$X_0(A, \varepsilon) := \exp\left(\max\left\{ e^{13}, \; \frac{3600}{\varepsilon^2}, \; \left(\frac{48 B_{\varepsilon/2}}{\varepsilon}\right)^{2/\varepsilon} \right\}\right);$$
   - for $A > 1$, with $C_A := \bigl(1 - 2^{-(1 - 1/A)}\bigr)^{-1}$,
     $$X_0(A, \varepsilon) := \exp\left(\exp\left(\max\left\{ 13, \; \frac{81(A + 1)}{A^2 \varepsilon^2}, \; \frac{7 C_A}{\varepsilon}, \; \log\left(\frac{900}{\varepsilon^2} + \frac{2A}{A - 1}\right) \right\}\right)\right).$$
   Then for every real $X \ge X_0(A, \varepsilon)$ and every integer $K$ with $1 \le K \le 2^{(\log X)^A}$, one has $Q(X; K) \le X^{-c(A, \varepsilon)}$, and hence $\Pr[\text{success}] \le X^{-c(A, \varepsilon)}$ across all models and averaging schemes in Lemma D1.1(3).
2. Specializing $\varepsilon = \frac{1}{2\max(1, A)}$ gives $Q(X; K) \le X^{-c(A)}$ with $c(A) = \frac{1}{2\max(1, A)}$ for all $X \ge X_0(A)$, where $X_0(A) := \exp(2 \cdot 10^{11})$ for $0 < A \le 1$, and
   $$X_0(A) := \exp\left(\exp\left(\max\left\{ 324(A + 1), \; \frac{14 A}{1 - 2^{-(1 - 1/A)}}, \; \log\left(3600 A^2 + \frac{2A}{A - 1}\right) \right\}\right)\right) \quad \text{for } A > 1.$$
3. For all $X \ge X_0(A, \varepsilon)$ and $1 \le K \le 2^{(\log X)^A}$, in Models 2 and 3 (both hierarchical over $p \in \mathcal{P}(X)$ and flat over pairs $(p, E)$ with $W_p = |\mathcal{S}_p|$ or $W_p = N_{\mathrm{iso}}(p)$):
   - the fraction of pairs $(p, E)$ with $\exp(E(\mathbb{F}_p)) \mid K$ (in particular, with $\#E(\mathbb{F}_p) \mid K$) is at most $X^{-c(A, \varepsilon)}$;
   - for any $\eta \in (0, 1]$, the fraction of pairs $(p, E)$ with $\Pr_{P \in E(\mathbb{F}_p)}[\operatorname{ord}(P) \mid K] \ge \eta$ (or $\Pr_{P \in E(\mathbb{F}_p) \setminus \{O\}}[\operatorname{ord}(P) \mid K] \ge \eta$) is at most $\eta^{-1} X^{-c(A, \varepsilon)}$.

**Proof.**
**(1)** Set $u := \log X$ and $s := u^A$. In both regimes $u \ge e^{13}$. Since $e > 2.7$, $e^2 > 7$ and $e^{13} = e(e^2)^6 > 2.7 \times 7^6 = 317652.3 > 2 \cdot 10^5$, so $X = e^u > 10^5$. Applying Lemma D1.1(3), Lemma D1.4 (with $y := \max(2\cdot 10^5, 7u^A)$), and Lemma D1.5 (with $Z = 3X$ and $\alpha \in (0, 1)$ to be chosen) yields
$$Q(X; K) \le \frac{3}{X} + \frac{4050\log(2X)\bigl(\log(8X) + 2\bigr)^3}{X} (3X)^\alpha \exp\left(\frac{B_\alpha}{1 - \alpha} y^{1 - \alpha}\right).$$
For $u \ge e^{13} > 3.17 \cdot 10^5$, $\log(2X) = u + \log 2 < 1.01 u$, $\log(8X) + 2 < u + 5 < 1.01 u$, and $3^\alpha < 3$, while $4050 \cdot 3 \cdot (1.01)^4 < 13000 < \frac{1}{2} e^{13} \le \frac{1}{2} u$. Thus
$$Q(X; K) \le 3 e^{-u} + \frac{1}{2} u^4 e^{(\alpha - 1)u + \frac{B_\alpha}{1 - \alpha} y^{1 - \alpha}}.$$
Also note that for all $u \ge 1$, $\log u = 2\log(\sqrt{u}) \le \frac{2}{e}\sqrt{u} < \sqrt{u}$.

- *Case 1 ($0 < A \le 1$):* Here $c(A, \varepsilon) = 1 - \varepsilon$ with $\varepsilon \in (0, 1)$. First, $u \ge \frac{3600}{\varepsilon^2}$ implies $\varepsilon u \ge \frac{3600}{\varepsilon} > 3600 > \log 6$, so $3 e^{-u} \le \frac{1}{2} e^{-(1 - \varepsilon)u} = \frac{1}{2} X^{-c(A, \varepsilon)}$. Second, since $u > 2 \cdot 10^5 > 1$ and $A \le 1$, we have $y = \max(2\cdot 10^5, 7 u^A) \le 7u$. Choose $\alpha := \frac{\varepsilon}{2} \in (0, \frac{1}{2})$, so $1 - \alpha > \frac{1}{2}$. Using $\sqrt{u} \ge \frac{60}{\varepsilon}$ gives $4\log u < 4\sqrt{u} \le \frac{\varepsilon}{15} u < \frac{\varepsilon}{12} u$; using $u^{\varepsilon/2} \ge \frac{48 B_{\varepsilon/2}}{\varepsilon}$ gives
  $$\frac{B_{\varepsilon/2}}{1 - \varepsilon/2} y^{1 - \varepsilon/2} \le 2 B_{\varepsilon/2} (7u)^{1 - \varepsilon/2} < 14 B_{\varepsilon/2} u^{1 - \varepsilon/2} \le \frac{14}{48}\varepsilon u < \frac{5}{12}\varepsilon u.$$
  Hence $4\log u + (\alpha - 1)u + \frac{B_\alpha}{1 - \alpha} y^{1 - \alpha} < \frac{1}{12}\varepsilon u + \bigl(\frac{\varepsilon}{2} - 1\bigr)u + \frac{5}{12}\varepsilon u = -(1 - \varepsilon)u$, so the second term is also $\le \frac{1}{2} X^{-c(A, \varepsilon)}$.

- *Case 2 ($A > 1$):* Here $c(A, \varepsilon) = \frac{1}{A} - \varepsilon > 0$ with $\varepsilon \in (0, 1/A)$, and $v := \log u$ satisfies $v \ge 13$, $v \ge \frac{81(A+1)}{A^2 \varepsilon^2}$, $v \ge \frac{7 C_A}{\varepsilon}$, and $u = e^v \ge \frac{900}{\varepsilon^2} + \frac{2A}{A-1}$. First, $(1 - c(A, \varepsilon))u > \bigl(1 - \frac{1}{A}\bigr)u \ge 2 > \log 6$, so $3 e^{-u} \le \frac{1}{2} X^{-c(A, \varepsilon)}$. Second, $7 u^A > 7u > 2\cdot 10^5$, so $y = 7 u^A$. Choose $\alpha := 1 - \frac{1}{A} + \frac{\varepsilon}{3} \in (1 - 1/A, 1)$. Then $B_\alpha < B_{1 - 1/A} = C_A$ and $1 - \alpha = \frac{1}{A} - \frac{\varepsilon}{3} > \frac{2}{3A}$. By the Taylor series $e^t > \frac{1}{2}t^2$ for $t = \frac{A\varepsilon}{3} v > 0$,
  $$e^{\frac{A\varepsilon}{3} v} > \frac{A^2 \varepsilon^2 v}{18} \cdot v \ge \frac{81(A + 1)}{18} \cdot \frac{7 C_A}{\varepsilon} > \frac{63 A C_A}{2\varepsilon}.$$
  Since $y^{1 - \alpha} = (7 u^A)^{\frac{1}{A} - \frac{\varepsilon}{3}} < 7 u e^{-\frac{A\varepsilon}{3} v}$, we obtain
  $$\frac{B_\alpha}{1 - \alpha} y^{1 - \alpha} < C_A \cdot \frac{3A}{2} \cdot 7 u \cdot \frac{2\varepsilon}{63 A C_A} = \frac{\varepsilon}{3} u.$$
  Meanwhile, $u > \frac{900}{\varepsilon^2}$ gives $\sqrt{u} > \frac{30}{\varepsilon}$, so $4\log u < 4\sqrt{u} < \frac{4\varepsilon}{30} u < \frac{\varepsilon}{3} u$. Summing exponents gives $4\log u + \bigl(-\frac{1}{A} + \frac{\varepsilon}{3}\bigr)u + \frac{\varepsilon}{3} u < -\bigl(\frac{1}{A} - \varepsilon\bigr)u$, so the second term is $\le \frac{1}{2} X^{-c(A, \varepsilon)}$ and $Q(X; K) \le X^{-c(A, \varepsilon)}$.

**(2)** Set $\varepsilon = \frac{1}{2\max(1, A)}$, so $c(A, \varepsilon) = \frac{1}{2\max(1, A)} = c(A)$. For $0 < A \le 1$, $\varepsilon = \frac{1}{2}$: since $(17/20)^4 = \frac{83521}{160000} > \frac{1}{2}$, we have $2^{-1/4} < \frac{17}{20}$, $B_{1/4} < \frac{20}{3}$, and $(96 B_{1/4})^4 < 640^4 < 1.68 \cdot 10^{11} < 2 \cdot 10^{11}$ (while $e^{13} < 3^{13} < 2\cdot 10^6$ and $\frac{3600}{(1/2)^2} = 14400$), so $X_0(A, 1/2) \le \exp(2\cdot 10^{11})$. For $A > 1$, substituting $\varepsilon = \frac{1}{2A}$ into $X_0(A, \varepsilon)$ and noting $324(A + 1) > 13$ gives $X_0(A)$ identically.

**(3)** For any pair $(p, E)$, if $\exp(E(\mathbb{F}_p)) \mid K$ (or $\#E(\mathbb{F}_p) \mid K$), then $\Pr_P[\operatorname{ord}(P) \mid K] = 1$. For any $\eta \in (0, 1]$, Markov's inequality applied to the random variable $Z(p, E) := \Pr_P[\operatorname{ord}(P) \mid K] \in [0, 1]$ under the distribution on $(p, E)$ in Models 2a/2b or 3a/3b gives $\Pr[Z(p, E) \ge \eta] \le \eta^{-1} \mathbb{E}[Z(p, E)] \le \eta^{-1} Q(X; K) \le \eta^{-1} X^{-c(A, \varepsilon)}$ by (1); taking $\eta = 1$ proves the first bullet. $\blacksquare$

=== LEMMA ===

### Proposition D1.7 (Finite-Threshold Counterexample and Optimality of $c(A) \le 1$)

**Statement.** Let $\mathcal{P}(X) := \{p \text{ prime} : X \le p \le 2X\}$, and let Models 1, 1', 2a, 2b, 3a, 3b and their hierarchical and flat averages be defined as in Lemma D1.1.
1. At $X = 5$ and $A = 7$, $s = (\log 5)^7 > 27$, and $K = \operatorname{lcm}(1, 2, \dots, 13) = 360360 < 2^{19}$ is computed by an addition chain of length $25 < s$; every prime $p \in [5, 10]$ ($p \in \{5, 7\}$) and every elliptic curve $E/\mathbb{F}_p$ satisfies $\#E(\mathbb{F}_p) \le 13$, hence $\#E(\mathbb{F}_p) \mid K$ and the succeeding fraction equals $1$ in all models.
2. For every real $X \ge 10^5$ and every $A > 0$, taking $K = 2$ (computed by the addition chain $1, 2$ of length $1 < (\log X)^A$, with $2 < 2^{(\log X)^A}$), every prime $p \in \mathcal{P}(X)$ satisfies $q_p \ge \frac{1}{40X}$ in Models 1, 1', 2a, 2b, 3a, 3b, and since $\mathcal{P}(X) \neq \emptyset$, all averages in Lemma D1.1(3) are at least $\frac{1}{40X}$. In particular, no exponent $c(A) > 1$ can hold for any $A > 0$.

**Proof.**
**(1)** Using $\log 5 = 2\sum_{k=0}^\infty \frac{(2/3)^{2k+1}}{2k+1} > 2\bigl(\frac{2}{3} + \frac{8}{81} + \frac{32}{1215} + \frac{128}{15309} + \frac{512}{177147}\bigr) > 1.605$, we have $(\log 5)^7 > (1.605)^7 > 27$. The integer $K = \operatorname{lcm}(1, \dots, 13) = 360 \times 1001 = 360360 < 2^{19}$ is computed in $25$ additions: $10$ steps $1, 2, 4, 8, 9, 18, 36, 45, 90, 180, 360$, followed by $9$ doublings $2^j \cdot 360$ ($1 \le j \le 9$), followed by $6$ additions summing $(512 + 256 + 128 + 64 + 32 + 8 + 1)\cdot 360 = 1001 \cdot 360$. The primes in $[5, 10]$ are $5$ and $7$; by Hasse's theorem (Silverman 2009, Theorem V.1.1, p. 138), $\#E(\mathbb{F}_p) \le 7 + 1 + \lfloor 2\sqrt{7} \rfloor = 12 \le 13$, so $1 \le \#E(\mathbb{F}_p) \le 13$ implies $\#E(\mathbb{F}_p) \mid K$ and $[K]P = O$ for all $P \in E(\mathbb{F}_p)$.

**(2)** Let $X \ge 10^5$ and $A > 0$. Since $e^2 < 9$, $\log X \ge \log(10^5) > 10 > 1$, so $(\log X)^A > 1$ and $K = 2 < 2^{(\log X)^A}$ has addition chain $a_0 = 1, a_1 = 2$ of length $1$. By Lemma D1.3(3) (or Rosser–Schoenfeld 1962, Corollary 1, p. 69), $\mathcal{P}(X) \neq \emptyset$. Fix any $p \in \mathcal{P}(X) \subseteq [X, 2X]$ ($p \ge 10^5$). Each pair $(a, x_0) \in \mathbb{F}_p^2$ defines $b := -x_0^3 - ax_0 \in \mathbb{F}_p$ so that $(x_0, 0)$ satisfies $y^2 = x^3 + ax + b$. In Model 1, all $p^2$ triples $(a, x_0, 0) \in \mathbb{F}_p^3$ succeed (either $4a^3 + 27b^2 = 0$ or $(x_0, 0) \in E_{a,b}(\mathbb{F}_p)[2] \setminus \{O\}$ has order $2 \mid K$), giving $q_p^{\text{Model 1}} \ge \frac{p^2}{p^3} = \frac{1}{p} \ge \frac{1}{2X} > \frac{1}{40X}$. For each $x_0 \in \mathbb{F}_p$, $4a^3 + 27(-x_0^3 - ax_0)^2 \in \mathbb{F}_p[a]$ has degree $3$, hence at most $3$ roots $a$; thus at least $p^2 - 3p$ triples $(a, b, (x_0, 0)) \in \mathcal{T}_p$ have order $2$. Using $|\mathcal{T}_p| \le p^3$, $|\mathcal{S}_p| = p(p-1)$, $N_{\mathrm{iso}}(p) \le 2p + 6$, $\#E(\mathbb{F}_p) \le 2p$ (Lemma D1.1(1)–(2)), and orbit size $\frac{p-1}{\#\operatorname{Aut}_{\mathbb{F}_p}(E)} \le \frac{p-1}{2}$:
- $q_p^{\text{Model 1'}} \ge \frac{p^2 - 3p}{p^3} = \frac{1 - 3/p}{p} > \frac{1}{40X}$;
- $q_p^{\text{2a}} \ge q_p^{\text{2b}} = \frac{1}{p(p-1)}\sum_{(a,b) \in \mathcal{S}_p} \frac{\#E_{a,b}(\mathbb{F}_p)[2] - 1}{\#E_{a,b}(\mathbb{F}_p) - 1} \ge \frac{p^2 - 3p}{p(p-1)\cdot 2p} > \frac{1}{40X}$;
- $q_p^{\text{3a}} \ge q_p^{\text{3b}} \ge \frac{\frac{2}{p-1}(p^2 - 3p)}{(2p + 6)(2p)} = \frac{p(p - 3)}{(p - 1)p(p + 3)} > \frac{1}{40X}$.

Since $\mathcal{P}(X) \neq \emptyset$ and every $p \in \mathcal{P}(X)$ satisfies $q_p \ge \frac{1}{40X}$, every positively weighted average over $p \in \mathcal{P}(X)$ is at least $\frac{1}{40X}$, precluding $\le X^{-c}$ as $X \to \infty$ for any $c > 1$. $\blacksquare$

=== LEMMA ===

### Lemma D2.0 (Elementary Prime Counting and Totient Inequalities)

**Statement.** Let $\pi(x) := \#\{p \le x : p \text{ prime}\}$ and let $\varphi$ denote Euler's totient function.
1. For every real $X \ge 21$, $\pi(2X) - \pi(X) > \frac{X}{3 \log X}$.
2. For every integer $d \ge 1$, $\frac{d}{\varphi(d)} \le \frac{\pi^2}{6}(1 + \log d) < 2(1 + \log d)$.

**Proof.**
**(1)** By J. B. Rosser and L. Schoenfeld (1962, "Approximate formulas for some functions of prime numbers", *Illinois J. Math.* **6**, 64–94, Corollary 1, p. 69), $\pi(x) > \frac{x}{\log x}$ for all $x \ge 17$ and $\pi(x) < 1.25506 \frac{x}{\log x}$ for all $x > 1$. For $X \ge 21$, we have $2X \ge 42 \ge 17$ and $\log X \ge \log 21 > 3.044$, while $\log 2 < 0.6932$, so $\log(2X) = \log X + \log 2 < \bigl(1 + \frac{0.6932}{3.044}\bigr)\log X < 1.2278\log X$. Therefore
$$\pi(2X) - \pi(X) > \frac{2X}{1.2278 \log X} - 1.25506 \frac{X}{\log X} > (1.628 - 1.25506)\frac{X}{\log X} > \frac{X}{3 \log X}.$$

**(2)** Using $\frac{1}{1 - \ell^{-1}} = \bigl(1 + \frac{1}{\ell}\bigr)\frac{1}{1 - \ell^{-2}}$ for each prime $\ell \mid d$,
$$\frac{d}{\varphi(d)} = \prod_{\ell \mid d} \left(1 + \frac{1}{\ell}\right) \prod_{\ell \mid d} \frac{1}{1 - \ell^{-2}} \le \left(\sum_{k=1}^d \frac{1}{k}\right) \zeta(2) \le \frac{\pi^2}{6}(1 + \log d) < 2(1 + \log d). \qquad \blacksquare$$

=== LEMMA ===

### Lemma D2.1 ($S$-Smooth Integer Count Uniform in $S$)

**Statement.** Let $S$ be any finite set of primes satisfying $\prod_{q \in S} q \le 2^s$ with $s \ge 1$, and let $\mathcal{S}(S)$ be the set of positive integers whose prime factors all lie in $S$ (with $1 \in \mathcal{S}(S)$). Let $B > 1$ and $\Upsilon \ge 1$ be real numbers. Then there exists a constant $C_1(B, \Upsilon) > 0$, depending only on $B$ and $\Upsilon$ (and independent of $S$ and $s$), such that for every real $Z \ge 3$ satisfying $s \le \Upsilon (\log Z)^B$,
$$\#\{m \in \mathcal{S}(S) : m \le Z\} \le Z^{1 - \frac{1}{B}} \exp\left(C_1(B, \Upsilon) \frac{\log Z}{\log \log(Z + 3)}\right).$$

**Proof.** If $S = \emptyset$, the left-hand side is $1 \le Z^{1 - 1/B}$. Assume $t := |S| \ge 1$, write $S = \{q_1 < \dots < q_t\}$, and let $p_1 < \dots < p_t$ be the first $t$ primes, so $p_i \le q_i$. By Rosser and Schoenfeld (1962, *Illinois J. Math.* **6**, Theorem 4, eq. (3.16), p. 70), $\vartheta(x) > 0.84 x$ for all $x \ge 101$. If $p_t \ge 101$, then $0.84 p_t < \vartheta(p_t) = \sum_{i=1}^t \log p_i \le \sum_{i=1}^t \log q_i \le s\log 2 < 0.70 s$, so $p_t < s$; if $p_t < 101$, then $p_t \le 97$. Thus $p_t \le y := \max(s, 97)$ in all cases. By unique factorization, $\prod_{i=1}^t q_i^{e_i} \mapsto \prod_{i=1}^t p_i^{e_i}$ is injective on $\mathcal{S}(S)$ and non-increasing, so $\#\{m \in \mathcal{S}(S) : m \le Z\} \le \Psi(Z, y) := \#\{n \le Z : p \mid n \implies p \le y\}$.

Set $\alpha := 1 - \frac{1}{B} \in (0, 1)$ and $B_\alpha := (1 - 2^{-\alpha})^{-1}$. By Rankin's inequality,
$$\Psi(Z, y) \le \sum_{p \mid n \implies p \le y} \left(\frac{Z}{n}\right)^\alpha = Z^\alpha \prod_{p \le y}(1 - p^{-\alpha})^{-1} \le Z^\alpha \exp\left(B_\alpha \sum_{p \le y} p^{-\alpha}\right).$$
Using $\pi(u) < \frac{2u}{\log u}$ for all $u \ge 2$ (Rosser and Schoenfeld 1962, Corollary 1, p. 69) and partial summation on $[2, y]$ ($y \ge 97$):
$$\sum_{p \le y} p^{-\alpha} = \pi(y) y^{-\alpha} + \alpha \int_2^y \pi(u) u^{-\alpha - 1}\,du \le \frac{2 y^{1/B}}{\log y} + \frac{2\alpha}{\log 2}\int_2^{\sqrt{y}} u^{-\alpha}\,du + \frac{4\alpha}{\log y}\int_{\sqrt{y}}^y u^{-\alpha}\,du \le \frac{(2 + 4B)y^{1/B}}{\log y} + \frac{2B y^{1/(2B)}}{\log 2}.$$
Since $\frac{1}{2B}\log y \le y^{1/(2B)}$ (as $x \le e^x$ for $x = \frac{1}{2B}\log y$), $y^{1/(2B)} \le 2B \frac{y^{1/B}}{\log y}$, so $\sum_{p \le y} p^{-\alpha} \le K_B \frac{y^{1/B}}{\log y}$ with $K_B := 2 + 4B + \frac{4B^2}{\log 2}$.

For $Z \ge 3 > e$, we have $\log Z > 1$ and $\log\log Z > 0$. Putting $M := \max(\Upsilon, 97, e^B)$, we have $97 \le y \le M(\log Z)^B$. On $(1, \infty)$, $u \mapsto \frac{u^{1/B}}{\log u}$ decreases on $(1, e^B]$ and increases on $[e^B, \infty)$, so its maximum on $[97, M(\log Z)^B]$ is attained at an endpoint:
- At $u = M(\log Z)^B$: since $B > 1$, $\log\log Z > 0$, and $\log M \ge \log 97 > 4$ (as $e^4 < 81 < 97$), $\log u = B\log\log Z + \log M > \log\log Z + 4 = \log(e^4 \log Z) > \log(\log Z + 2) > \log\log(Z + 3)$ (since $Z + 3 \le 2Z < e^2 Z$), giving $\frac{u^{1/B}}{\log u} \le M^{1/B}\frac{\log Z}{\log\log(Z + 3)}$.
- At $u = 97$: $\frac{97^{1/B}}{\log 97} < 97$, while $Z + 3 \le 2Z \implies \log(Z + 3) \le \log 2 + \log Z < 1 + \log Z < e^{\log Z} \implies 0 < \log\log(Z + 3) < \log Z$, so $\frac{\log Z}{\log\log(Z + 3)} > 1$ and $\frac{97^{1/B}}{\log 97} < 97 \frac{\log Z}{\log\log(Z + 3)}$.

Taking $C_1(B, \Upsilon) := B_\alpha K_B \max(97, M^{1/B})$ yields the stated bound. $\blacksquare$

=== LEMMA ===

### Lemma D2.2 (Large Prime Divisors and Greedy Factor Extraction)

**Statement.**
1. Let $K$ be an integer with $1 \le K \le 2^s$ ($s \ge 1$) and $S = \{q \text{ prime} : q \mid K\}$. For every real $Y > 1$, $\#\{q \in S : q > Y\} \le \frac{s \log 2}{\log Y}$.
2. Let $Y \ge 1$ be real, and let $M > Y^2$ be a positive integer all of whose prime factors satisfy $q \le Y$. Then there exists a divisor $d \mid M$ such that $Y < d \le Y^2$.

**Proof.**
**(1)** If $q_1, \dots, q_m \in S$ are distinct primes exceeding $Y$, then $Y^m < \prod_{i=1}^m q_i \le K \le 2^s$; taking logarithms gives $m < \frac{s\log 2}{\log Y}$.

**(2)** Factor $M = r_1 r_2 \cdots r_k$ into primes $r_i \le Y$, and put $P_j := \prod_{i=1}^j r_i$ for $0 \le j \le k$. Since $P_0 = 1 \le Y$ and $P_k = M > Y^2 \ge Y$, let $j \in \{1, \dots, k\}$ be minimal with $P_j > Y$. Then $P_{j-1} \le Y$ and $r_j \le Y$, so $d := P_j = P_{j-1} r_j$ divides $M$ and satisfies $Y < d \le Y^2$. $\blacksquare$

=== LEMMA ===

### Lemma D2.3 (Unconditional Hasse-Interval and Brun–Titchmarsh Divisibility Bound)

**Statement.** Let $E/\mathbb{Q}$ be any elliptic curve of conductor $N_E \ge 1$, and let $X \ge 16$ be real. For every prime $p \in [X, 2X]$ with $p \nmid N_E$, we have $\frac{1}{2}X < \#E(\mathbb{F}_p) < 3X$. Moreover:
1. For every integer $n \ge 1$, $\#\{p \in [X, 2X] : p \nmid N_E,\ \#E(\mathbb{F}_p) = n\} \le \frac{28 X^{1/2}}{\log X}$.
2. For every integer $d \ge 1$, $\#\{p \in [X, 2X] : p \nmid N_E,\ d \mid \#E(\mathbb{F}_p)\} \le \frac{84 X^{3/2}}{d \log X}$.

The same bounds hold verbatim with $\#E(\mathbb{F}_p)$ replaced by $\#E'_p(\mathbb{F}_p) = 2p + 2 - \#E(\mathbb{F}_p)$, where $E'_p/\mathbb{F}_p$ is the quadratic twist of $E_{\mathbb{F}_p}$ over $\mathbb{F}_p$ ($p \nmid 2 N_E$).

**Proof.** Let $E_0/\mathbb{F}_p$ denote either $E_{\mathbb{F}_p}$ ($p \nmid N_E$) or $E'_p$ ($p \nmid 2N_E$). By Hasse's theorem (H. Hasse, 1936, *J. Reine Angew. Math.* **175**; J. H. Silverman, 2009, *The Arithmetic of Elliptic Curves*, 2nd ed., Springer, Theorem V.1.1, p. 138), $\#E_0(\mathbb{F}_p) = p + 1 - t_p$ with $|t_p| \le 2\sqrt{p} \le 2\sqrt{2X}$. For $X \ge 16$ and $p \in [X, 2X]$,
$$\frac{1}{2}X < \frac{9}{16}X \le (\sqrt{X} - 1)^2 \le \#E_0(\mathbb{F}_p) \le (\sqrt{2X} + 1)^2 < 3X.$$

**(1)** If $\#E_0(\mathbb{F}_p) = n$, then $|p - (n - 1)| = |t_p| \le 2\sqrt{2X}$, so $p \in (\tilde{x}, \tilde{x} + y]$ where $\tilde{x} := \max(X - 1,\, n - 2 - 2\sqrt{2X}) \ge 15 > 1$ and $y := 4\sqrt{2X} + 2 > 24 > 1$. By the Brun–Titchmarsh theorem of H. L. Montgomery and R. C. Vaughan (1973, "The large sieve", *Mathematika* **20**, 119–134, Theorem 2, p. 125), $\pi(\tilde{x} + y) - \pi(\tilde{x}) < \frac{2y}{\log y}$. Since $\log y > \log(X^{1/2}) = \frac{1}{2}\log X$ and $4\sqrt{2X} + 2 \le (4\sqrt{2} + \frac{1}{2})X^{1/2} < 7 X^{1/2}$ for $X \ge 16$, there are at most $\frac{4(7 X^{1/2})}{\log X} = \frac{28 X^{1/2}}{\log X}$ such primes $p$.

**(2)** If $d \mid \#E_0(\mathbb{F}_p)$, then $\#E_0(\mathbb{F}_p) = k d$ for an integer $1 \le k \le \lfloor 3X/d \rfloor \le \frac{3X}{d}$ (in particular, none if $d \ge 3X$). Summing (1) over $1 \le k \le \lfloor 3X/d \rfloor$ yields at most $\frac{3X}{d}\cdot\frac{28 X^{1/2}}{\log X} = \frac{84 X^{3/2}}{d\log X}$ primes. $\blacksquare$

=== LEMMA ===

### Lemma D2.4 (Group Structure Decomposition of $E_0(\mathbb{F}_p)[K]$)

**Statement.** Let $E_0/\mathbb{F}_p$ be any elliptic curve over a prime field $\mathbb{F}_p$, and let $K \ge 1$ be an integer with prime divisor set $S = \{q \text{ prime} : q \mid K\}$. Then $E_0(\mathbb{F}_p) \cong \mathbb{Z}/d_1\mathbb{Z} \times \mathbb{Z}/d_2\mathbb{Z}$ for unique positive integers $d_1 \mid d_2$ satisfying $d_1 d_2 = \#E_0(\mathbb{F}_p)$ and $d_1 \mid (p - 1)$. Setting $m_1 := \gcd(d_1, K)$ and $m_2 := \gcd(d_2, K)$, we have:
1. $\#E_0(\mathbb{F}_p)[K] = m_1 m_2$, and all prime factors of $m_1$ and $m_2$ lie in $S$;
2. $m_1 \mid (p - 1)$;
3. $m_2 \mid \#E_0(\mathbb{F}_p)$, and for every divisor $d \mid m_2$, $E_0(\mathbb{F}_p)$ contains a point of exact order $d$.

**Proof.** By J. H. Silverman (2009, *The Arithmetic of Elliptic Curves*, 2nd ed., Springer, Corollary III.6.4, p. 86), $E_0(\overline{\mathbb{F}_p})[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$ when $p \nmid n$, while $E_0(\overline{\mathbb{F}_p})[p^e] \cong \mathbb{Z}/p^e\mathbb{Z}$ or $\{O\}$. Thus $E_0(\mathbb{F}_p)$ is a finite abelian group of rank at most $2$, giving $E_0(\mathbb{F}_p) \cong \mathbb{Z}/d_1\mathbb{Z} \times \mathbb{Z}/d_2\mathbb{Z}$ for unique $d_1 \mid d_2$ with $d_1 d_2 = \#E_0(\mathbb{F}_p)$. Since $E_0(\overline{\mathbb{F}_p})[p]$ has rank at most $1$, $p \nmid d_1$, so $E_0(\mathbb{F}_p)[d_1] \cong (\mathbb{Z}/d_1\mathbb{Z})^2 = E_0(\overline{\mathbb{F}_p})[d_1]$. By the Galois equivariance and nondegeneracy of the Weil pairing (Silverman 2009, Corollary III.8.1.1, p. 96), $\boldsymbol{\mu}_{d_1}(\overline{\mathbb{F}_p}) \subseteq \mathbb{F}_p^\times$, so $d_1 \mid (p - 1)$.

In $\mathbb{Z}/d_1\mathbb{Z} \times \mathbb{Z}/d_2\mathbb{Z}$, the kernel of multiplication by $K$ is isomorphic to $\mathbb{Z}/m_1\mathbb{Z} \times \mathbb{Z}/m_2\mathbb{Z}$, yielding (1) and $m_1 \mid d_1 \mid (p - 1)$, which is (2). Finally, $m_2 \mid d_2 \mid \#E_0(\mathbb{F}_p)$, and the cyclic factor $\mathbb{Z}/d_2\mathbb{Z} \subseteq E_0(\mathbb{F}_p)$ contains an element of exact order $d$ for every $d \mid m_2$, proving (3). $\blacksquare$

=== LEMMA ===

### Lemma D2.5 (GRH Point-Stabilizer Bounds for $E(\mathbb{F}_p)$ and Quadratic Twists $E'_p(\mathbb{F}_p)$ Without Artin's Conjecture)

**Statement.** Let $E/\mathbb{Q}$ be a non-CM elliptic curve of conductor $N_E \ge 1$, and let $I_E := [\operatorname{GL}_2(\widehat{\mathbb{Z}}) : \rho_E(\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q}))] < \infty$ (finite by Serre's Open Image Theorem, J.-P. Serre, 1972, *Invent. Math.* **15**, 259–331, Théorème 3, p. 299). Assume the Generalized Riemann Hypothesis (GRH) for the Dedekind zeta functions $\zeta_F(s)$ of all finite extensions $F/\mathbb{Q}$ contained in the torsion fields $\mathbb{Q}(E[d])$ ($d \ge 2$). Then there exists an absolute constant $C_0 > 0$ such that:
1. For every integer $d \ge 2$ and every real $X > \max(d, N_E, 3)$,
   $$\#\left\{p \in [X, 2X] : E(\mathbb{F}_p) \text{ contains a point of exact order } d\right\} \le \frac{I_E}{\varphi(d)} \frac{X}{\log X} + C_0 \frac{d^2}{\varphi(d)} X^{1/2} \log(d N_E X).$$
2. Fix an integral Weierstrass model $E : y^2 = x^3 + ax + b$ ($a, b \in \mathbb{Z}$, $\Delta_E = -16(4a^3 + 27b^2) \neq 0$), and for each prime $p \nmid \Delta_E$ let $E'_p/\mathbb{F}_p$ be the non-trivial quadratic twist of $E_{\mathbb{F}_p}$ over $\mathbb{F}_p$. Then for every integer $d \ge 4$ and every real $X > \max(d, |\Delta_E|, N_E, 3)$,
   $$\#\left\{p \in [X, 2X] : E'_p(\mathbb{F}_p) \text{ contains a point of exact order } d\right\} \le \frac{2 I_E}{\varphi(d)} \frac{X}{\log X} + C_0 \frac{d^2}{\varphi(d)} X^{1/2} \log(d N_E X).$$

**Proof.**
**(1)** Fix $d \ge 2$, set $L := \mathbb{Q}(E[d])$ and $G_d := \operatorname{Gal}(L/\mathbb{Q}) \subseteq \operatorname{GL}_2(\mathbb{Z}/d\mathbb{Z})$. Since the reduction map $\pi_d : \operatorname{GL}_2(\widehat{\mathbb{Z}}) \to \operatorname{GL}_2(\mathbb{Z}/d\mathbb{Z})$ is surjective (lifting mod-$\ell^e$ matrices with invertible determinant to $M_2(\mathbb{Z}_\ell)$ preserves $\det \not\equiv 0 \pmod \ell$), $[\operatorname{GL}_2(\mathbb{Z}/d\mathbb{Z}) : G_d] \le I_E$ and $n_L := [L : \mathbb{Q}] = |G_d| < d^4$. Let $X_d \subset E[d](\overline{\mathbb{Q}}) \cong (\mathbb{Z}/d\mathbb{Z})^2$ be the set of elements of exact order $d$. By the Chinese Remainder Theorem, $|X_d| = d^2 \prod_{\ell \mid d}(1 - \ell^{-2}) < d^2$, and $\operatorname{GL}_2(\mathbb{Z}/d\mathbb{Z})$ acts transitively on $X_d$ (for $(u, v) \in (\mathbb{Z}/\ell^e\mathbb{Z})^2 \setminus \ell(\mathbb{Z}/\ell^e\mathbb{Z})^2$, either $\begin{pmatrix} u & 0 \\ v & 1 \end{pmatrix}$ or $\begin{pmatrix} u & 1 \\ v & 0 \end{pmatrix}$ lies in $\operatorname{GL}_2(\mathbb{Z}/\ell^e\mathbb{Z})$ and maps $\binom{1}{0}$ to $\binom{u}{v}$). Thus $X_d$ splits into $\kappa \le I_E$ orbits $\mathcal{O}_1, \dots, \mathcal{O}_\kappa$ under $G_d$. Choosing $Q_j \in \mathcal{O}_j$ with stabilizer $H_j := \operatorname{Stab}_{G_d}(Q_j)$ and fixed field $F_j := L^{H_j} \subseteq L$, we have $n_{F_j} := [F_j : \mathbb{Q}] = |\mathcal{O}_j|$ and $\sum_{j=1}^\kappa n_{F_j} = |X_d| < d^2$.

Let $p \in [X, 2X]$ be a prime such that $E(\mathbb{F}_p)$ has a point $\bar{P}_0$ of exact order $d$. Since $X > \max(d, N_E)$, $p \nmid d N_E$. By the Néron–Ogg–Shafarevich criterion (J.-P. Serre and J. Tate, 1968, *Ann. of Math.* (2) **88**, 492–517, Theorem 1, p. 493; Silverman 2009, Theorem VII.7.1, p. 201), $L/\mathbb{Q}$ is unramified outside primes dividing $d N_E$, hence unramified at $p$. Fix a prime $\mathfrak{P} \mid p$ of $\mathcal{O}_L$ with Frobenius $\sigma := \operatorname{Frob}_{\mathfrak{P}/p} \in G_d$. Reduction modulo $\mathfrak{P}$ is injective on $E[d](\overline{\mathbb{Q}})$ (Silverman 2009, Proposition VII.3.1, p. 192), hence a $\sigma$-equivariant isomorphism $E[d](\overline{\mathbb{Q}}) \xrightarrow{\sim} E[d](\overline{\mathbb{F}_p})$ carrying $\sigma$ to $\operatorname{Frob}_p$. Since $\operatorname{Frob}_p$ fixes all $\varphi(d)$ generators $[u]\bar{P}_0$ ($u \in (\mathbb{Z}/d\mathbb{Z})^\times$), $\sigma$ fixes at least $\varphi(d)$ elements of $X_d$. Primes $\mathfrak{p}$ of $\mathcal{O}_{F_j}$ above $p$ correspond bijectively to $\langle \sigma \rangle$-orbits on $G_d / H_j \cong \mathcal{O}_j$, with residue degree $f(\mathfrak{p}/p)$ equal to the $\langle \sigma \rangle$-orbit length; hence $N_{F_j/\mathbb{Q}}(\mathfrak{p}) = p$ iff the corresponding point of $\mathcal{O}_j$ is fixed by $\sigma$, giving
$$\sum_{j=1}^\kappa \#\left\{\mathfrak{p} \subset \mathcal{O}_{F_j} : N_{F_j/\mathbb{Q}}(\mathfrak{p}) = p\right\} \ge \varphi(d).$$

By the tower discriminant formula $|d_L| \ge |d_{F_j}|^{n_L / n_{F_j}}$ (J. Neukirch, 1999, *Algebraic Number Theory*, Springer, Corollary III.2.10, p. 202) and Hensel's discriminant bound for Galois extensions unramified outside $d N_E$ (J.-P. Serre, 1981, "Quelques applications du théorème de densité de Chebotarev", *Publ. Math. IHÉS* **54**, 123–201, Proposition 4, p. 129: $\frac{\log|d_L|}{n_L} \le \sum_{\ell \mid d N_E} \log \ell + \log n_L$), using $n_L < d^4$ yields
$$\log|d_{F_j}| \le n_{F_j}\frac{\log|d_L|}{n_L} \le n_{F_j}\bigl(\log(d N_E) + 4\log d\bigr) \le 5 n_{F_j}\log(d N_E).$$
Applying the effective Prime Ideal Theorem under GRH for $\zeta_{F_j}(s)$ — namely J. C. Lagarias and A. M. Odlyzko (1977, "Effective versions of the Chebotarev density theorem", in *Algebraic Number Fields*, ed. A. Fröhlich, Academic Press, pp. 409–464, Theorem 1.1, p. 413, applied to the trivial Galois extension $F_j/F_j$; see also Serre 1981, Théorème 4, p. 133) — there is an absolute constant $c_1 > 0$ such that $|\pi_{F_j}(x) - \operatorname{Li}(x)| \le c_1 x^{1/2}(\log|d_{F_j}| + n_{F_j}\log x)$ for all $x \ge 2$. Since $\operatorname{Li}(2X) - \operatorname{Li}(X) = \int_X^{2X} \frac{dt}{\log t} \le \frac{X}{\log X}$ and at most $n_{F_j} \le n_{F_j} X^{1/2}$ primes of $\mathcal{O}_{F_j}$ have norm equal to $X$,
$$\#\{\mathfrak{p} \subset \mathcal{O}_{F_j} : N_{F_j/\mathbb{Q}}(\mathfrak{p}) = p \in [X, 2X]\} \le \frac{X}{\log X} + C' n_{F_j} X^{1/2}\log(d N_E X)$$
for an absolute constant $C' > 0$. Summing over $1 \le j \le \kappa \le I_E$ (with $\sum_{j=1}^\kappa n_{F_j} < d^2$) and dividing by $\varphi(d)$ proves (1) with $C_0 := C'$.

**(2)** Fix $d \ge 4$ and $X > \max(d, |\Delta_E|, N_E, 3)$. Every prime $p \in [X, 2X]$ satisfies $p > |\Delta_E| \ge 16$, so $p \nmid 2 d \Delta_E N_E$. Writing $E'_p : c_p y^2 = x^3 + ax + b$ with $c_p \in \mathbb{F}_p^\times \setminus (\mathbb{F}_p^\times)^2$, the $\mathbb{F}_{p^2}$-isomorphism $(x, y) \mapsto (x, \sqrt{c_p} y) : E'_p \xrightarrow{\sim} E_{\mathbb{F}_p}$ identifies $E'_p(\mathbb{F}_p)$ with $\{\bar{Q} \in E(\overline{\mathbb{F}_p}) : \operatorname{Frob}_p(\bar{Q}) = -\bar{Q}\}$. Consider $Y_d := X_d / \{\pm 1\}$. Because $d \ge 4$, $Q \neq -Q$ for all $Q \in X_d$, so $|Y_d| = \frac{1}{2}|X_d| < \frac{1}{2} d^2$. Since $-I_2$ is central in $\operatorname{GL}_2(\mathbb{Z}/d\mathbb{Z})$, $\operatorname{GL}_2(\mathbb{Z}/d\mathbb{Z})$ acts transitively on $Y_d$, and $G_d$ partitions $Y_d$ into $\tilde{\kappa} \le I_E$ orbits $\widetilde{\mathcal{O}}_j$ with point-pair stabilizer fields $\widetilde{F}_j \subseteq \mathbb{Q}(E[d])$ satisfying $\sum_{j=1}^{\tilde{\kappa}} [\widetilde{F}_j : \mathbb{Q}] = |Y_d| < \frac{1}{2}d^2$. If $E'_p(\mathbb{F}_p)$ has a point $\bar{P}_0$ of exact order $d$, then $\operatorname{Frob}_p([u]\bar{P}_0) = -[u]\bar{P}_0$ for all $u \in (\mathbb{Z}/d\mathbb{Z})^\times$, so $\sigma = \operatorname{Frob}_{\mathfrak{P}/p}$ fixes the $\frac{\varphi(d)}{2}$ distinct pairs $\{\pm [u]\bar{P}_0\}$ in $Y_d$ (as $d \ge 4 \implies -1 \not\equiv 1 \pmod d$). By the same degree-$1$ prime correspondence and GRH bound on $\widetilde{F}_j$,
$$\frac{\varphi(d)}{2}\#\left\{p \in [X, 2X] : E'_p(\mathbb{F}_p) \text{ contains a point of exact order } d\right\} \le I_E \frac{X}{\log X} + \frac{1}{2} C_0 d^2 X^{1/2}\log(d N_E X).$$
Dividing by $\frac{\varphi(d)}{2}$ gives (2). $\blacksquare$

=== LEMMA ===

### Theorem D2.1 (Unconditional Torsion Barrier on Fixed Elliptic Curves over $\mathbb{Q}$ for $0 < A < 2$)

**Statement.** Let $E/\mathbb{Q}$ be any elliptic curve (CM or non-CM) of conductor $N_E \ge 1$, and let $0 < A < 2$. Set $\tilde{A} := \max(A, \frac{5}{4})$ and $c_{\mathrm{uncond}}(A) := \frac{2 - \tilde{A}}{5 \tilde{A}} > 0$. Then there exists $X_0(E, A) \ge 21$ such that for all $X \ge X_0(E, A)$ and every integer $1 \le K \le 2^{(\log X)^A}$, every prime $p \in [X, 2X]$ is of good reduction for $E$ and
$$\frac{1}{\pi(2X) - \pi(X)} \sum_{X \le p \le 2X} \Pr_{P \in E(\mathbb{F}_p)}[\operatorname{ord}_p(P) \mid K] \le X^{-c_{\mathrm{uncond}}(A)},$$
where the same bound holds when $P$ is sampled uniformly from $E(\mathbb{F}_p) \setminus \{O\}$.

**Proof.** Take $X \ge \max(21, N_E + 1)$, so every prime $p \in [X, 2X]$ satisfies $p \nmid N_E$ (good reduction) and $p \ge 23$. Let $s := (\log X)^A \ge 1$, $S := \{q \text{ prime} : q \mid K\}$ (so $\prod_{q \in S} q \le K \le 2^s$), $m(p) := \#E(\mathbb{F}_p)[K]$, and $\varpi_E(p; K) := \frac{m(p)}{\#E(\mathbb{F}_p)}$. By Lemma D2.3, $\frac{1}{2}X < \#E(\mathbb{F}_p) < 3X$ (in particular $\#E(\mathbb{F}_p) \ge 2$, so $\frac{m(p)-1}{\#E(\mathbb{F}_p)-1} \le \varpi_E(p; K)$). Set $\delta := \frac{2 - \tilde{A}}{4\tilde{A}} > 0$ (since $\frac{5}{4} \le \tilde{A} < 2$, note $0 < \delta \le \frac{3}{20}$).

- *Case 1 ($m(p) \le X^{1 - \delta}$):* Here $\varpi_E(p; K) < \frac{X^{1 - \delta}}{X/2} = 2 X^{-\delta}$. By Lemma D2.0(1), $\pi(2X) - \pi(X) > \frac{X}{3\log X} > 2$, so $[X, 2X]$ contains at most $\pi(2X) - \pi(X) + 1 \le \frac{3}{2}(\pi(2X) - \pi(X))$ primes, contributing at most $3 X^{-\delta}$ to the normalized sum.
- *Case 2 ($m(p) > X^{1 - \delta}$):* By Lemma D2.4(1), $m(p) \in \mathcal{S}(S)$ and $m(p) \mid \#E(\mathbb{F}_p) < 3X$. Hence $\#E(\mathbb{F}_p) = k \cdot m(p)$ where $m := m(p) \in \mathcal{S}(S) \cap [1, 3X]$ and $1 \le k < \frac{3X}{X^{1-\delta}} = 3 X^\delta$. Since $s = (\log X)^A \le (\log(3X))^{\tilde{A}}$ and $\tilde{A} > 1$, Lemma D2.1 (with $Z = 3X$, $B = \tilde{A}$, $\Upsilon = 1$) bounds the number of such $m$ by $(3X)^{1 - 1/\tilde{A}} \exp\bigl(C_1(\tilde{A}, 1)\frac{\log(3X)}{\log\log(3X + 3)}\bigr)$, so there are at most $3^{2 - 1/\tilde{A}} X^{1 + \delta - 1/\tilde{A}} \exp(\dots)$ possible values of $n = k m$. For each $n$, Lemma D2.3(1) gives at most $\frac{28 X^{1/2}}{\log X}$ primes $p \in [X, 2X]$ with $\#E(\mathbb{F}_p) = n$. Dividing by $\pi(2X) - \pi(X) > \frac{X}{3\log X}$ (Lemma D2.0(1)) and using $\frac{1}{2} + \delta - \frac{1}{\tilde{A}} = -\delta$ and $3^{2 - 1/\tilde{A}} < 9$, Case 2 contributes at most
  $$756 X^{-\delta} \exp\left(C_1(\tilde{A}, 1)\frac{\log(3X)}{\log\log(3X + 3)}\right).$$

Since $\delta = \frac{2 - \tilde{A}}{4\tilde{A}} > \frac{2 - \tilde{A}}{5\tilde{A}} = c_{\mathrm{uncond}}(A)$ and $\exp\bigl(C_1(\tilde{A}, 1)\frac{\log(3X)}{\log\log(3X + 3)}\bigr) = X^{o(1)}$, the sum of Cases 1 and 2 is at most $X^{-c_{\mathrm{uncond}}(A)}$ for all $X \ge X_0(E, A)$ sufficiently large. $\blacksquare$

=== LEMMA ===

### Theorem D2.2 (Conditional GRH Torsion Barrier on Fixed Non-CM Elliptic Curves over $\mathbb{Q}$ for All $A > 0$, Including Kummer-Line SLPs)

**Statement.** Let $E/\mathbb{Q}$ be a fixed non-CM elliptic curve of conductor $N_E \ge 1$, given by $y^2 = x^3 + ax + b$ ($a, b \in \mathbb{Z}$, $\Delta_E = -16(4a^3 + 27b^2) \neq 0$). Assume the Generalized Riemann Hypothesis (GRH) for the Dedekind zeta functions of all finite subextensions of $\mathbb{Q}(E[d])$ ($d \ge 2$). For every fixed $A > 0$, set $c(A) := \frac{1}{11 \max(A, 2)} > 0$. Then there exists $X_0'(E, A) \ge 21$ such that for all $X \ge X_0'(E, A)$ and every integer $1 \le K \le 2^{(\log X)^A}$:
1. $\displaystyle \frac{1}{\pi(2X) - \pi(X)} \sum_{X \le p \le 2X} \Pr_{P \in E(\mathbb{F}_p)}[\operatorname{ord}_p(P) \mid K] \le X^{-c(A)}$ (and likewise for $P \in E(\mathbb{F}_p) \setminus \{O\}$ uniform);
2. $\displaystyle \frac{\#\{p \in [X, 2X] : \#E(\mathbb{F}_p) \mid K\}}{\pi(2X) - \pi(X)} \le \frac{\#\{p \in [X, 2X] : \exp(E(\mathbb{F}_p)) \mid K\}}{\pi(2X) - \pi(X)} \le X^{-c(A)}$, and for any $C \ge 1$, $\frac{\#\{p \in [X, 2X] : \Pr_{P \in E(\mathbb{F}_p)}[\operatorname{ord}_p(P) \mid K] \ge 1/C\}}{\pi(2X) - \pi(X)} \le C X^{-c(A)}$;
3. For $x$-only multiplication $[K]_x$ on the Kummer line $E/\{\pm 1\}$, $\displaystyle \frac{1}{\pi(2X) - \pi(X)} \sum_{X \le p \le 2X} \Pr_{x_0 \in \mathbb{F}_p}[[K]_x(x_0) = O \pmod p] \le X^{-c(A)}$.

**Proof.** Assume $X > \max(2^{20}, |\Delta_E|, N_E)$, so every prime $p \in [X, 2X]$ satisfies $p \nmid 2 \Delta_E N_E$ and $s := (\log X)^A > 1$. Set $\tilde{A} := \max(A, 2) \ge 2$, $\eta := \frac{1}{10\tilde{A}} \in (0, \frac{1}{20}]$, and $S := \{q \text{ prime} : q \mid K\}$. For each prime $p \in [X, 2X]$, let $E_0/\mathbb{F}_p$ be either $E_{\mathbb{F}_p}$ or its non-trivial quadratic twist $E'_p/\mathbb{F}_p$. By Lemma D2.3, $\frac{1}{2}X < \#E_0(\mathbb{F}_p) < 3X$. By Lemma D2.4, $m_{E_0}(p) := \#E_0(\mathbb{F}_p)[K] = m_1(p) m_2(p)$ with $m_1(p), m_2(p) \in \mathcal{S}(S)$, $m_1(p) \mid (p - 1)$, $m_2(p) \mid \#E_0(\mathbb{F}_p)$, and $E_0(\mathbb{F}_p)$ containing a point of exact order $d$ for every $d \mid m_2(p)$.

First note a dyadic sum bound: covering $(X^{1/10}, 2X]$ by $J \le 2\log X$ intervals $(Z_{j-1}, Z_j]$ with $Z_j = 2^j X^{1/10}$ ($s \le (\log X)^{\tilde{A}} \le 10^{\tilde{A}}(\log Z_j)^{\tilde{A}}$), Lemma D2.1 ($B = \tilde{A}$, $\Upsilon = 10^{\tilde{A}}$) gives
$$\sum_{\substack{d \in \mathcal{S}(S) \\ X^{1/10} < d \le 2X}} \frac{1}{d} \le \sum_{j=1}^J \frac{2}{Z_j} Z_j^{1 - \frac{1}{\tilde{A}}} \exp\left(C_1(\tilde{A}, 10^{\tilde{A}})\frac{\log(4X)}{\log\log(4X + 3)}\right) \ll_{\tilde{A}} X^{-\eta}(\log X)\exp\left(C_2(\tilde{A})\frac{\log X}{\log\log X}\right).$$

We partition primes $p \in [X, 2X]$:
- *Non-exceptional ($m_{E_0}(p) \le X^{1 - \eta}$):* Here $\frac{m_{E_0}(p)}{\#E_0(\mathbb{F}_p)} < 2 X^{-\eta}$, contributing $\le 3 X^{-\eta}$ to the normalized sum.
- *Class $\mathcal{E}_1$ ($m_1(p) > X^{1/10}$):* Since $m_1(p) \mid (p - 1)$, Montgomery–Vaughan's Brun–Titchmarsh theorem (1973, *Mathematika* **20**, Theorem 2, p. 125) gives $\#\{p \in [X, 2X] : m_1 \mid (p - 1)\} \le \frac{8X}{\varphi(m_1)\log X} \le \frac{16(1 + \log X)X}{m_1 \log X}$ for $X^{1/10} < m_1 \le X^{1/2}$ (using Lemma D2.0(2)), while trivially $\#\{p \in [X, 2X] : m_1 \mid (p - 1)\} \le \frac{X}{m_1} + 1 \le \frac{3X}{m_1}$ for $X^{1/2} < m_1 \le 2X$. Summing over $m_1 \in \mathcal{S}(S) \cap (X^{1/10}, 2X]$ via the dyadic bound gives $|\mathcal{E}_1| \ll_{\tilde{A}} X^{1 - \eta}(\log X)\exp\bigl(C_2(\tilde{A})\frac{\log X}{\log\log X}\bigr)$.
- *Remaining exceptional ($m_{E_0}(p) > X^{1 - \eta}$ and $m_1(p) \le X^{1/10}$):* Then $m_2(p) > X^{\frac{9}{10} - \eta} \ge X^{17/20}$. Factor $m_2(p) = M_{\le} M_{>}$ into primes $\le X^{2/5}$ and primes $> X^{2/5}$.
  - *Class $\mathcal{E}_2$ ($\Omega(M_{>}) \ge 2$, or $\Omega(M_{>}) = 1$ with $M_{>} > X^{3/5}$):* Then $\#E_0(\mathbb{F}_p)$ is divisible by some $d > X^{3/5}$ in $\{q_1 q_2 : q_1, q_2 \in S_{> X^{2/5}}\} \cup S_{> X^{3/5}}$, a set of size $\le 6(\log X)^{2\tilde{A}}$ by Lemma D2.2(1). Lemma D2.3(2) gives $|\mathcal{E}_2| \le 6(\log X)^{2\tilde{A}} \cdot \frac{84 X^{3/2}}{X^{3/5}\log X} \ll X^{9/10}(\log X)^{2\tilde{A} - 1}$.
  - *Class $\mathcal{E}_3$ ($\Omega(M_{>}) \le 1$, $M_{>} \le X^{3/5}$, and $M_{\le}$ has a prime factor $q \in S \cap (X^{1/10}, X^{2/5}]$):* Here $q > X^{1/10} > 4$ and $E_0(\mathbb{F}_p)$ has a point of exact order $q$. By Lemma D2.2(1), there are $\le 8(\log X)^{\tilde{A}}$ such primes $q$; summing Lemma D2.5 over them gives $|\mathcal{E}_3| \ll_E X^{9/10}(\log X)^{\tilde{A} + 1}$.
  - *Class $\mathcal{E}_4$ ($\Omega(M_{>}) \le 1$, $M_{>} \le X^{3/5}$, and all prime factors of $M_{\le}$ are $\le X^{1/10}$):* Then $M_{\le} = \frac{m_2(p)}{M_{>}} > \frac{X^{17/20}}{X^{3/5}} = X^{1/4} > (X^{1/10})^2$. By Lemma D2.2(2) ($Y = X^{1/10}$), $M_{\le}$ has a divisor $d \in \mathcal{S}(S) \cap (X^{1/10}, X^{1/5}]$ (so $d > 4$), and $E_0(\mathbb{F}_p)$ has a point of exact order $d$. Summing Lemma D2.5 over $d \in \mathcal{S}(S) \cap (X^{1/10}, X^{1/5}]$ — using Lemma D2.0(2) and the dyadic bound on the main term, and $\frac{d^2}{\varphi(d)} \le 2 X^{1/5}(1 + \log X)$ across $\le X^{1/5}$ values of $d$ on the error term — gives $|\mathcal{E}_4| \ll_{E, \tilde{A}} X^{1 - \eta}(\log X)\exp\bigl(C_2(\tilde{A})\frac{\log X}{\log\log X}\bigr) + X^{9/10}(\log X)^2$.

Dividing by $\pi(2X) - \pi(X) > \frac{X}{3\log X}$ (Lemma D2.0(1)) and noting $\frac{1}{10} \ge 2\eta > \eta = \frac{1}{10\tilde{A}} > \frac{1}{11\tilde{A}} = c(A)$, for all $X \ge X_0'(E, A)$ sufficiently large we obtain simultaneously for $E_0 = E_{\mathbb{F}_p}$ and $E_0 = E'_p$:
$$\frac{1}{\pi(2X) - \pi(X)} \sum_{X \le p \le 2X} \frac{\#E_0(\mathbb{F}_p)[K]}{\#E_0(\mathbb{F}_p)} \le \frac{1}{3} X^{-c(A)}.$$
This immediately gives **(1)** (and $\frac{m-1}{n-1} \le \frac{m}{n}$ handles $E(\mathbb{F}_p)\setminus\{O\}$), while Markov's inequality gives **(2)**. Finally, for **(3)**, let $f(x) := x^3 + ax + b$ and $t_2 := \#\{x_0 \in \mathbb{F}_p : f(x_0) = 0,\, 2 \mid K\}$; partitioning $x_0 \in \mathbb{F}_p$ according as $f(x_0)$ is $0$, in $(\mathbb{F}_p^\times)^2$, or in $\mathbb{F}_p^\times \setminus (\mathbb{F}_p^\times)^2$ gives
$$\#\{x_0 \in \mathbb{F}_p : [K]_x(x_0) = O\} = t_2 + \frac{\#E(\mathbb{F}_p)[K] - 1 - t_2}{2} + \frac{\#E'_p(\mathbb{F}_p)[K] - 1 - t_2}{2} < \frac{\#E(\mathbb{F}_p)[K] + \#E'_p(\mathbb{F}_p)[K]}{2}.$$
Since $\#E_0(\mathbb{F}_p) < 3X \le 3p$ gives $\frac{1}{p} < \frac{3}{\#E_0(\mathbb{F}_p)}$, we have $\Pr_{x_0 \in \mathbb{F}_p}[[K]_x(x_0) = O] < \frac{3}{2}\frac{\#E(\mathbb{F}_p)[K]}{\#E(\mathbb{F}_p)} + \frac{3}{2}\frac{\#E'_p(\mathbb{F}_p)[K]}{\#E'_p(\mathbb{F}_p)}$, whose normalized average over $p \in [X, 2X]$ is at most $\frac{3}{2}\cdot\frac{1}{3}X^{-c(A)} + \frac{3}{2}\cdot\frac{1}{3}X^{-c(A)} = X^{-c(A)}$. $\blacksquare$

EXCLUDED:
- Claim that an averaged ECM torsion barrier $\Pr[\text{success}] \le X^{-c(A)}$ with $c(A) > 0$ can hold for all $X \ge 2$ without a lower threshold $X \ge X_0(A)$ (disproved at $X = 5, A = 7$ by $K = \operatorname{lcm}(1,\dots,13) = 360360$, which has an addition chain of length $25 < (\log 5)^7$ and achieves success probability $1$).
- Claim that any averaged ECM torsion-barrier exponent $c(A) > 1$ can hold for any $A > 0$ (disproved by $K = 2$, which has addition chain length $1$ and succeeds with probability $\ge \frac{1}{40 X}$ for all $X \ge 10^5$).
- Equating the two-stage curve-then-point success probability $q_p$ in Models 2a, 2b, 3a, 3b with uniform sampling on flat curve-point triples $\Omega_p = \{(a,b,P)\}$ or $\{([E], P)\}$ via $|\Omega_p| q_p$ (false because $\#E(\mathbb{F}_p)$ varies with $E$, so $|\Omega_p| q_p$ does not count succeeding triples in $\Omega_p$).
- Real inequality $p + 1 + 2\sqrt{p} \le 2p$ for all primes $p \ge 5$ (false at $p = 5$, where $6 + 2\sqrt{5} > 10$; only the integer Hasse bound $n \le p + 1 + \lfloor 2\sqrt{p} \rfloor \le 2p$ holds at $p = 5$).
- Deductions of lower bounds on averages over $\mathcal{P}(X) = \{p \text{ prime} : X \le p \le 2X\}$ on $5 \le X < 10^5$ solely from a Chebyshev bound proved for $X \ge 10^5$ without proving or citing $\mathcal{P}(X) \neq \emptyset$ on $[5, 10^5)$.
- Applying Lagarias–Odlyzko effective Chebotarev under GRH directly to the full Galois extension $\mathbb{Q}(E[d])/\mathbb{Q}$ without Artin's Holomorphy Conjecture or passage to point-stabilizer subfields $F_j = \mathbb{Q}(E[d])^{H_j}$ (dead approach for large $d$ because $|G_d| \asymp d^4$ inflates the unconditional GRH error term far past $\sum_j [F_j:\mathbb{Q}] < d^2$).
- Direct combination of Hasse + Brun–Titchmarsh and GRH Kummer/torsion Chebotarev for a single fixed deterministic infinite-order point $P \in E(\mathbb{Q})$ at prime orders $\operatorname{ord}_p(P) = q \in S$ near $X^{1/2}$ (dead end at $q \approx X^{1/2}$ where both $\frac{X^{3/2}}{q\log X}$ and the GRH error term exceed $\frac{X}{\log X}$, unlike random-point mod-$p$ models where large $\#E(\mathbb{F}_p)[K]$ forces complementary smooth factors away from $X^{1/2}$).