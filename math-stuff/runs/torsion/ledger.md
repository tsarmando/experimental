# Verified ledger

(empty)


## [round 1] lemma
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

## [round 1] lemma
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

## [round 1] lemma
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

## [round 1] lemma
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

## [round 1] lemma
### Lemma D2.0 (Elementary Prime Counting and Totient Inequalities)

**Statement.** Let $\pi(x) := \#\{p \le x : p \text{ prime}\}$ and let $\varphi$ denote Euler's totient function.
1. For every real $X \ge 21$, $\pi(2X) - \pi(X) > \frac{X}{3 \log X}$.
2. For every integer $d \ge 1$, $\frac{d}{\varphi(d)} \le \frac{\pi^2}{6}(1 + \log d) < 2(1 + \log d)$.

**Proof.**
**(1)** By J. B. Rosser and L. Schoenfeld (1962, "Approximate formulas for some functions of prime numbers", *Illinois J. Math.* **6**, 64–94, Corollary 1, p. 69), $\pi(x) > \frac{x}{\log x}$ for all $x \ge 17$ and $\pi(x) < 1.25506 \frac{x}{\log x}$ for all $x > 1$. For $X \ge 21$, we have $2X \ge 42 \ge 17$ and $\log X \ge \log 21 > 3.044$, while $\log 2 < 0.6932$, so $\log(2X) = \log X + \log 2 < \bigl(1 + \frac{0.6932}{3.044}\bigr)\log X < 1.2278\log X$. Therefore
$$\pi(2X) - \pi(X) > \frac{2X}{1.2278 \log X} - 1.25506 \frac{X}{\log X} > (1.628 - 1.25506)\frac{X}{\log X} > \frac{X}{3 \log X}.$$

**(2)** Using $\frac{1}{1 - \ell^{-1}} = \bigl(1 + \frac{1}{\ell}\bigr)\frac{1}{1 - \ell^{-2}}$ for each prime $\ell \mid d$,
$$\frac{d}{\varphi(d)} = \prod_{\ell \mid d} \left(1 + \frac{1}{\ell}\right) \prod_{\ell \mid d} \frac{1}{1 - \ell^{-2}} \le \left(\sum_{k=1}^d \frac{1}{k}\right) \zeta(2) \le \frac{\pi^2}{6}(1 + \log d) < 2(1 + \log d). \qquad \blacksquare$$

## [round 1] lemma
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

## [round 1] lemma
### Lemma D2.2 (Large Prime Divisors and Greedy Factor Extraction)

**Statement.**
1. Let $K$ be an integer with $1 \le K \le 2^s$ ($s \ge 1$) and $S = \{q \text{ prime} : q \mid K\}$. For every real $Y > 1$, $\#\{q \in S : q > Y\} \le \frac{s \log 2}{\log Y}$.
2. Let $Y \ge 1$ be real, and let $M > Y^2$ be a positive integer all of whose prime factors satisfy $q \le Y$. Then there exists a divisor $d \mid M$ such that $Y < d \le Y^2$.

**Proof.**
**(1)** If $q_1, \dots, q_m \in S$ are distinct primes exceeding $Y$, then $Y^m < \prod_{i=1}^m q_i \le K \le 2^s$; taking logarithms gives $m < \frac{s\log 2}{\log Y}$.

**(2)** Factor $M = r_1 r_2 \cdots r_k$ into primes $r_i \le Y$, and put $P_j := \prod_{i=1}^j r_i$ for $0 \le j \le k$. Since $P_0 = 1 \le Y$ and $P_k = M > Y^2 \ge Y$, let $j \in \{1, \dots, k\}$ be minimal with $P_j > Y$. Then $P_{j-1} \le Y$ and $r_j \le Y$, so $d := P_j = P_{j-1} r_j$ divides $M$ and satisfies $Y < d \le Y^2$. $\blacksquare$

## [round 1] lemma
### Lemma D2.3 (Unconditional Hasse-Interval and Brun–Titchmarsh Divisibility Bound)

