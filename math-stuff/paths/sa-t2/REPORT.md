# sa-t2: target T2 (fixed non-CM curve, every $A>0$, unconditional) — NEGATIVE, with a sharp barrier

**Verdict.** I did **not** prove T2 unconditionally for all $A>0$, and I did **not** push the unconditional
range beyond $A<2$. Instead I prove that $A<2$ is the **exact** limit of the architecture that all
unconditional work in this run (ledger Thm D2.1; round-3 D1's confirmed C2/C5) uses: the inputs
"Hasse range + Brun–Titchmarsh fibre bound + group structure + smooth-number counting" are *consistent with
success probability exactly $1$* once $A>2$. So the best unconditional $A_0$ is $A_0=2$, and the obstruction
is not a missing estimate but a missing arithmetic input (trace equidistribution at scale $X^{1/2}$, i.e.
Lang–Trotter-type information, or GRH for the non-abelian $\mathbb Q(E[d])$).

Secondary results: (i) a short self-contained re-derivation of the best unconditional exponent
$c(A)=\tfrac1{\max(A,1)}-\tfrac12$ on $1\le A<2$ (and $c=1-\varepsilon$ for $A<1$), which improves the
ledger's accepted $c_{\mathrm{uncond}}(A)=\frac{2-\tilde A}{5\tilde A}$ by a factor $2.5$–$4.2$ (numerics
`out/barrier.log`) — this is *prior art*: it is C2/C5 of the round-3 D1 draft (rejected for scope), not in
the ledger; (ii) a proof that the obstruction is confined to the **cyclic** case, since the rank-2 part is
unconditionally controlled for *every* $A>0$ by the Weil-pairing congruence $m_1\mid p-1$; (iii) an explicit
equivalence of T2-for-all-$A$ with a smooth-group-order prime count, which is the open problem to attack.

Throughout, GRH is **not** used, and per `notes/grh-impact.md` the 2026 Dirichlet-GRH announcement cannot
discharge the round-2 D1 hypothesis ($\mathrm{Gal}(\mathbb Q(E[d])/\mathbb Q)\hookrightarrow GL_2(\mathbb Z/d)$
is non-abelian). The announcement is also only *claimed, not refereed*.

## 0. Notation and imported items

$E/\mathbb Q$ has conductor $N_E$; $X\ge\max(21,N_E+1)$ real; $\mathcal P(X)=\{p\text{ prime}:X\le p\le2X\}$;
$n_p=\#E(\mathbb F_p)$; $K\ge1$ an integer with $K\le2^s$, $s=(\log X)^A$; $S=\{q\text{ prime}:q\mid K\}$;
$\mathcal S(S)$ the $S$-units; $m(p)=\#E(\mathbb F_p)[K]=m_1(p)m_2(p)$ as in D2.4; $y=\max(s,97)$;
$\Psi(Z,y)=\#\{n\le Z: n \text{ is } y\text{-smooth}\}$. Success probability at $p$ is
$\varpi(p)=m(p)/n_p$ (and $\le$ that for the $P\ne O$ model, L2(ii)).

Imported **verbatim** from the ledger (all accepted, all unconditional): D1.5, D2.0, D2.1 (incl. its prime
compression $p_t\le y$), D2.2, D2.3, D2.4, L1, L2. Imported from round-3 `D1.verdict.md` as *prior art*
(confirmed there, **not** in the ledger, and not re-verified by me beyond what I re-derive below):
C1 (eight-model comparison, factor 9), C2, C5, C6, C7, C9.

## 1. The unconditional bound, re-derived (= C2/C5)

**Proposition 1 (Gauss + Brun–Titchmarsh; unconditional, effective).** For every $E/\mathbb Q$, every
$X\ge\max(21,N_E+1)$ and every integer $K\ge1$,
$$\Sigma(E,X;K):=\frac1{\pi(2X)-\pi(X)}\sum_{p\in\mathcal P(X)}\frac{m(p)}{n_p}\ \le\ 504\,X^{-1/2}\,\#\{d\mid K^2: d<3X\}.$$

