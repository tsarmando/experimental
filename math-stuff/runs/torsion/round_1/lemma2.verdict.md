VERDICT: ACCEPT

### Step-by-Step Verification

1. **Well-definedness and setup.**
   - Since $X \ge 10^5$, every prime $p \in \mathcal{P}(X) = \{p \text{ prime} : X \le p \le 2X\}$ satisfies $p \ge 10^5 \ge 5$, matching the domain of $\mu_p(K)$.
   - For $p \in \mathcal{P}(X)$ and $n \in I_p$, $|n - (p+1)| < 2\sqrt{p}$ forces $(p+1-n)^2 < 4p$, so $\Delta := (p+1-n)^2 - 4p$ satisfies $-4p \le \Delta < 0$ (hence $0 < |\Delta| \le 4p \le 8X$). Moreover, $(p+1-n)^2 \equiv 0, 1 \pmod 4$ and $4p \equiv 0 \pmod 4$, so $\Delta \equiv 0, 1 \pmod 4$. Thus $H_*(\Delta)$ is a finite sum of positive terms $\frac{h(\Delta/d^2)}{w(\Delta/d^2)} > 0$.
   - Since $3X \ge 3 \cdot 10^5 \ge 1$ and $y = \max(2 \cdot 10^5, 7s) \ge 2 \cdot 10^5 \ge 1$, $\Psi(3X, y)$ is well-defined and $\Psi(3X, y) \ge 1$ (as $n = 1$ vacuously satisfies the prime-factor condition). By Lemma D1.3(3), $|\mathcal{P}(X)| \ge \frac{X}{5\log(2X)} > 0$, so dividing by $|\mathcal{P}(X)|$ is valid.

2. **Pointwise bound on $H_*(\Delta)/p$ (via Lemma D1.2).**
   - Assuming Lemma D1.2 gives $H_*(\Delta) \le \frac{1}{2}\sqrt{|\Delta|}(\log|\Delta| + 2)^3$ for $\Delta < 0$ with $\Delta \equiv 0, 1 \pmod 4$ (which is mathematically valid under both standard conventions $w(D) \in \{1,2,3\}$ and $w(D) \in \{2,4,6\}$), monotonicity of $t \mapsto \frac{1}{2}\sqrt{t}(\log t + 2)^3$ on $t \ge 1$ together with $|\Delta| \le 4p$ yields
     $$\frac{H_*(\Delta)}{p} \le \frac{\frac{1}{2}\sqrt{4p}\bigl(\log(4p)+2\bigr)^3}{p} = \frac{\bigl(\log(4p)+2\bigr)^3}{\sqrt{p}}.$$
   - For $p \in [X, 2X]$, $\log(4p) + 2 \le \log(8X) + 2$ (positive) and $\sqrt{p} \ge \sqrt{X}$, so $\frac{(\log(4p)+2)^3}{\sqrt{p}} \le \frac{(\log(8X)+2)^3}{\sqrt{X}}$.

3. **Range of $n \in I_p$ and $1/n$ bound.**
   - Since $316^2 = 99856 < 10^5 \le X$, we have $\sqrt{X} > 316$.
   - The function $p \mapsto p + 1 - 2\sqrt{p} = (\sqrt{p} - 1)^2$ is strictly increasing for $p \ge 1$. Hence for $p \ge X$ and $n \in I_p$,
     $$n > p + 1 - 2\sqrt{p} \ge X + 1 - 2\sqrt{X} = \frac{9}{10}X + \frac{1}{10}(\sqrt{X} - 10)^2 - 9 > \frac{9}{10}X,$$
     since $\frac{1}{10}(316 - 10)^2 - 9 > 0$. In particular $n > 9 \cdot 10^4 > 1$ and $\frac{1}{n} < \frac{10}{9X}$.
   - The function $p \mapsto p + 1 + 2\sqrt{p}$ is strictly increasing for $p \ge 0$, so for $p \le 2X$,
     $$n < 2X + 1 + 2\sqrt{2X} = 3X - \bigl((\sqrt{X} - \sqrt{2})^2 - 3\bigr) < 3X.$$
   - Because $n \in \mathbb{Z}$, every $n \in I_p$ lies in $\mathbb{Z} \cap [1, 3X]$.