**Statement.** Let $E/\mathbb{Q}$ be any elliptic curve of conductor $N_E \ge 1$, and let $X \ge 16$ be real. For every prime $p \in [X, 2X]$ with $p \nmid N_E$, we have $\frac{1}{2}X < \#E(\mathbb{F}_p) < 3X$. Moreover:
1. For every integer $n \ge 1$, $\#\{p \in [X, 2X] : p \nmid N_E,\ \#E(\mathbb{F}_p) = n\} \le \frac{28 X^{1/2}}{\log X}$.
2. For every integer $d \ge 1$, $\#\{p \in [X, 2X] : p \nmid N_E,\ d \mid \#E(\mathbb{F}_p)\} \le \frac{84 X^{3/2}}{d \log X}$.

The same bounds hold verbatim with $\#E(\mathbb{F}_p)$ replaced by $\#E'_p(\mathbb{F}_p) = 2p + 2 - \#E(\mathbb{F}_p)$, where $E'_p/\mathbb{F}_p$ is the quadratic twist of $E_{\mathbb{F}_p}$ over $\mathbb{F}_p$ ($p \nmid 2 N_E$).

**Proof.** Let $E_0/\mathbb{F}_p$ denote either $E_{\mathbb{F}_p}$ ($p \nmid N_E$) or $E'_p$ ($p \nmid 2N_E$). By Hasse's theorem (H. Hasse, 1936, *J. Reine Angew. Math.* **175**; J. H. Silverman, 2009, *The Arithmetic of Elliptic Curves*, 2nd ed., Springer, Theorem V.1.1, p. 138), $\#E_0(\mathbb{F}_p) = p + 1 - t_p$ with $|t_p| \le 2\sqrt{p} \le 2\sqrt{2X}$. For $X \ge 16$ and $p \in [X, 2X]$,
$$\frac{1}{2}X < \frac{9}{16}X \le (\sqrt{X} - 1)^2 \le \#E_0(\mathbb{F}_p) \le (\sqrt{2X} + 1)^2 < 3X.$$

**(1)** If $\#E_0(\mathbb{F}_p) = n$, then $|p - (n - 1)| = |t_p| \le 2\sqrt{2X}$, so $p \in (\tilde{x}, \tilde{x} + y]$ where $\tilde{x} := \max(X - 1,\, n - 2 - 2\sqrt{2X}) \ge 15 > 1$ and $y := 4\sqrt{2X} + 2 > 24 > 1$. By the Brun–Titchmarsh theorem of H. L. Montgomery and R. C. Vaughan (1973, "The large sieve", *Mathematika* **20**, 119–134, Theorem 2, p. 125), $\pi(\tilde{x} + y) - \pi(\tilde{x}) < \frac{2y}{\log y}$. Since $\log y > \log(X^{1/2}) = \frac{1}{2}\log X$ and $4\sqrt{2X} + 2 \le (4\sqrt{2} + \frac{1}{2})X^{1/2} < 7 X^{1/2}$ for $X \ge 16$, there are at most $\frac{4(7 X^{1/2})}{\log X} = \frac{28 X^{1/2}}{\log X}$ such primes $p$.

**(2)** If $d \mid \#E_0(\mathbb{F}_p)$, then $\#E_0(\mathbb{F}_p) = k d$ for an integer $1 \le k \le \lfloor 3X/d \rfloor \le \frac{3X}{d}$ (in particular, none if $d \ge 3X$). Summing (1) over $1 \le k \le \lfloor 3X/d \rfloor$ yields at most $\frac{3X}{d}\cdot\frac{28 X^{1/2}}{\log X} = \frac{84 X^{3/2}}{d\log X}$ primes. $\blacksquare$

## [round 1] lemma
### Lemma D2.4 (Group Structure Decomposition of $E_0(\mathbb{F}_p)[K]$)

