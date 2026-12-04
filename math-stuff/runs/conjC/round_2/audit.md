# Many-ring barrier: a proved $L[1/3]$ lower bound in $\mathcal M_r$, and why the 1.9019 stretch cannot hold there

## 1. Main results and proof outline

Notation: $n=\ln N$, $L=n^{1/3}(\ln n)^{2/3}$, $\ell_E=\ln E$, $\ell_C=\ln C$, $k^*=\lceil\ln n\rceil$. The model $\mathcal M_r$ is defined in §2.

**Theorem C.** Let any algorithm in $\mathcal M_r$ succeed, with any $r=r(N)\ge2$, any degrees, any $t\ge2$, any skew and any $B_i$. As $N\to\infty$, with $o(1)$ uniform in $r$, $t$, the degrees, $s$ and the $B_i$:

- **(a)** For **every** $N$, $\ \ln C\ \ge\ \ln E\ \ge\ \big((16/9)^{1/3}-o(1)\big)L\approx1.2114\,L$.
- **(b)** If moreover $\ln r=o(L)$, then $\ln E\ge\big((32/9)^{1/3}-o(1)\big)L\approx1.5263\,L$.

Two features matter:

- The bound is on $E$, the number of sieved elements, not just on the cost. So it does not depend on how smoothness tests are charged.
- There is no loss depending on $r$ in (a). The $L[1/4]$ artefact (few elements, huge $r$) is excluded for one reason. A side can be smooth on at most $E$ elements, while every side used adds $\pi(B_i)$ unknowns. So $r$ cancels.

**Remark U (scope of the stretch goal; not proved here, see GAP-U).** Round-1 draft D2 builds, for every large $N$, a configuration in $\mathcal M_r$ (free linear algebra) with $\ln C\le((3125/486)^{1/3}+\varepsilon)L\approx1.8595L$. Its verifier recomputed this and accepted it with fixes. The construction uses $\ln r\approx0.22L$. If it is correct, the stretch constant $1.9019$ is **false** in $\mathcal M_r$ as specified. In D2 the extra cost $U^2$ for linear algebra brings the same family back up to exactly $((92+26\sqrt{13})/27)^{1/3}\approx1.9019$. So 1.9019 is the right target only in $\mathcal M_r$ plus a linear-algebra charge of at least $U^2$. D2 does not contradict Theorem C: $1.21<1.86$, and (b) assumes $\ln r=o(L)$.

**Proof outline.**

1. **Lemma 3 (from Lemmas 1–2).** Put $\lambda=(1-o(1))\ell_E$.
   - Every pair of sides has $S_i+S_j\ge(1-o(1))\sqrt{2\lambda n}$.
   - If $r>k^*$, every side outside the $k^*-1$ sides of smallest $S$ has $S_j\ge(1-o(1))\sqrt{\lambda n}$. This uses Mahler's discriminant bound on $\prod_{\nu\le k^*}\hat f_{i_\nu}$.
2. **Lemma 4 (split).** Let $K$ be those $k^*-1$ sides, or all sides if $r\le k^*$. Each row-producing element is charged either to a smooth side outside $K$ (Case P) or to a pair inside $K$ (Case Q).
   - Case P: some side $j\notin K$ is smooth on more than $\pi(B_j)$ elements. The per-side (N2) bound then gives $E\,P_j>\pi(B_j)$.
   - Case Q: some pair $i,j\in K$ with $\beta_i\le\beta_j$ has $E\,P_iP_j>\pi(B_j)/k^*$.
3. **Lemma 6 (one-variable analysis).** Write $x=\ell_E/L$ and $b=\beta/L$. Both cases give $x+o(1)\ge b+\gamma\sqrt x/(3b)$, with $\gamma\to1$ in Case P and $\gamma=\sqrt2$ in Case Q. Small $x$ is ruled out first ($x\ge1/38$). AM–GM in $b$ then gives $x\ge(16\gamma^2/9)^{1/3}-o(1)$.
4. **Part (b).** Pigeonhole over all pairs, losing a factor $1/r$. Since $\ln r=o(L)$ and (a) gives $x\ge1$, Case Q with $\gamma=\sqrt2$ applies.