4. **Dual prime count and double-sum interchange.**
   - If $p \in \mathcal{P}(X)$ and $n \in I_p$, then $|p - (n - 1)| = |n - (p + 1)| < 2\sqrt{p} \le 2\sqrt{2X}$, placing $p$ in the open interval $(n - 1 - 2\sqrt{2X}, \, n - 1 + 2\sqrt{2X})$ of length $L = 4\sqrt{2X}$.
   - Any $k \ge 1$ distinct integers $m_1 < \dots < m_k$ in an open interval $(a, b)$ satisfy $k - 1 \le m_k - m_1 < b - a = L$, so $k < L + 1$.
   - Since $(4\sqrt{2})^2 = 32 < 32.49 = 5.7^2$ and $0.3\sqrt{X} > 0.3 \times 316 = 94.8 > 1$, we get $4\sqrt{2X} + 1 < 5.7\sqrt{X} + 0.3\sqrt{X} = 6\sqrt{X}$.
   - All summands in $\mu_p(K)$ are non-negative, so interchanging the finite sums gives
     $$\sum_{p \in \mathcal{P}(X)} \mu_p(K) \le \frac{\bigl(\log(8X)+2\bigr)^3}{\sqrt{X}} \cdot \frac{10}{9X} \cdot 6\sqrt{X} \sum_{1 \le n \le 3X} \gcd(n, K^2) = \frac{20\bigl(\log(8X)+2\bigr)^3}{3X} \sum_{1 \le n \le 3X} \gcd(n, K^2).$$

5. **Gauss divisor sum.**
   - Using $g = \sum_{d \mid g} \varphi(d)$ and $d \mid \gcd(n, K^2) \iff (d \mid K^2 \text{ and } d \mid n)$, for any real $3X \ge 1$ the count of integers $n \in [1, 3X]$ divisible by $d \ge 1$ is $\lfloor 3X/d \rfloor$, which vanishes for $d > 3X$.
   - Since $0 < \varphi(d) \le d$ and every positive divisor $d \mid K^2$ has all its prime factors dividing $K$ (so $d \in \mathcal{S}_K$),
     $$\sum_{1 \le n \le 3X} \gcd(n, K^2) = \sum_{\substack{d \mid K^2 \\ d \le 3X}} \varphi(d)\left\lfloor\frac{3X}{d}\right\rfloor \le 3X \sum_{\substack{d \mid K^2 \\ d \le 3X}} \frac{\varphi(d)}{d} \le 3X \, \#\{d \in \mathcal{S}_K : d \le 3X\}.$$

6. **Prime compression and edge cases ($K = 1$, $0 < s < 1$).**
   - If $K = 1$ (which also covers the entire regime $0 < s < 1$, where $2^s < 2$ forces $K = 1$), $1$ vacuously has all prime factors dividing $1$ and no $d > 1$ does, so $\{d \in \mathcal{S}_1 : d \le 3X\} = \{1\}$ has size $1 \le \Psi(3X, y)$.
   - If $K > 1$ (forcing $2^s \ge K \ge 2$, so $s \ge 1$), let $q_1 < \dots < q_r$ ($r \ge 1$) be the distinct prime factors of $K$ and $p_1 < \dots < p_r$ the first $r$ primes. Assuming Lemma D1.3(4), $p_r \le y$ (which is mathematically sound since $\sum_{i=1}^r \log p_i \le \log K \le s\log 2$).
   - By unique factorization, every $d \in \mathcal{S}_K$ writes uniquely as $\prod_{i=1}^r q_i^{e_i}$ with $e_i \in \mathbb{Z}_{\ge 0}$, and $\prod_{i=1}^r q_i^{e_i} \mapsto \prod_{i=1}^r p_i^{e_i}$ is injective. Since $p_i \le q_i$ and $e_i \ge 0$, $1 \le \prod_{i=1}^r p_i^{e_i} \le \prod_{i=1}^r q_i^{e_i} \le 3X$, and every prime dividing $\prod_{i=1}^r p_i^{e_i}$ is some $p_i \le p_r \le y$. Thus $\#\{d \in \mathcal{S}_K : d \le 3X\} \le \Psi(3X, y)$.

7. **Final combination of constants.**
   - Combining Steps 4–6 cancels $3X$:
     $$\sum_{p \in \mathcal{P}(X)} \mu_p(K) \le \frac{20\bigl(\log(8X)+2\bigr)^3}{3X} \cdot 3X \, \Psi(3X, y) = 20\bigl(\log(8X)+2\bigr)^3 \, \Psi(3X, y).$$
   - Dividing by $|\mathcal{P}(X)| \ge \frac{X}{5\log(2X)}$ (Lemma D1.3(3)) multiplies by $\frac{5\log(2X)}{X}$, yielding a leading constant of $20 \times 5 = 100 \le 150$.