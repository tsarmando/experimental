VERDICT: ACCEPT

### Verification Reasons

Every claim, inequality, index boundary, edge case, and literature citation in Lemma D1.2 is mathematically sound. Below is a step-by-step audit of the statement and proof.

1. **Well-posedness of the statement and small-$|\Delta|$ cases.**
   - Every negative integer $D < 0$ satisfying $D \equiv 0 \text{ or } 1 \pmod 4$ satisfies $D \le -3$ (since $-1 \equiv 3$ and $-2 \equiv 2 \pmod 4$), so $\mathcal{O}_D = \mathbb{Z}\bigl[\frac{D+\sqrt{D}}{2}\bigr]$ is a well-defined imaginary quadratic order with $\#\mathcal{O}_{-3}^\times = 6$, $\#\mathcal{O}_{-4}^\times = 4$, and $\#\mathcal{O}_D^\times = 2$ for all $D < -4$. Thus $w(D) \in \{2, 4, 6\}$ holds for every summand, and $h(D) = \#\operatorname{Pic}(\mathcal{O}_D) \ge 1$.
   - Because $D < 0$, all nonzero elements of $\mathbb{Q}(\sqrt{D})$ have positive norm, so the invertible ideal class number $h(\mathcal{O}_D)$ coincides with the $\mathrm{SL}_2(\mathbb{Z})$-class number of primitive positive definite binary quadratic forms of discriminant $D$ (Cox 2013, Theorem 7.7). There is no narrow-versus-wide class group discrepancy.

2. **Unique factorization $\Delta = D_0 f^2$ and re-indexing (Paragraph 1).**
   - Let $K = \mathbb{Q}(\sqrt{\Delta})$ have fundamental discriminant $D_0 = d_K < 0$, so $k := |D_0| \ge 3$ (the smallest negative fundamental discriminants being $-3, -4, -7, -8, \dots$). Since $\Delta \equiv 0, 1 \pmod 4$, $\mathcal{O}_\Delta$ is an order in $K$; by Cox (2013, Lemma 7.2, p. 133), $\Delta = D_0 f^2$ for a unique integer conductor $f = [\mathcal{O}_K : \mathcal{O}_\Delta] \ge 1$.
   - If $d \mid f$ and $c = f/d$, then $d^2 \mid \Delta$ and $\Delta/d^2 = D_0 c^2 \equiv 0, 1 \pmod 4$ (as $D_0 \equiv 0 \pmod 4 \Rightarrow D_0 c^2 \equiv 0 \pmod 4$, and $D_0 \equiv 1 \pmod 4 \Rightarrow D_0 c^2 \equiv c^2 \equiv 0, 1 \pmod 4$). Conversely, if $d \ge 1$, $d^2 \mid \Delta$, and $\Delta' := \Delta/d^2 \equiv 0, 1 \pmod 4$, then $\mathbb{Q}(\sqrt{\Delta'}) = K$, so $\Delta' = D_0 c^2$ for a unique integer $c \ge 1$, giving $f^2 = c^2 d^2$ and hence $d \mid f$ with $c = f/d$. Thus $c = f/d$ bijectively re-indexes the sum over $c \mid f$.

3. **Bound on $L(1, \chi)$ and Dirichlet's class number formula (Paragraph 2).**
   - Since $D_0 < 0$ is a fundamental discriminant with $k = |D_0| \ge 3$, the Kronecker symbol $\chi(n) = \left(\frac{D_0}{n}\right)$ is a real primitive (hence non-principal) Dirichlet character modulo $k$ (Davenport 2000, Chapter 5, pp. 37–40).
   - By orthogonality, $\sum_{n=1}^k \chi(n) = 0$. Writing $m = qk + r$ with $q \ge 1$ and $0 \le r < k$, the $q - 1$ full periods in $A(m) = \sum_{n=k+1}^m \chi(n)$ vanish, leaving $A(m) = \sum_{n=1}^r \chi(n) = -\sum_{n=r+1}^k \chi(n)$ (including $r = 0$, where the empty sum is $0 = A(k)$). Since $|\chi(n)| \le 1$, $|A(m)| \le \min(r, k - r) \le k/2$.
   - Summation by parts for $M > k$ is exact at all boundary indices (using $\chi(n) = A(n) - A(n-1)$ for $n \ge k+1$ and $A(k) = 0$):
     $$\sum_{n=k+1}^M \frac{\chi(n)}{n} = \sum_{n=k+1}^M \frac{A(n)}{n} - \sum_{m=k}^{M-1} \frac{A(m)}{m+1} = \frac{A(M)}{M} + \sum_{m=k+1}^{M-1} A(m)\left(\frac{1}{m} - \frac{1}{m+1}\right).$$
   - As $M \to \infty$, $|A(M)|/M \le k/(2M) \to 0$, and since $\frac{1}{m} - \frac{1}{m+1} > 0$, the remaining series converges absolutely and telescopes:
     $$\sum_{m=k+1}^\infty A(m)\left(\frac{1}{m} - \frac{1}{m+1}\right) \le \frac{k}{2}\sum_{m=k+1}^\infty\left(\frac{1}{m} - \frac{1}{m+1}\right) = \frac{k}{2(k+1)} < \frac{1}{2}.$$
     Together with $\sum_{n=1}^k \frac{\chi(n)}{n} \le \sum_{n=1}^k \frac{1}{n} \le 1 + \int_1^k \frac{dt}{t} = \log k + 1$ (using the natural logarithm throughout), this yields $L(1, \chi) < \log k + \frac{3}{2}$.
   - Dirichlet's class number formula (Davenport 2000, Chapter 6, eq. (15), p. 51) gives $\frac{h(D_0)}{w(D_0)} = \frac{\sqrt{k}}{2\pi} L(1, \chi)$, and multiplying by $\frac{\sqrt{k}}{2\pi} > 0$ yields $\frac{h(D_0)}{w(D_0)} \le \frac{\sqrt{|D_0|}}{2\pi}\bigl(\log|D_0| + \frac{3}{2}\bigr)$.