## 2. Model $\mathcal M_r$

1. **Polynomials.** $f_1,\dots,f_r\in\mathbb Z[x]$ are pairwise distinct, primitive and irreducible, with positive leading coefficients and $d_i\ge1$. Their homogenisations share a projective root $(m_0:m_1)$ with $\gcd(m_0,m_1,N)=1$.
2. **Box and sieved set.** Fix $t\ge2$, $s>0$ and $A$ with $\ln A\to\infty$. The box is $\{a=\sum_{j<t}a_jx^j:|a_j|\le X_j=As^{j-(t-1)/2}\}$, with every $X_j\ge1$. The sieved set $\mathcal S$ is any subset of the box, and $E=|\mathcal S|$.
3. **Heights.** $h_i=\ln M(\hat f_{i,s})$, where $\hat f_s(y)=s^{d/2}f(y/s)$. The norms are $N_i(a)=\mathrm{Res}(a,f_i)$.
4. **Norm sizes (N1$_r$) [HEURISTIC/AXIOM].** Take constants $c_1\ge0$ and $\eta_N\to0$. Set
   $$S_i:=\max\big(0,\ d_i\tilde a+(t-1)h_i\big),\qquad \tilde a:=(1-\eta_N)\ln A-c_1 .$$
   $S_i$ is the typical size of $\ln|N_i|$. It enters only through $u_i:=S_i/\beta_i$.
5. **Testing and rows.** Testing may be adaptive. $I(a)$ is the set of tested sides on which $N_i(a)\ne0$ is $B_i$-smooth, and $k(a)=|I(a)|$. Element $a$ yields at most $(k(a)-1)_+$ independent rows (a spanning star). So $R\le\sum_a(k(a)-1)_+$. A side is *active* if it lies in some $I(a)$ with $k(a)\ge2$.
6. **(N2$_r$) [HEURISTIC]; this is the problem's (N2), per side and as products.** Put $P_i:=\min\{1,\rho(u_i)e^{c_2(u_i+1)}\}$. For every $\mathcal S$ and every testing policy:
   - $\#\{a:i\in I(a)\}\le E\,P_i$;
   - $\#\{a:i,j\in I(a)\}\le E\,P_iP_j$ for $i\neq j$.

   Bounding by $E$, rather than by the number of elements actually tested, makes the axiom weaker. So it stays valid under adaptive testing.
7. **(ND) [AXIOM, not a theorem].** Success requires $R>U$, with $U\ge\sum_{i\text{ active}}\pi(B_i)$. "Rows exceed unknowns" is sufficient for a dependency; necessity is assumed. Dependencies on primes $Y\ll B$ are modelled by lowering $B_i$.
8. **Cost.** $C\ge E$. The test count does not matter for Theorem C.

**Coverage.** Dixon/QS, GNFS, SNFS, Kleinjung selection, $t>2$, and Coppersmith's MNFS (rational side first, then the algebraic sides on the survivors).

**Excluded.** Degenerate boxes ($X_j<1$), and the few-elements/huge-$r$ artefacts, through the per-side unknown count in item 7.

## 3. Lemmas and proofs

**Lemma 1 (heights).** For $f\neq x$ irreducible and primitive with positive leading coefficient, $h\ge\frac d2|\ln s|$. For $f=x$, $h=-\frac12\ln s$. Hence any $k\ge2$ distinct $f$'s have $\sum h\ge0$.

*Proof.*
- $\hat f_s=c\,s^{-d/2}\prod(y-s\alpha_u)$, so $M(\hat f_s)\ge c\,s^{-d/2}\ge s^{-d/2}$.
- Also $M(\hat f_s)\ge c\,s^{-d/2}\prod|s\alpha_u|=|f(0)|s^{d/2}\ge s^{d/2}$, since $f(0)\neq0$ for $f\neq x$.
- At most one of the polynomials is $x$. Pairing it with any $f_j\ne x$ gives $-\frac12\ln s+\frac{d_j}2|\ln s|\ge0$. ∎