*Proof.* $m(p)=m_1m_2$ with $m_i=\gcd(d_i,K)$ (D2.4), so $m(p)\mid K^2$ and $m(p)\mid d_1d_2=n_p$; and
$n_p>X/2$ (D2.3). Hence $\sum_p m(p)/n_p\le(2/X)\sum_p m(p)$. By Gauss, $m(p)=\sum_{d\mid m(p)}\varphi(d)$,
and $d\mid m(p)$ forces $d\mid K^2$ and $d\mid n_p<3X$. Interchanging,
$$\sum_p m(p)\le\sum_{d\mid K^2,\,d<3X}\varphi(d)\,\#\{p\in\mathcal P(X): d\mid n_p\}
\le\sum_{d\mid K^2,\,d<3X}\varphi(d)\frac{84X^{3/2}}{d\log X}\le\frac{84X^{3/2}}{\log X}\#\{d\mid K^2:d<3X\},$$
using D2.3(2) (legitimate since $p\nmid N_E$ for $p\ge X>N_E$) and $\varphi(d)\le d$. Multiply by $2/X$ and
divide by $\pi(2X)-\pi(X)>X/(3\log X)$ (D2.0): the constant is $2\cdot84\cdot3=504$. $\blacksquare$

**Theorem 1 (best unconditional range and exponent; = C5).** Let $0<A<2$ and $\varepsilon>0$. Put
$$c^{*}(A)=\begin{cases}1,&0<A<1,\\[2pt] \dfrac1A-\dfrac12=\dfrac{2-A}{2A},&1\le A<2.\end{cases}$$
There is an effective $X_0(N_E,A,\varepsilon)$ such that for all $X\ge X_0$ and all integers
$1\le K\le2^{(\log X)^A}$, $\Sigma(E,X;K)\le X^{-(c^*(A)-\varepsilon)}$. This holds for every $E/\mathbb Q$
(CM included), for $E$ and its quadratic twists, and — via C1 — for all eight averaging models (GAP: C1 is
imported, not re-verified).

*Proof.* $A<1$: $m(p)\mid K^2\le2^{2(\log X)^A}=X^{o(1)}$, so $\varpi(p)\le2m(p)/X\le X^{-1+o(1)}$
pointwise. $1\le A<2$: in Prop. 1, $d\mid K^2\Rightarrow d\in\mathcal S(S)$ with
$\prod_{q\in S}q\le K\le2^s$, so by D2.1's prime compression $\#\{d\mid K^2:d<3X\}\le\Psi(3X,y)$,
$y=\max(s,97)$. For $A>1$, D2.1 with $B=A$, $Z=3X$ gives $\Psi(3X,y)\le(3X)^{1-1/A}X^{o(1)}$; for $A=1$ the
round-3 simplex bound (D3 Lemma 3.2(1)) gives $\Psi(3X,y)\le\exp(O(u(\log\log u+2)/\log u))=X^{o(1)}$ with
$u=\log X$. Insert into Prop. 1 and absorb $X^{o(1)}$ into $X^{\varepsilon}$. $\blacksquare$

Numerical comparison with the ledger's $c_{\mathrm{uncond}}$ (`out/barrier.log`): factor $4.17$ at
$A\le1$, factor $2.5$ on $1.25\le A<2$. Theorem 1 degenerates as $A\uparrow2$ and gives nothing at $A=2$.