4. **Dedekind's conductor formula and divisor-sum estimate (Paragraph 3).**
   - Because $\mathcal{O}_{D_0 c^2}^\times$ is a subgroup of the finite group $\mathcal{O}_{D_0}^\times$, Lagrange's theorem gives $w(D_0) = [\mathcal{O}_{D_0}^\times : \mathcal{O}_{D_0 c^2}^\times]\,w(D_0 c^2)$. Dividing Dedekind's conductor formula (Cox 2013, Theorem 7.24, p. 146) by $w(D_0 c^2)$ gives
     $$\frac{h(D_0 c^2)}{w(D_0 c^2)} = \frac{h(D_0)}{w(D_0)} c \prod_{q \mid c}\left(1 - \left(\frac{D_0}{q}\right)\frac{1}{q}\right),$$
     where (following standard analytic number theory convention and Cox Theorem 7.24) $q \mid c$ runs over prime divisors of $c$, with the empty product equal to $1$ at $c = 1$.
   - Every Euler factor satisfies $0 < 1 - \frac{1}{q} \le 1 - \left(\frac{D_0}{q}\right)\frac{1}{q} \le 1 + \frac{1}{q}$, and $\frac{h(D_0)}{w(D_0)} c > 0$, so bounding each factor by $1 + \frac{1}{q}$ is valid. Expanding the product over prime divisors of $c$ gives
     $$c \prod_{q \mid c}\left(1 + \frac{1}{q}\right) = c \sum_{e \mid c} \frac{\mu^2(e)}{e} \le \sum_{e \mid c} \frac{c}{e} = \sigma(c).$$
   - The substitution $f = cu$, $c = av$ establishes a bijection between pairs $(c, a)$ with $a \mid c \mid f$ and triples $(u, v, a) \in \mathbb{Z}_{\ge 1}^3$ with $uva = f$, i.e., ordered pairs $(u, v) \in \mathbb{Z}_{\ge 1}^2$ with $uv \mid f$ and $a = \frac{f}{uv}$. Since $\{(u, v) \in \mathbb{Z}_{\ge 1}^2 : uv \mid f\} \subseteq \{1, \dots, f\}^2$ and all summands are positive,
     $$\sum_{c \mid f} \sigma(c) = f \sum_{uv \mid f} \frac{1}{uv} \le f\left(\sum_{u=1}^f \frac{1}{u}\right)^2 \le f(\log f + 1)^2,$$
     which holds for $f = 1$ ($1 \le 1$) as well as all $f \ge 2$.

5. **Final assembly and positivity checks.**
   - Since $|\Delta| = |D_0|f^2$ with $|D_0| \ge 3$ and $f \ge 1$:
     - $\sqrt{|D_0|}f = \sqrt{|\Delta|} > 0$;
     - $0 < \log|D_0| + \frac{3}{2} \le \log|\Delta| + \frac{3}{2} < \log|\Delta| + 2$;
     - $f^2 \le |\Delta|/3 \implies 1 \le \log f + 1 \le \frac{1}{2}\log(|\Delta|/3) + 1 < \frac{1}{2}\log|\Delta| + 1 < \log|\Delta| + 2$ (using $\log|\Delta| \ge \log 3 > 0$), so $0 < (\log f + 1)^2 < (\log|\Delta| + 2)^2$;
     - $0 < \frac{1}{2\pi} < \frac{1}{2}$.
   - Because all factors are strictly positive, multiplying these bounds validly yields $H_*(\Delta) \le \frac{1}{2}\sqrt{|\Delta|}\bigl(\log|\Delta| + 2\bigr)^3$.

*(Minor editorial note, non-blocking: in $\prod_{q \mid c}$ and $\sum_{uv \mid f}$, it is left implicit by standard analytic number theory convention that $q$ ranges over prime divisors of $c$ and $(u, v)$ over ordered pairs of positive integers with $uv \mid f$; both conventions are unambiguous in context.)*