**Lemma 2 (resultant and discriminant).** (a) $N\mid\mathrm{Res}(f_i,f_j)\neq0$. (b) For $k\ge2$ distinct sides with total degree $D$ and $H=\sum h_{i_\nu}$:
$$(D-1)H\ \ge\ \tfrac{k(k-1)}2\,n-\tfrac D2\ln D .$$

*Proof.*
- **(a) Nonzero.** The polynomials are coprime over $\mathbb Q$, so the resultant is nonzero.
- **(a) Divisibility.** The Sylvester adjugate gives $R_0X^{D-1},R_0Y^{D-1}\in(F_i,F_j)\mathbb Z[X,Y]$ (standard, cited from memory). Evaluating at $(m_0,m_1)$ gives $N\mid R_0m_0^{D-1}$ and $N\mid R_0m_1^{D-1}$. Since $\gcd(m_0,m_1,N)=1$, $N\mid R_0$.
- **(b) Setup.** Let $F=\prod_\nu\hat f_{i_\nu,s}$, so $M(F)=e^H$. The skew leaves resultants and discriminants unchanged: the powers of $s$ cancel, which follows by writing out the roots.
- **(b) Lower bound.** $|\mathrm{Disc}F|=\prod|\mathrm{Disc}f_{i_\nu}|\prod_{u<v}\mathrm{Res}(f_{i_u},f_{i_v})^2\ge N^{k(k-1)}$. Here each $|\mathrm{Disc}\,f|\ge1$ because irreducible polynomials are separable.
- **(b) Upper bound (Mahler 1964).** $|\mathrm{Disc}F|\le D^DM(F)^{2D-2}$. Proof: write $\mathrm{Disc}=c^{2D-2}(\det V)^2$ with $V$ the Vandermonde matrix. Divide row $u$ by $\max(1,|\gamma_u|)^{D-1}$; every entry is then at most 1 in modulus. Hadamard's inequality bounds the determinant by $D^{D/2}$.
- **(b) Conclusion.** Take logarithms of the two bounds. ∎

**Lemma 3 (pair sums and order statistic).** Assume $\ell_E<2L$ and $N$ large. Put $\xi_N=\frac{\eta_N\ln A+c_1+\ln3}{\ln A+\ln3}\to0$, $\lambda:=(1-\xi_N)\ell_E$ and $\zeta_N:=n^{-1/4}\ln n$. Then:

- for $2\le k\le\min(r,k^*)$ and distinct sides, $\sum_{\nu\le k}S_{i_\nu}\ge(1-\zeta_N)\sqrt{k(k-1)\lambda n}$;
- if $r>k^*$ and the sides are sorted with $S_{(1)}\le\dots\le S_{(r)}$, then $S_{(m)}\ge(1-\zeta_N)\sqrt{(1-1/k^*)\lambda n}$ for all $m\ge k^*$.

*Proof.*
- **Choice of $\lambda$.** The box has at most $(3A)^t$ points because $2\lfloor X_j\rfloor+1\le3X_j$ and $\sum_j(j-\frac{t-1}2)=0$. So $\ell_E\le t(\ln A+\ln3)$, hence $t\tilde a\ge(1-\xi_N)\ell_E=\lambda$. Also $\tilde a\ge1$ for large $N$.
- **Starting inequality.** Taking the maximum with 0 only increases $S$. By Lemma 1, $\sum S\ge D\tilde a+(t-1)H$ with $H\ge0$.
- **Large degree, $D\ge n^{3/4}$.** Then $\sum S\ge n^{3/4}$. On the other side, $\lambda<2L<n^{1/2}(\ln n)^{-4}$ gives $\sqrt{k(k-1)\lambda n}\le(\ln n+1)n^{3/4}(\ln n)^{-2}<n^{3/4}$.
- **Small degree, $D<n^{3/4}$.** Lemma 2(b) gives $DH\ge\frac{k(k-1)}2n-\frac38n^{3/4}\ln n\ge(1-\zeta_N)^2\frac{k(k-1)}2n$. Then AM–GM, with $\frac{t-1}t\ge\frac12$, gives
$$\sum S\ \ge\ 2\sqrt{\tfrac{t-1}{t}\,t\tilde a\cdot DH}\ \ge\ (1-\zeta_N)\sqrt{k(k-1)\lambda n}.$$
- **Order statistic.** Take the $k^*$ smallest sides: $k^*S_{(k^*)}\ge\sum_{\nu\le k^*}S_{(\nu)}$. ∎