**Statement.** Let $E_0/\mathbb{F}_p$ be any elliptic curve over a prime field $\mathbb{F}_p$, and let $K \ge 1$ be an integer with prime divisor set $S = \{q \text{ prime} : q \mid K\}$. Then $E_0(\mathbb{F}_p) \cong \mathbb{Z}/d_1\mathbb{Z} \times \mathbb{Z}/d_2\mathbb{Z}$ for unique positive integers $d_1 \mid d_2$ satisfying $d_1 d_2 = \#E_0(\mathbb{F}_p)$ and $d_1 \mid (p - 1)$. Setting $m_1 := \gcd(d_1, K)$ and $m_2 := \gcd(d_2, K)$, we have:
1. $\#E_0(\mathbb{F}_p)[K] = m_1 m_2$, and all prime factors of $m_1$ and $m_2$ lie in $S$;
2. $m_1 \mid (p - 1)$;
3. $m_2 \mid \#E_0(\mathbb{F}_p)$, and for every divisor $d \mid m_2$, $E_0(\mathbb{F}_p)$ contains a point of exact order $d$.

**Proof.** By J. H. Silverman (2009, *The Arithmetic of Elliptic Curves*, 2nd ed., Springer, Corollary III.6.4, p. 86), $E_0(\overline{\mathbb{F}_p})[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$ when $p \nmid n$, while $E_0(\overline{\mathbb{F}_p})[p^e] \cong \mathbb{Z}/p^e\mathbb{Z}$ or $\{O\}$. Thus $E_0(\mathbb{F}_p)$ is a finite abelian group of rank at most $2$, giving $E_0(\mathbb{F}_p) \cong \mathbb{Z}/d_1\mathbb{Z} \times \mathbb{Z}/d_2\mathbb{Z}$ for unique $d_1 \mid d_2$ with $d_1 d_2 = \#E_0(\mathbb{F}_p)$. Since $E_0(\overline{\mathbb{F}_p})[p]$ has rank at most $1$, $p \nmid d_1$, so $E_0(\mathbb{F}_p)[d_1] \cong (\mathbb{Z}/d_1\mathbb{Z})^2 = E_0(\overline{\mathbb{F}_p})[d_1]$. By the Galois equivariance and nondegeneracy of the Weil pairing (Silverman 2009, Corollary III.8.1.1, p. 96), $\boldsymbol{\mu}_{d_1}(\overline{\mathbb{F}_p}) \subseteq \mathbb{F}_p^\times$, so $d_1 \mid (p - 1)$.

In $\mathbb{Z}/d_1\mathbb{Z} \times \mathbb{Z}/d_2\mathbb{Z}$, the kernel of multiplication by $K$ is isomorphic to $\mathbb{Z}/m_1\mathbb{Z} \times \mathbb{Z}/m_2\mathbb{Z}$, yielding (1) and $m_1 \mid d_1 \mid (p - 1)$, which is (2). Finally, $m_2 \mid d_2 \mid \#E_0(\mathbb{F}_p)$, and the cyclic factor $\mathbb{Z}/d_2\mathbb{Z} \subseteq E_0(\mathbb{F}_p)$ contains an element of exact order $d$ for every $d \mid m_2$, proving (3). $\blacksquare$

## [round 1] lemma
### Theorem D2.1 (Unconditional Torsion Barrier on Fixed Elliptic Curves over $\mathbb{Q}$ for $0 < A < 2$)

**Statement.** Let $E/\mathbb{Q}$ be any elliptic curve (CM or non-CM) of conductor $N_E \ge 1$, and let $0 < A < 2$. Set $\tilde{A} := \max(A, \frac{5}{4})$ and $c_{\mathrm{uncond}}(A) := \frac{2 - \tilde{A}}{5 \tilde{A}} > 0$. Then there exists $X_0(E, A) \ge 21$ such that for all $X \ge X_0(E, A)$ and every integer $1 \le K \le 2^{(\log X)^A}$, every prime $p \in [X, 2X]$ is of good reduction for $E$ and
$$\frac{1}{\pi(2X) - \pi(X)} \sum_{X \le p \le 2X} \Pr_{P \in E(\mathbb{F}_p)}[\operatorname{ord}_p(P) \mid K] \le X^{-c_{\mathrm{uncond}}(A)},$$
where the same bound holds when $P$ is sampled uniformly from $E(\mathbb{F}_p) \setminus \{O\}$.

**Proof.** Take $X \ge \max(21, N_E + 1)$, so every prime $p \in [X, 2X]$ satisfies $p \nmid N_E$ (good reduction) and $p \ge 23$. Let $s := (\log X)^A \ge 1$, $S := \{q \text{ prime} : q \mid K\}$ (so $\prod_{q \in S} q \le K \le 2^s$), $m(p) := \#E(\mathbb{F}_p)[K]$, and $\varpi_E(p; K) := \frac{m(p)}{\#E(\mathbb{F}_p)}$. By Lemma D2.3, $\frac{1}{2}X < \#E(\mathbb{F}_p) < 3X$ (in particular $\#E(\mathbb{F}_p) \ge 2$, so $\frac{m(p)-1}{\#E(\mathbb{F}_p)-1} \le \varpi_E(p; K)$). Set $\delta := \frac{2 - \tilde{A}}{4\tilde{A}} > 0$ (since $\frac{5}{4} \le \tilde{A} < 2$, note $0 < \delta \le \frac{3}{20}$).

- *Case 1 ($m(p) \le X^{1 - \delta}$):* Here $\varpi_E(p; K) < \frac{X^{1 - \delta}}{X/2} = 2 X^{-\delta}$. By Lemma D2.0(1), $\pi(2X) - \pi(X) > \frac{X}{3\log X} > 2$, so $[X, 2X]$ contains at most $\pi(2X) - \pi(X) + 1 \le \frac{3}{2}(\pi(2X) - \pi(X))$ primes, contributing at most $3 X^{-\delta}$ to the normalized sum.
- *Case 2 ($m(p) > X^{1 - \delta}$):* By Lemma D2.4(1), $m(p) \in \mathcal{S}(S)$ and $m(p) \mid \#E(\mathbb{F}_p) < 3X$. Hence $\#E(\mathbb{F}_p) = k \cdot m(p)$ where $m := m(p) \in \mathcal{S}(S) \cap [1, 3X]$ and $1 \le k < \frac{3X}{X^{1-\delta}} = 3 X^\delta$. Since $s = (\log X)^A \le (\log(3X))^{\tilde{A}}$ and $\tilde{A} > 1$, Lemma D2.1 (with $Z = 3X$, $B = \tilde{A}$, $\Upsilon = 1$) bounds the number of such $m$ by $(3X)^{1 - 1/\tilde{A}} \exp\bigl(C_1(\tilde{A}, 1)\frac{\log(3X)}{\log\log(3X + 3)}\bigr)$, so there are at most $3^{2 - 1/\tilde{A}} X^{1 + \delta - 1/\tilde{A}} \exp(\dots)$ possible values of $n = k m$. For each $n$, Lemma D2.3(1) gives at most $\frac{28 X^{1/2}}{\log X}$ primes $p \in [X, 2X]$ with $\#E(\mathbb{F}_p) = n$. Dividing by $\pi(2X) - \pi(X) > \frac{X}{3\log X}$ (Lemma D2.0(1)) and using $\frac{1}{2} + \delta - \frac{1}{\tilde{A}} = -\delta$ and $3^{2 - 1/\tilde{A}} < 9$, Case 2 contributes at most
  $$756 X^{-\delta} \exp\left(C_1(\tilde{A}, 1)\frac{\log(3X)}{\log\log(3X + 3)}\right).$$

Since $\delta = \frac{2 - \tilde{A}}{4\tilde{A}} > \frac{2 - \tilde{A}}{5\tilde{A}} = c_{\mathrm{uncond}}(A)$ and $\exp\bigl(C_1(\tilde{A}, 1)\frac{\log(3X)}{\log\log(3X + 3)}\bigr) = X^{o(1)}$, the sum of Cases 1 and 2 is at most $X^{-c_{\mathrm{uncond}}(A)}$ for all $X \ge X_0(E, A)$ sufficiently large. $\blacksquare$

- [round 1] EXCLUDED: - Claim that an averaged ECM torsion barrier $\Pr[\text{success}] \le X^{-c(A)}$ with $c(A) > 0$ can hold for all $X \ge 2$ without a lower threshold $X \ge X_0(A)$ (disproved at $X = 5, A = 7$ by $K = \operatorname{lcm}(1,\dots,13) = 360360$, which has an addition chain of length $25 < (\log 5)^7$ and achieves success probability $1$).

## [round 2] lemma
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

## [round 2] lemma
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

## [round 2] lemma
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

## [round 2] lemma
### L5 (Torsion divides $\gcd(n,K^2)$)

**Statement.** Let $E/\mathbb F_p$ be an elliptic curve and $K\ge1$. Then $\#E(\mathbb F_p)[K]$ divides $\gcd(\#E(\mathbb F_p),K^2)$.

**Proof.** By D2.4, $E(\mathbb F_p)\cong\mathbb Z/d_1\times\mathbb Z/d_2$ and $\#E(\mathbb F_p)[K]=\gcd(d_1,K)\gcd(d_2,K)$. This product divides $K\cdot K$ and divides $d_1d_2$. ∎

## [round 2] lemma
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

## [round 2] lemma
### L7 (Weight ratios for flat averaging)

**Statement.** Let $X\ge10^5$. As $p$ ranges over $\mathcal P(X)$, each of the following has max/min ratio at most $9$: $p(p-1)$, $\sum_{N_p}n_{ab}$, $\sum_{N_p}(n_{ab}-1)$, $p^3$. The number of $\mathbb F_p$-isomorphism classes of elliptic curves has ratio at most $6$. Hence, by L2(iii), every flat average over pairs $(p,\omega)$ is at most $9$ (respectively $6$, for classes) times the hierarchical average.

**Proof.**
- $p(p-1)$: ratio $\le4X^2/(X(X-1))<4.001$.
- $p^3$: ratio $\le8$.
- The two point-count sums lie between $X(X-1)(X-2\sqrt X)\ge0.9936X^3$ and $(2X)^3(1+(2X)^{-1/2})^2\le8.036X^3$, so the ratio is below $8.1$.
- Classes: by L4 the number of classes lies in $[2p,6p]$, so the ratio is $\le12X/2X=6$. ∎

## [round 2] lemma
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

## [round 2] lemma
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

## [round 2] lemma
### L17 (Burnside bound; unconditional)

**Statement.** Let $d\ge2$ and let $G\le GL_2(\mathbb Z/d)$ have index $\le I$. Let $C$ be the set of $g\in G$ that fix some vector of exact order $d$ in $(\mathbb Z/d)^2$. Then $C$ is closed under $G$-conjugation and $|C|/|G|\le I/\varphi(d)$.

**Proof.**
1. **$SL_2$ acts transitively on $V^*$ (the vectors of exact order $d$).** For $v=(a,b)$ with $\gcd(a,b,d)=1$, pick $ax+by\equiv1\pmod d$. Then $\begin{pmatrix}a&-y\\b&x\end{pmatrix}$ lies in $SL_2(\mathbb Z/d)$ and sends $e_1\mapsto v$.
2. **At most $I$ orbits.** $|Gv|\ge|G|/|\mathrm{Stab}_{GL_2}(v)|=|G||V^*|/|GL_2(\mathbb Z/d)|\ge|V^*|/I$.
3. **Fixed vectors come in blocks.** If $g$ fixes $v$, it fixes the $\varphi(d)$ distinct vectors $uv$, $u\in(\mathbb Z/d)^\times$, all in $V^*$.
4. **Burnside.** $|C|\varphi(d)\le\sum_g|\mathrm{Fix}(g)|=|G|\cdot\#\text{orbits}\le I|G|$.
5. **Conjugation.** If $g$ fixes $v$, then $hgh^{-1}$ fixes $hv\in V^*$. ∎

- [round 2] EXCLUDED: An averaged ECM torsion barrier $\Pr\le X^{-c(A)}$ holding for all $X\ge2$ with no threshold $X_0$. It fails at $X=5$, $A=7$, $K=\mathrm{lcm}(1..13)=360360$ (chain length $25$, success probability $1$).

- [round 2] EXCLUDED: Any T1 exponent $c>1$ in the models uniform $(a,b,P)$ or two-stage (curve, then point). It fails because $\Pr[P=O]>1/(3X)$ for every $K$ (L11).