**Proposition 2 (the rank-2 part is free, for every $A>0$; = C6).** Let $A>0$, $\beta=\frac1{2\max(A,1)}$ and
$0<\eta\le\frac14$. Then for $X\ge X_1(N_E,A,\eta)$ effective,
$$\frac{\#\{p\in\mathcal P(X): m_1(p)>X^{\eta}\}}{\pi(2X)-\pi(X)}\le X^{-\eta\beta+o(1)}.$$

*Proof.* $m_1\mid m_2$ and $m_1m_2\mid n_p<3X$ give $m_1<\sqrt{3X}$. If $m_1>X^\eta$ there is
$d\mid m_1$, $d\in\mathcal S(S)$, with $X^\eta<d\le\sqrt{3X}$: take $d=m_1$ if $m_1\le X^{2\eta}$, a prime
factor $q>X^{\eta}$ of $m_1$ if one exists, else D2.2(2) (greedy) with $Y=X^\eta$. By D2.4(2),
$d\mid m_1\mid p-1$, so
$$\#\{p:m_1>X^\eta\}\le\sum_{d\in\mathcal S(S),\,X^\eta<d\le\sqrt{3X}}\#\{p\in[X,2X]:p\equiv1\ (d)\}
\le\sum_d\frac{2X}{\varphi(d)\log(X/d)},$$
by Brun–Titchmarsh (Montgomery–Vaughan 1973, Thm 2), valid since $d<X$. For $d\le\sqrt{3X}$ and $X$ large,
$\log(X/d)\ge0.4\log X$, and $\varphi(d)>d/(2(1+\log d))$ (D2.0), so the sum is at most
$\frac{5X}{\log X}\cdot2(1+\log3X)\sum_{d\in\mathcal S(S),d>X^\eta}\frac1d\le
\frac{11X\,(1+\log 3X)}{\log X}X^{-\eta\beta}\exp(3.42\,y^{\beta}/\beta)$ by L1(c) with $\beta\le\frac12$.
Since $A\beta\le\frac12$, $y^\beta\le\max(97,(\log X)^{1/2})$, so the exponential is $X^{o(1)}$. Divide by
$\pi(2X)-\pi(X)>X/(3\log X)$. $\blacksquare$

**Corollary 3 (localization: the hard case is cyclic and nearly-smooth).** Let $A>0$, $c\in(0,\frac12)$,
$\eta\le\frac14$. Outside a set of primes of relative size $\le X^{-\eta\beta+o(1)}$, every
$p\in\mathcal P(X)$ with $\varpi(p)>4X^{-c}$ satisfies: $m_1(p)\le X^\eta$ and $E(\mathbb F_p)$ contains a
**cyclic** subgroup of order $m_2(p)>2X^{1-c-\eta}$ all of whose prime factors are $\le y$. In particular
$n_p$ has a $y$-smooth divisor $>2X^{1-c-\eta}$.

*Proof.* $\varpi(p)\le2m_1m_2/X$ and Prop. 2; all prime factors of $m_2$ lie in $S$ (D2.4(1)), and
$q\in S\Rightarrow q\le y$ (D2.1's compression). $\blacksquare$

**Theorem 4 (what would suffice — reduction of T2 to a smooth-order count).** Suppose for some $\delta>0$,
some $A>0$ and all large $X$:
$$(\star)\qquad \#\{p\in\mathcal P(X): n_p \text{ has a } (\log X)^A\text{-smooth divisor } > X^{1-\delta}\}
\ \le\ X^{1-\delta}.$$
Then T2 holds for that $A$ with exponent $c=\min(\delta,\frac{\delta}{8\max(A,1)})-\varepsilon$: take
$\eta=\delta/2$, $c=\delta/2$ in Cor. 3; the exceptional set of Prop. 2 contributes
$X^{-\delta/(4\max(A,1))+o(1)}$, the $(\star)$-set contributes $\le X^{1-\delta}\cdot3\log X/X$ and all other
primes contribute $\le4X^{-\delta/2}$ each. $(\star)$ is exactly the input that unconditional methods cannot
currently supply for $A\ge2$ (§2), and that GRH supplies for all $A$ (round-2 D1, Thm 3.1).

## 2. Barrier: $A<2$ is the exact limit of the Hasse/Brun–Titchmarsh architecture

Every unconditional proof in this run (D2.1, Prop. 1, Thm 1, C2/C5/C7) uses only the following four facts
about the data $p\mapsto(n_p,E(\mathbb F_p))$. Call a triple $(\mathcal Q,\nu,(G_p))$ **admissible** if
$\mathcal Q=\mathcal P(X)$, $\nu:\mathcal Q\to\mathbb Z$, $G_p$ a finite abelian group with $\#G_p=\nu(p)$,
and

* (a) **range:** $X/2<\nu(p)<3X$ for all $p$  [D2.3];
* (b) **fibres:** $\#\{p:\nu(p)=n\}\le28X^{1/2}/\log X$ for every $n$  [D2.3(1)];
* (c) **divisor fibres:** $\#\{p: d\mid\nu(p)\}\le84X^{3/2}/(d\log X)$ for every $d\ge1$  [D2.3(2)];
* (d) **structure:** $G_p\cong\mathbb Z/d_1\times\mathbb Z/d_2$, $d_1\mid d_2$, $d_1\mid p-1$  [D2.4].

**Theorem 5 (consistency barrier).** For every $A>2$ there is an $X_0(A)$ such that for all $X\ge X_0(A)$
there exist an integer $K\le2^{(\log X)^A}$ and an admissible triple with
$$\frac1{|\mathcal Q|}\sum_{p\in\mathcal Q}\frac{\#G_p[K]}{\#G_p}=1 .$$
Consequently **no** statement of the form "for all admissible triples, the average is $\le X^{-c}$ with
$c=c(A)>0$" is true for $A>2$: facts (a)–(d) are strictly insufficient, for any exponent.

*Proof.* Put $y=0.6(\log X)^A$ and $K=\prod_{q\le y}q$; then $\log K=\vartheta(y)<1.02y<0.62(\log X)^A
<(\log2)(\log X)^A$, so $K<2^{(\log X)^A}$.

*Step 1 (many squarefree smooth orders in a dyadic window).* Let $k=\lfloor\log X/\log y\rfloor$ and let
$R$ be the number of primes in $(y/2,y]$. Let $T$ be the set of products of $k$ distinct primes from
$(y/2,y]$ that lie in $(X,2X]$. Choosing $k-2$ of the primes freely gives a partial product
$V\in((y/2)^{k-2},y^{k-2}]$; the achievable $V$ change by factors in $(\frac12,2]$ as one swaps a prime, so
some choice puts $V$ in the multiplicative window $[2X/y^2,X/4]$ (of width $\ge2$ once $y\ge8$), and then two
further primes $q_1,q_2\le y$ can be chosen with $q_1q_2\in(X/V,2X/V]$ (Bertrand twice). Each element of $T$
has exactly $k$ prime factors, so is produced at most $\binom k2<k^2$ times; hence
$|T|\ge\binom{R-2}{k-2}/k^2$. Numerically (`scripts/barrier.py`, `out/barrier2.log`, using the safe bounds
$\pi(x)>x/\log x$, $\pi(x)<1.26x/\log x$ and $\binom nk\ge(n/k)^k$), $\log|T|/\log X\to1-1/A$ from below and
exceeds $\frac12$ for $A>2$ once $\log X$ is large enough ($A=2.2$: $\log X\ge4.4\cdot10^5$; $A=2.5$:
$\log X\ge1.4\cdot10^3$; $A=3$: $\log X\ge371$). Fix $X_0(A)$ so that $|T|\ge X^{1/2}/20$.

*Step 2 (the triple).* Define $\nu$ by distributing $\mathcal P(X)$ over $T$ with fibres as equal as
possible, and set $G_p=\mathbb Z/1\times\mathbb Z/\nu(p)$ (cyclic). Then (a) holds since $T\subset(X,2X]$;
(d) holds with $d_1=1$. Each fibre has size $\le\lceil|\mathcal Q|/|T|\rceil\le
\lceil 1.3X/(\log X\cdot X^{1/2}/20)\rceil\le28X^{1/2}/\log X$, which is (b); and then for every $d$,
$\#\{p:d\mid\nu(p)\}\le\frac{28X^{1/2}}{\log X}\cdot\frac{2X}{d}\le\frac{84X^{3/2}}{d\log X}$, which is (c).
Finally every $n\in T$ is squarefree and $y$-smooth, hence $n\mid K$, so
$\#G_p[K]=\gcd(\nu(p),K)=\nu(p)=\#G_p$ and every term of the average equals $1$. $\blacksquare$

**Why $2$.** The threshold is the point where the Brun–Titchmarsh fibre allowance saturates the prime count:
$(\#\text{attainable smooth orders})\times(\text{primes allowed per order})
\approx X^{1-1/A}\cdot X^{1/2}\ge X\approx|\mathcal P(X)|\log X \iff A\ge2$. Equivalently, in the Hasse
picture: the orders in $T$ carry windows $W_n=[n-1-2\sqrt{2X},\,n-1+2\sqrt{2X}]$ of total length
$\approx6|T|\sqrt X$, and
$$6|T|\sqrt X\ \ge\ X\iff|T|\ge X^{1/2}/6\iff A\ge2 .$$

**Proposition 6 (covering obstruction; kills route 1 as posed).** For $A>2$ and $X\ge X_0(A)$, with $T$ as
above, $\sum_{n\in T}\#\{p\in\mathcal P(X):p\in W_n\}$ exceeds $|\mathcal P(X)|$; indeed
$\sum_{n\in T}|W_n|\ge X^{1+\delta}$ with $\delta=\frac12-\frac1A-o(1)>0$. Hence any upper bound for
$\#\{p:n_p\in T\}$ obtained by counting primes window-by-window — which is what per-order Brun–Titchmarsh,
Brun–Titchmarsh averaged over $T$, and a large sieve in the trace variable $t$ all amount to, since each
only uses the implication $n_p=n\Rightarrow p\in W_n$ (equivalently $d\mid n_p\Rightarrow p\equiv n-1\ (d)$
for some $|t|\le2\sqrt{2X}$) — is $\ge|\mathcal P(X)|$ and therefore vacuous.

*Proof.* Immediate from Step 1 and $|W_n|=4\sqrt{2X}+1$. $\blacksquare$

So **route 1 cannot work**: the deficit is not the crudeness of the per-order bound but the fact that the
windows of the attainable orders over-tile $[X,2X]$ exactly when $A\ge2$. Any gain must come from the
*joint* condition $a_p=p+1-n$, not from the congruence it implies — i.e. from Lang–Trotter-type
equidistribution of traces at scale $X^{1/2}$.

**Honest scope of Theorem 5.** (a)–(d) deliberately drop the per-$p$ Hasse *window* ($|\nu(p)-(p+1)|\le
2\sqrt{2X}$), because that is the one fact Prop. 1 and D2.1 never use. Adding it would require a model with
a $y$-smooth integer in almost every interval $[p+1-2\sqrt p,p+1+2\sqrt p]$, i.e. smooth numbers in short
intervals — itself open, so I can neither build nor exclude such a model (GAP). Theorem 5 is therefore a
barrier for the *input set*, not an unconditional impossibility statement about $E$; Proposition 6 is what
covers window-based methods. Also: the $K$ realizing the barrier is the primorial
$\prod_{q\le0.6(\log X)^A}q$ — precisely the $K$ excluded by C7(i)/(ii), so those restrictions on $K$ cannot
be relaxed inside this architecture.

**The structural reason $E$ is harder than $\mathbb G_m$.** For $\mathbb G_m$ and the torus $T_2$ the map
$p\mapsto\#\mathbb F_p^\times=p-1$ is *injective*, so the smooth-order count transfers to primes with no
loss (that is why D2 Lemma 5 is easy and unconditional for all $A$). For $E$ the fibres of $p\mapsto n_p$
are bounded only by Brun–Titchmarsh, $\le28X^{1/2}/\log X$, and Theorem 5 says that bound is exactly as
large as it can be before the statement fails.

## 3. Why the suggested unconditional substitutes for GRH fail (route 2)

Let $L_d=\mathbb Q(E[d])$, $G_d=\mathrm{Gal}(L_d/\mathbb Q)\hookrightarrow GL_2(\mathbb Z/d)$,
$n_{L_d}\le d^4$, and $\log d_{L_d}\le5d^4\log(dN_E)$ (Serre 1981 §1.4 Prop. 6, as used in round-2 D1
Lemma 2.4; citation imported, not re-checked — GAP).

1. **Unconditional effective Chebotarev does not reach the relevant $d$.** Lagarias–Odlyzko's unconditional
   theorem (1977, Thms 1.3–1.4; also Serre 1981 §2) is non-trivial only for
   $x\ge\exp(c\,n_L(\log d_L)^2)$. Here that threshold is
   $\exp\!\big(O(d^4\cdot d^8\log^2(dN_E))\big)=\exp(O(d^{12}\log^2 (dN_E)))$, so usability forces
   $d\ll(\log X)^{1/12}$. The density saving such a $d$ can give is $I_E/\varphi(d)\ge(\log X)^{-1/12}$ —
   a power of $\log X$, never a power of $X$. By Corollary 3, the primes that matter have a cyclic smooth
   subgroup of order $>X^{1-c-\eta}$, i.e. need $d$ of size $X^{\Theta(1)}$, or (after greedy extraction)
   at least $d\ge X^{\eta}$. The gap is $\exp(\Theta(\log X))$ versus $\exp(\Theta((\log X)^{1/12}))$ —
   not a constant to be optimized.
2. **Siegel-zero handling is the wrong repair.** In the Lagarias–Odlyzko error the exceptional-zero term is
   $\frac{|C|}{|G|}\mathrm{Li}(x^{\beta_0})$; removing it (Deuring–Heilbronn, Stark-type repulsion, or
   Dirichlet GRH, which here would apply only to the cyclotomic subfield $\mathbb Q(\zeta_d)\subset L_d$)
   leaves the threshold $x\ge\exp(c\,n_L(\log d_L)^2)$ untouched. That threshold, not the Siegel zero, is
   what fails. (The same is why the 2026 Dirichlet-GRH announcement is irrelevant here: the needed
   $\zeta_{L_d}$ are non-abelian — `notes/grh-impact.md`.)
3. **Serre's open-image theorem is already used and is not the bottleneck.** It provides
   $I_E=[GL_2(\hat{\mathbb Z}):\rho_E(G_{\mathbb Q})]<\infty$ (effective by Lombardo 2015), i.e. the *main
   term* $|C_d|/|G_d|\le I_E/\varphi(d)$ (round-2 D1 Lemma 2.2, unconditional). The obstruction is purely
   the error term.
4. **Sato–Tate / Deuring equidistribution cannot see the relevant frequencies.** Divisibility of $n_p$ by
   $d\approx X^{\Theta(1)}$ is a condition on $t_p$ modulo $d$, i.e. on harmonics of frequency $\approx d$ in
   the trace. Effective Sato–Tate controls finitely many symmetric-power harmonics with errors growing in
   the degree, so it gives nothing at frequency $X^{\Theta(1)}$ (reasoned expectation, not a theorem —
   GAP).
5. **Lang–Trotter upper bounds are not available in the needed form.** What Theorem 4 needs is a
   *diagonal* bound $\#\{p\in\mathcal P(X):n_p=n\}\le X^{1/2-\delta}$ for most $n\in T$ (equivalently
   $\sum_{n\in T}\#\{p:n_p=n\}\le X^{1-\delta}$). Known unconditional bounds for the fixed-trace count
   $\pi_t(x)$ are of the shape $x/(\log x)^{1+\delta}$ at best (no power saving), and the GRH bound
   $x^{4/5}$ concerns a fixed $t$, not the diagonal $t=p+1-n$ inside one Hasse window (citations not
   verified — GAP). Upper bounds being "often unconditional" does not help here: the quantity needed is
   below the Brun–Titchmarsh fibre bound, which is itself the best unconditional upper bound known for the
   diagonal count.

## 4. Why the hybrid (route 3) fails

The hybrid would handle "bad $d$" by the averaged theorem. Two independent failures.
(i) **Not sparse.** By Theorem 5 / Prop. 6 the bad $d$ are the $y$-smooth integers of size $X^{1-o(1)}$:
there are $X^{1-1/A}$ of them, which for $A>2$ is *more* than $X^{1/2}$, the number Brun–Titchmarsh can
absorb. There is no sparse exceptional set to quarantine; the exceptional set is the whole hard case.
(ii) **The averaged theorem says nothing about one curve.** Round-3 Thm 4.1 bounds an average over
$\asymp p^2$ pairs $(a,b)$; a fixed $E/\mathbb Q$ contributes one pair, of weight $p^{-2}$. Multiplying the
bound $X^{-1/\max(A,1)}$ by the number of curves gives $X^{2-1/\max(A,1)}\gg1$: vacuous for a fixed curve, by
the same amount for every $A$.

## 5. Adversarial pass (own; no second family available)

`agy -p "/usage"` reports both pools at 0% (Gemini weekly resets 2026-12-12, Claude/GPT 2026-12-11), so
**no independent-family critique was possible**; per AGENT_BRIEF I ran my own, assuming each step wrong until
checked. What it changed:

1. *First numeric run was wrong.* `out/barrier.log` computes $\log\binom{R-2}{k-2}$ via `lgamma` and loses
   all precision for $R\sim10^{30}$ (spurious $-0.0000$ exponents at large $\log X$). Re-run
   (`out/barrier2.log`) with the safe lower bound $\binom nk\ge(n/k)^k$ and rigorous $\pi$ bounds; the
   exponents then increase monotonically to $1-1/A$, as they must. The reported thresholds come from the
   safe version only. (The first log is kept because its exponent-comparison table is unaffected.)
2. *Attempted "strictly beyond $A<2$" routes, all refuted, listed so they are not retried:*
   (i) using $m_1\mid p-1$ — gives Prop. 2, a power saving for every $A$, but the barrier model has
   $m_1=1$, so it cannot extend the range; (ii) replacing the per-order bound by a count of attainable
   $n=km$ with $m>X^\theta$ and L1(c) — yields the condition $\theta\beta>\frac12$ with $\beta<1/A$, i.e.
   $\theta>A/2$, impossible for $A\ge2$ since $\theta\le1$: the same barrier in different coordinates;
   (iii) moment/Markov bounds on $\Omega(n_p)$ sifted by primes $q\le(\log X)^{1/12}$ (the Chebotarev-usable
   range) — the smooth $n_p$ may be built entirely of primes in $((\log X)^{1/12},y]$, so no contradiction
   arises; (iv) dyadic re-decomposition of $\sum_p m(p)$ — dominated by the top dyadic block, no gain.
3. *Checked for self-reference / circularity* in Prop. 1 and Theorem 5: Prop. 1 uses only (a)–(d) plus Gauss
   and D2.0; Theorem 5's model satisfies (a)–(d) and nothing in Prop. 1's proof is violated — consistent, as
   it must be, since Prop. 1 applied to the model gives $504X^{-1/2}|T|\ge1$ exactly when $|T|\ge X^{1/2}/504$.
   This double-check is the sharpest confirmation that the calibration of Theorem 5 is right.
4. *Scope creep checked:* Theorem 5 is **not** a claim that T2 is false, nor that no unconditional proof
   exists; §2's "Honest scope" paragraph states what it does and does not exclude. I deliberately did not
   repeat round-3 D1's overstated "any argument using only Hasse + group structure" wording (flagged MINOR-6
   in `runs/torsion/round_3/D1.verdict.md`); my statement quantifies over an explicit model class.
5. *Constants re-derived by hand:* $2\cdot84\cdot3=504$ (Prop. 1); $\vartheta(y)<1.02y$ and
   $0.612<\log2=0.693$ (Thm 5 Step 0); fibre bound $\lceil1.3X/(\log X\cdot X^{1/2}/20)\rceil\le
   28X^{1/2}/\log X$ (needs $26\le28$, holds); $28\cdot2=56\le84$ (axiom (c)).
6. *Unverified imports* are marked GAP above: C1 (eight models), Serre 1981 Prop. 6 discriminant bound,
   Lagarias–Odlyzko threshold shape, Lang–Trotter literature, Sato–Tate frequency heuristic, D2.1/D2.3/D2.4
   (ledger-accepted, used verbatim).

## 6. Recommendation for the next round

Do not re-attempt T2 for $A\ge2$ with order-counting. The single statement to attack is $(\star)$ of
Theorem 4 — "for a fixed non-CM $E/\mathbb Q$, the number of $p\in[X,2X]$ with a $(\log X)^A$-smooth divisor
of $\#E(\mathbb F_p)$ exceeding $X^{1-\delta}$ is $\le X^{1-\delta}$" — which is a Lang–Trotter-strength
statement about fibres of $p\mapsto\#E(\mathbb F_p)$. If the project needs a *barrier* rather than a
theorem, Theorem 5 plus the averaged sharp result (round-3 Thm 4.1) is already a defensible package: the
ECM/torsion wall is unconditional and sharp on average over curves, and for a fixed curve it is
unconditional exactly for $A<2$, with a proof that $2$ is not an artefact of the estimates.

## CLAIMED RESULTS

1. **Target T2 is NOT proved** unconditionally for all $A>0$, and the unconditional range is **not**
   extended beyond $A<2$. Best unconditional $A_0=2$.
2. **Proposition 1** (re-derivation, unconditional, effective, constant $504$): $\Sigma(E,X;K)\le
   504X^{-1/2}\#\{d\mid K^2:d<3X\}$ for every $E/\mathbb Q$, $X\ge\max(21,N_E+1)$. Prior art: C2 of
   `runs/torsion/round_3/D1.verdict.md` (confirmed there, absent from the ledger); my proof is independent.
3. **Theorem 1** (= C5, independently re-derived): unconditional T2 for $0<A<2$ with exponent
   $c^*(A)=1$ ($A<1$), $\frac1A-\frac12$ ($1\le A<2$), effective; improves the ledger's accepted
   $c_{\mathrm{uncond}}(A)=\frac{2-\tilde A}{5\tilde A}$ by $2.5$–$4.2\times$.
4. **Proposition 2** (= C6, independently re-derived) and **Corollary 3** (new as stated): for every $A>0$
   the rank-2 part is unconditionally negligible (saving $X^{-\eta/(2\max(A,1))+o(1)}$) via the Weil-pairing
   congruence $m_1\mid p-1$; hence the whole obstruction is the **cyclic, nearly-$y$-smooth** case.
5. **Theorem 4** (new): T2 for a given $A$ follows from the smooth-group-order count $(\star)$, with an
   explicit exponent. This is the precise missing input.
6. **Theorem 5 (new; the main contribution).** For every $A>2$ and all $X\ge X_0(A)$ there is an
   admissible triple — satisfying the Hasse range, both Brun–Titchmarsh fibre bounds, and the
   group-structure/Weil constraints — and a $K\le2^{(\log X)^A}$ with average success probability exactly
   $1$. Hence facts (a)–(d), the entire input set of D2.1 / Prop. 1 / C2 / C5, are insufficient for **any**
   positive exponent once $A>2$. $A=2$ is the saturation point
   $(\#\text{smooth orders})\times(\text{BT fibre allowance})=X^{1-1/A}\cdot X^{1/2}\approx X$.
   *Scope:* a barrier for that input set, not an impossibility theorem; the per-$p$ Hasse window is
   excluded from (a)–(d) because no unconditional proof in this run uses it (GAP: adding it needs smooth
   numbers in short intervals, open).
7. **Proposition 6 (new):** for $A>2$ the Hasse windows of the attainable smooth orders have total length
   $\ge X^{1+\delta}$, $\delta=\frac12-\frac1A-o(1)$, so every window-based count (per-order
   Brun–Titchmarsh, averaged Brun–Titchmarsh over $T$, large sieve in $t$) is vacuous. **Route 1 cannot
   work as posed.**
8. **Route 2 refuted quantitatively (§3):** unconditional effective Chebotarev in $\mathbb Q(E[d])$ is
   usable only for $d\ll(\log X)^{1/12}$ (from $n_L\le d^4$, $\log d_L\le5d^4\log(dN_E)$ and the threshold
   $x\ge\exp(cn_L(\log d_L)^2)$), giving at best a $(\log X)^{-1/12}$ saving, whereas Corollary 3 needs
   $d\ge X^{\eta}$; Siegel-zero removal does not touch that threshold; Serre's open-image theorem bounds
   only the main term. **Route 3 refuted (§4):** the bad set is not sparse, and the averaged theorem is
   vacuous for a single curve by a factor $X^{2-1/\max(A,1)}$.
9. **No independent-family verification was possible** (both `agy` pools at 0% until 2026-12-11/12); §5 is
   my own adversarial pass, which corrected one numerical error and refuted four extension attempts.
10. GRH is nowhere used; the 2026 Dirichlet-GRH announcement remains inapplicable (non-abelian
    $\mathbb Q(E[d])$) and in any case unrefereed.