**Lemma 4 (split; proved, uniform in $r$).** Let $K$ be all sides if $r\le k^*$, and otherwise the $k^*-1$ sides of smallest $S$. If $R>U$, then at least one of the following holds:

- **(P)** some active $j\notin K$ has $\#\{a:j\in I(a)\}>\pi(B_j)$;
- **(Q)** some active $i\ne j$ in $K$ with $\beta_i\le\beta_j$ has $\#\{a:i,j\in I(a)\}>\pi(B_j)/k^*$.

*Proof.*
- **Splitting the row count.** For $k(a)\ge2$:
$$(k(a)-1)\ \le\ |I(a)\setminus K|+(|I(a)\cap K|-1)_+ .$$
If $I(a)\cap K=\emptyset$ this is clear; otherwise it is an equality. Put $R_j=\#\{a:j\in I(a),\,k(a)\ge2\}$, which is 0 for inactive $j$, and $R_K=\sum_a(|I(a)\cap K|-1)_+$. Then $R\le\sum_{j\notin K}R_j+R_K$.
- **Case P.** If $\sum_{j\notin K}R_j>\sum_{j\notin K\text{ act}}\pi(B_j)$, some active $j$ has $R_j>\pi(B_j)$.
- **Case Q, reduction.** Otherwise $R_K>\sum_{j\in K\text{ act}}\pi(B_j)\ge0$. Every side in a set $I(a)\cap K$ of size at least 2 is active. Order $K\cap$active by $B$ (ties broken arbitrarily). Charge $a$'s $(|I(a)\cap K|-1)$ rows to the pairs (smallest element, $j$). This gives $R_K\le\sum_j\sum_{i<j}R'_{ij}$ with $R'_{ij}=\#\{a:i,j\in I(a)\}$.
- **Case Q, pigeonhole.** Some $j$ has $\sum_{i<j}R'_{ij}>\pi(B_j)$. Since $|K|\le k^*$, some $i<j$ has $R'_{ij}>\pi(B_j)/k^*$. ∎

**Lemma 5 (Dickman and primes).**
- $\rho$ is non-increasing and $\rho(u)\le1/\lfloor u\rfloor!$.
- $\ln(1/P)\ge\varphi_K(u)-c_2-1$, where $\varphi_K(u):=u\ln u-Ku$ and $K=c_2+2$.
- For $B\ge2$, $\pi(B)>B/(7\ln B)$.

*Proof.*
- **Monotonicity and factorial bound.** $u\rho(u)=\int_{u-1}^u\rho$, and $\rho'=-\rho(u-1)/u\le0$. By induction, for $u\ge m$: $\rho(u)\le\frac1u\cdot\frac1{(m-1)!}\le\frac1{m!}$.
- **Logarithmic bound for $u\ge2$.** With $m=\lfloor u\rfloor\ge u-1$: $\ln m!\ge m\ln m-m+1\ge(u-1)\ln(u-1)-u+2$. Convexity of $x\ln x$ gives $(u-1)\ln(u-1)\ge u\ln u-\ln u-1$. So $\ln m!\ge u\ln u-2u+1$.
- **Logarithmic bound for $u<2$.** The bound is negative, hence trivial.
- **Primes.** Rosser–Schoenfeld (1962, Illinois J. Math. 6, Cor. 1; cited from memory) gives $\pi(x)>x/\ln x$ for $x\ge17$. For $B<17$, $\frac{B}{7\ln B}<1\le\pi(B)$. ∎

Put $\psi_K(v):=\inf_{u\ge v}\varphi_K(u)$. It is non-decreasing, at least $-e^{K-1}$, and at least $\varphi_K(v)-e^{K-1}$, because $\varphi_K\le0$ on $[0,e^{K-1}]$. Let $K'=K+\ln2$.

**Unified inequality (★).** In both cases of Lemma 4, with $\beta=\beta_j$ and $c_3=2c_2+2+2e^{K-1}$:
$$\ell_E\ \ge\ \beta-\ln(7\beta)-\ln k^*+\psi_{K'}\!\Big(\gamma(1-\zeta_N)\tfrac{\sqrt{\lambda n}}{\beta}\Big)-c_3,$$
with $\gamma=\sqrt{1-1/k^*}$ in Case P and $\gamma=\sqrt2$ in Case Q.

*Proof.*
- **Case P.** $\pi(B_j)<EP_j$, so $\ell_E\ge\beta-\ln7\beta+\psi_K(u_j)-c_2-1$. Use $u_j\ge$ (Lemma 3)$/\beta$, the monotonicity of $\psi$, and $\psi_K\ge\psi_{K'}$.
- **Case Q.** Set $v_\nu=S_\nu/\beta_j\le u_\nu$, using $\beta_i\le\beta_j$. Then
$$\ln\frac1{P_iP_j}\ \ge\ \psi_K(v_i)+\psi_K(v_j)-2c_2-2\ \ge\ \varphi_K(v_i)+\varphi_K(v_j)-2e^{K-1}-2c_2-2 .$$
- **Combining the two sides in Case Q.** Convexity gives $v\ln v+v'\ln v'\ge w\ln(w/2)$ with $w=v_i+v_j$, so the right-hand side is at least $\varphi_{K'}(w)-c_3$. Since $w\ge(1-\zeta_N)\sqrt{2\lambda n}/\beta$ (Lemma 3 with $k=2$), this is at least $\psi_{K'}$ of that lower bound, minus $c_3$. ∎

**Lemma 6.** Assume (★) with $\gamma\in[\frac12,2]$, $\ell_E<2L$ and $N$ large. Then $\ell_E\ge\big((16\gamma^2/9)^{1/3}-o(1)\big)L$, with $o(1)$ independent of $r$.

*Proof.*
- **Step 0 ($E\ge2$).** If $E=1$, then $R\le k(a)-1<\#\text{active}\le U$, which contradicts (ND). So $\ell_E\ge\ln2$, and $\lambda\ge\ell_E/2$.
- **Step 1 (bound on $\beta$).** Use $\psi\ge-e^{K'-1}$ and $\beta-\ln7\beta\ge\beta/2-2$. Then $\beta\le2\ell_E+2\ln k^*+c_4$.
- **Step 2a (rule out $\ell_E\le(\ln\ln n)^2$).** In that case $\beta\le3(\ln\ln n)^2$, so the argument $w_0$ of $\psi$ is at least $\sqrt n/(20(\ln\ln n)^2)$. Then $\psi_{K'}(w_0)\ge w_0$, and (★) gives $\ell_E\gg(\ln\ln n)^2$, a contradiction.
- **Step 2b (rule out small $x$).** So $\beta\le3\ell_E$. Then $w_0\ge\sqrt{n/\ell_E}/25\ge n^{1/3}(\ln n)^{-1/3}/36$, hence $\ln w_0-K'\ge\frac14\ln n$. (★) gives $2\ell_E\ge\frac{\ln n}{100}\sqrt{n/\ell_E}$, so $\ell_E\ge L/38$.
- **Step 3 (the inequality in $x$ and $b$).** Now $x\in[1/38,2)$ and $b\le3x$. Then $w_0\ge n^{1/3}(\ln n)^{-1/3}/90$, so $\psi_{K'}(w_0)\ge w_0\cdot\frac13(\ln n)(1-\varepsilon_n)$ with $\varepsilon_n=3(\ln\ln n+5+K')/\ln n$. Since $\frac13(\ln n)\sqrt{\lambda n}/\beta=\sqrt{(1-\xi_N)x}\,L/(3b)$, (★) divided by $L$ reads
$$x+\delta_n\ \ge\ b+\frac{\gamma\mu_N\sqrt x}{3b},\qquad \delta_n=\frac{\ln(35L)+\ln k^*+c_3}{L},\quad \mu_N=(1-\zeta_N)(1-\xi_N)^{1/2}(1-\varepsilon_n)\to1 .$$
- **Step 4 (AM–GM in $b$).** The right-hand side is at least $2\sqrt{\gamma\mu_N\sqrt x/3}$. Since $x\ge1/38$, $x+\delta_n\le x(1+38\delta_n)$. Hence
$$x^{3/4}\ \ge\ \frac{2(\gamma\mu_N/3)^{1/2}}{1+38\delta_n},\qquad\text{i.e.}\qquad x\ \ge\ \Big(\frac{16\gamma^2\mu_N^2}{9}\Big)^{1/3}(1+38\delta_n)^{-4/3}.$$
This solves for $x$ directly, so no inequality is used in the wrong direction. ∎

**Proof of Theorem C.**
- **(a)** If $\ell_E\ge2L$ there is nothing to prove. Otherwise Lemma 4 gives (★), and Lemma 6 applies with $\gamma\ge\sqrt{1-1/k^*}\to1$. Finally $C\ge E$.
- **(b) Pigeonhole.** Order all active sides by $B$ and charge each element's rows to (smallest element of $I(a)$, $j$). Some $j$ has $\sum_{i<j}R'_{ij}>\pi(B_j)$, so some $i<j$ has $R'_{ij}>\pi(B_j)/r$.
- **(b) Conclusion.** This is (★) with $\gamma=\sqrt2$ and $\ln r$ in place of $\ln k^*$. By (a), $x\ge1$, so Step 1 gives $\beta\le2\ell_E+2\ln r+c_4\le3\ell_E$, and Steps 3–4 apply with $\delta_n=o(1)$ because $\ln r=o(L)$. ∎

**Where the constant is lost.** Case P keeps only one smoothness event. A sharper bound needs a lattice-point bound: the polynomials of degree $\le d$ with root $m$ mod $N$ form a lattice of determinant $N$, and this should limit how many sides can have $S_j$ close to $\sqrt{\lambda n}$ (GAP-L). Lemma 2(c) of D1, which its verifier checked, would raise (b) to $(64/9)^{1/3}-O(\delta)$ outside an exceptional set. That is not redone here (GAP-X).

## 4. Summary lists

**(a) Proved here, with hypotheses**
- Lemma 1, for all $s>0$.
- Lemma 2, with an affine or projective common root, for all $N$, $s$ and degrees.
- Lemma 3, for $\ell_E<2L$, $\ln A\to\infty$, $\eta_N\to0$, non-degenerate boxes and any $t\ge2$.
- Lemma 4, for any $r$.
- Lemma 5.
- Lemma 6.
- Theorem C(a), for every $N$ and any $r$.
- Theorem C(b), for $\ln r=o(L)$.

Theorem C is conditional only on the model's axioms (N1$_r$), (N2$_r$) and (ND).

**(b) GAPs and heuristics**
- (N1$_r$) and (N2$_r$) are heuristic. In particular, $u_i$ is taken from $S_i$ even for a selected subset.
- (ND) is an axiom (instruction 8).
- **GAP-U:** Remark U relies on D2's Theorem 1. It is not re-proved here, and it rests on D2's lower-bound heuristic (N2$_r^-$).
- **GAP-L:** a lattice-point bound that would improve the constant.
- **GAP-X:** the non-exceptional-$N$ improvement.
- Sharpness of $(16/9)^{1/3}$ and $(32/9)^{1/3}$: not claimed.

**(c) Literature (all cited from memory, unverified)**
- K. Mahler, *Michigan Math. J.* 11 (1964): $|\mathrm{Disc}F|\le D^DM(F)^{2D-2}$. The proof is reproduced above.
- J. Hadamard (1893): the determinant inequality.
- J. B. Rosser and L. Schoenfeld, *Illinois J. Math.* 6 (1962), Cor. 1.
- D. Coppersmith, *J. Cryptology* 6 (1993): the MNFS constant $((92+26\sqrt{13})/27)^{1/3}$.
- The Sylvester identity $\mathrm{Res}\in(f,g)$: standard.