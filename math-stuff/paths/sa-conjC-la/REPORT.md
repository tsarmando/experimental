# conjC round 3, direction D1 — charging linear algebra in the $r$-ring sieve model

Branch `prove/sa-conjC-la`. Builds on `runs/conjC/round_1/D3.draft.md` (model $\mathcal{M}_r$,
Theorems C1/C2) and `runs/conjC/round_2/D2.draft.md` (in-model construction with
$c_* = (3125/486)^{1/3}$). Scripts: `scripts/la_lower.py`, `scripts/la_upper.py`,
`scripts/la_upper2.py`, `scripts/la_upper3.py`; logs in `out/`.

Throughout $n = \ln N$, $L := n^{1/3}(\ln n)^{2/3}$, and "constant $c$" means
$\ln\mathrm{Cost} = (c + o(1))L$, i.e. $\mathrm{Cost} = L_N[1/3, c]$.

---

## 0. Headline

| | all $N$ | non-exceptional $N$ | in-model construction |
|---|---|---|---|
| $\mathcal{M}_r$ as specified ($\omega = 1$) | $0.961500$ | $1.211414$ | $1.859536$ |
| $\mathcal{M}_r^{\omega}$, any $\omega \in [1,2]$ | $0.961500$ | $1.211414$ | $\le 1.901884$, $=$ only at $\omega = 2$ |
| $\mathcal{M}_r^{\omega=2}$ (realistic) | $0.961500$ | $1.211414$ | $1.901883612\ldots$ |
| $\mathcal{M}_r^{\omega=3}$ (dense elimination) | $1.040042$ | $1.310371$ | $2.037884$ |

1. **Charging linear algebra does not improve either lower bound for any $\omega \le 2$** — and
   $\omega = 2$ is the realistic charge. The all-$N$ constant stays at $(8/9)^{1/3} = 0.961500$ and the
   non-exceptional one at $(16/9)^{1/3} = 1.211414$. The reason is structural, not a weakness of the
   argument: the lower bound's own extremal parameters already satisfy $\pi(B)^2 \asymp E$ (the classical
   NFS sieving/linear-algebra balance), so a $U^2$ charge is free exactly at the optimum. Improvement
   begins only at $\omega > 2$, where the constant is $\big(\alpha^2\omega^4/(9(\omega-1)^2)\big)^{1/3}$.
2. **The model becomes faithful at $\omega = 2$, exactly.** The round-2 construction's constant rises from
   $(3125/486)^{1/3} = 1.859536$ to exactly
   $$c_{\mathrm{C}} = \Big(\tfrac{92+26\sqrt{13}}{27}\Big)^{1/3} = 1.9018836118\ldots,$$
   Coppersmith's MNFS constant, with exact rational-in-$\sqrt{13}$ optimal parameters. It is strictly
   below $c_{\mathrm{C}}$ for every $\omega < 2$ and strictly above for every $\omega > 2$. So $\omega = 2$
   is the unique exponent at which this model neither beats nor overcharges the real algorithm.
3. **Consequence for the stretch goal.** In $\mathcal{M}_r^{\omega}$ with $\omega < 2$ the target
   $c \ge 1.9019$ remains *refuted*. At $\omega = 2$ it is no longer refuted — it is *exactly tight*: a
   lower bound of $c_{\mathrm{C}} + \delta$ would be false, and $c_{\mathrm{C}}$ itself is now the
   correctly calibrated target. It is still unproved; the gap is $1.2114 \to 1.9019$.
4. **The $\alpha = 1/3$ exponent statement is unaffected**, and for a trivial monotonicity reason
   (Lemma LA-0). Confirmed, not corrected.

---

## 1. The extended model $\mathcal{M}_r^{\omega}$

$\mathcal{M}_r^{\omega}$ is $\mathcal{M}_r$ of `D3.draft.md` §1 with the cost clause of
**(N3$_r$)** replaced by

> **(N3$_r^\omega$) Testing, relations, unknowns, and cost.** As in (N3$_r$), with
> $$U := \sum_{i \in I_{\mathrm{act}}} \pi(B_i), \qquad
>   \mathrm{Cost} \;\ge\; E \;+\; \sum_{a \in \mathcal{A}} k(a) \;+\; U^{\omega},$$
> for a fixed sparse-matrix exponent $\omega \ge 1$. ($I_{\mathrm{act}}$ as in `D2.draft.md`: the sides
> carrying at least one relation. $R_{\mathrm{tot}} > U$ is unchanged.)

Nothing else changes: the polynomial/height axioms, **(N1$_r$)**, **(N2$_r$)** and the relation rule are
untouched, so every Diophantine and analytic lemma of D3 and D2 (D3 Prop. 1, Lemmas 1–5; D2 Lemmas 1–5)
applies verbatim. $\mathcal{M}_r^{1}$ is the old model up to the $o(L)$ scale, since
$\mathrm{Cost} > E + U$ already held there.

**Lemma LA-0 (monotonicity).** *For $\omega' \ge \omega \ge 1$, the cost of any configuration in
$\mathcal{M}_r^{\omega'}$ is at least its cost in $\mathcal{M}_r^{\omega}$. Hence every lower bound proved
in $\mathcal{M}_r^{\omega}$ holds in $\mathcal{M}_r^{\omega'}$, and in particular Theorems C1 and C2 hold
verbatim in $\mathcal{M}_r^{\omega}$ for every $\omega \ge 1$.*

*Proof.* $U \ge \pi(B_{i}) \ge \pi(2) = 1$ for any active $i$, so $U^{\omega'} \ge U^{\omega}$. $\blacksquare$

So the extension can only help; §2 determines by how much.

### 1.1 Which $\omega$ is realistic — and a correction

The task brief states that $\omega = 2$ is dense Gaussian elimination and that block Lanczos/Wiedemann
corresponds to $\omega \approx 1 + o(1)$. **Both halves of that are wrong, and the correct picture happens
to matter for the conclusions.** Let $U$ be the matrix dimension and $w$ the average number of nonzero
entries per row.

- **Dense elimination: $\omega = 3$.** Gaussian elimination on a $U \times U$ matrix over
  $\mathbb{F}_2$ costs $\Theta(U^3)$ bit operations (word-level bitslicing saves a constant factor only);
  with fast matrix multiplication it is $U^{\theta}$, $\theta \approx 2.37$, still $> 2$.
- **Sparse iterative methods: $\omega = 2$.** Wiedemann's and Montgomery's algorithms perform $O(U)$
  matrix–vector products, each costing $\Theta(Uw)$, for a total of $\Theta(U^2 w)$ — see
  D. Wiedemann, *Solving sparse linear equations over finite fields*, IEEE Trans. Inform. Theory **32**
  (1986), 54–62; D. Coppersmith, *Solving homogeneous linear equations over GF(2) via block Wiedemann
  algorithm*, Math. Comp. **62** (1994), 333–350; P. Montgomery, *A block Lanczos algorithm for finding
  dependencies over GF(2)*, EUROCRYPT '95, LNCS 921, 106–120. In NFS the row weight is
  $w = O(u + \log N/\log B) = O\big((n/\ln n)^{1/3}\big)$, so $\ln w = O(\ln n) = o(L)$ and
  $U^2 w = U^{2 + o(1)}$: at the resolution of the $L_N[1/3,c]$ constant, sparse linear algebra is
  **exactly** $\omega = 2$. This is what "sparse" buys — the drop from $3$ to $2$, not from $2$ to $1$.
- **$\omega = 1$ is the information-theoretic floor, not an algorithm.** Merely reading the matrix costs
  $Uw = U^{1+o(1)}$. No method is known with exponent $< 2$ for finding an $\mathbb{F}_2$ kernel vector of
  a sparse $U \times U$ matrix.

Accordingly: **$\omega = 1$ is the honest choice for a lower-bound model** (it assumes only that the
algorithm looks at its matrix) and **$\omega = 2$ is the honest choice when testing the model against a
real algorithm**. We treat all of $[1,2]$, plus $\omega = 3$ for reference. Both of our main results are
stated per-$\omega$.

---

## 2. The revised lower bound

**Theorem LA-1.** *Fix $\omega \ge 1$ and $\alpha \in (0,1]$, and put*
$$V_A(\alpha) := \Big(\tfrac{16\alpha^2}{9}\Big)^{1/3}, \qquad
  V_B(\omega,\alpha) := \Big(\tfrac{\alpha^2 \omega^4}{9(\omega-1)^2}\Big)^{1/3} \;\; (\omega > 1),
  \qquad c_{\mathrm{LB}}(\omega,\alpha) := \begin{cases} V_A(\alpha), & 1 \le \omega \le 2,\\
  V_B(\omega,\alpha), & \omega \ge 2.\end{cases}$$
*Then every algorithm in $\mathcal{M}_r^{\omega}$ (arbitrary $r = r(N) \ge 2$, $t \ge 2$, skew $s$,
per-side $B_i$, adaptive testing) satisfies*
$$\ln \mathrm{Cost} \;\ge\; \big(c_{\mathrm{LB}}(\omega,\alpha) - o(1)\big)\, n^{1/3}(\ln n)^{2/3}$$
*with $\alpha = 1/\sqrt{2}$ for all $N$, and with $\alpha = \sqrt{1-\varepsilon/2}$ for
$N \in [X,2X]\setminus\mathcal{E}_\varepsilon(X)$ and $t = o(n^{1/6}(\ln n)^{1/3})$ ($\mathcal{E}_\varepsilon$
and $|\mathcal{E}_\varepsilon(X)| \le X^{1-\varepsilon/2}$ as in D3 Lemma 3).*

*Numerically:* $c_{\mathrm{LB}} = (8/9)^{1/3} = 0.961500$ for all $N$ and every $\omega \in [1,2]$;
$(16/9)^{1/3} = 1.211414$ off the exceptional set, same range of $\omega$. At $\omega = 3$:
$(9/8)^{1/3} = 1.040042$ and $(9/4)^{1/3} = 1.310371$. $V_B$ is continuous at $\omega = 2$
($V_B(2,\alpha) = V_A(\alpha)$) and $V_B(\omega,\alpha) \ge V_A(\alpha)$ for all $\omega > 1$ with
equality **only** at $\omega = 2$, since $\omega^4/(\omega-1)^2 \ge 16 \iff (\omega-2)^2 \ge 0$.

### Proof

*Steps 1–2 are inherited unchanged from D3/D2; Steps 3–5 are new.*

**Step 1 (pigeonhole and norm size).** Exactly as in the proof of D3 Theorems C1/C2 (equivalently D2
Theorem 2): ordering the active sides by their **(N1$_r$)** thresholds $S_i$ and using the pointwise bound
$\max(0,|I(a)|-1) \le \sum_{i \ne i_0} Y_i(a)$ with $i_0$ the minimal-$S_i$ active side, together with
$R_{\mathrm{tot}} > U \ge \sum_{i \in I_{\mathrm{act}}} \pi(B_i)$, there is an **active** side $i^*\ne i_0$
with
$$\#\{a : N_{i^*}(a) \ne 0 \text{ is } B_{i^*}\text{-smooth}\} \;>\; \pi(B_{i^*}),
\qquad S_{i^*} \;\ge\; \tfrac{1}{2}\big(S_{i_0}+S_{i^*}\big) \;\ge\; (\alpha - o(1))\sqrt{e\,n},$$
with $\alpha = 1/\sqrt2$ unconditionally (D3 Lemma 4(1)) and $\alpha = \sqrt{1-\varepsilon/2}$ off the
exceptional set (D3 Lemma 4(2)). `GAP:` *inherited.* The Diophantine inputs (D3 Prop. 1, Lemmas 1–4 /
D2 Lemmas 3–5) are **not** re-derived here; they are unchanged by (N3$_r^\omega$) because they involve no
cost accounting, and they were spot-checked in `notes/spotcheck-conjC-r1.md` and `-r2.md`. Their
hypotheses still hold: D3 Lemma 4(1) needs $e \le 2L$, which is available because we may assume
$\ln\mathrm{Cost} < 2L$ (all constants claimed are $< 2$) and $\mathrm{Cost} \ge E$; D3 Lemma 4(2) needs
$e \ge \frac12 L$, which follows from Theorem C1 via Lemma LA-0.

**Step 2 (Dickman).** Write $\beta := \beta_{i^*}$, $u := S_{i^*}/\beta$. By **(N2$_r$)** with
$J = \{i^*\}$, $\pi(B_{i^*}) < E\,\rho(u)e^{C_2(u+1)}$, so by D3 Lemma 5(1) and Rosser–Schoenfeld
($\ln\pi(B) \ge \beta - \ln\beta - O(1)$),
$$e \;\ge\; \beta + u \ln u - O(u) - o(L).$$
As in D3 Lemma 5(2), $\beta = \Theta(L)$ and $u = \Theta\big((n/\ln n)^{1/3}\big)$ in the relevant range
(see Step 4), whence $\ln u = \big(\tfrac13 - o(1)\big)\ln n$ and
$$e \;\ge\; \beta + \Big(\tfrac13 - o(1)\Big)\frac{S_{i^*}}{\beta}\,\ln n \;-\; o(L). \tag{2.1}$$

**Step 3 (the new cost inequality).** $i^*$ is active, so $U \ge \pi(B_{i^*})$ and (N3$_r^\omega$) gives
$$\ln\mathrm{Cost} \;\ge\; \max\big(e,\; \omega \ln \pi(B_{i^*})\big)
\;\ge\; \max\big(e,\; \omega\beta - o(L)\big), \tag{3.1}$$
using $\ln\pi(B) \ge \beta - \ln\beta - O(1) = \beta - o(L)$ when $\beta \to \infty$, and
$\omega\beta = O(1) = o(L)$ otherwise.

**Step 4 (normalisation).** Put $C := \ln\mathrm{Cost}/L$, $x := e/L$, $b := \beta/L$. We may assume
$C < 2$. Then $x \le C < 2$ and, by (3.1), $b \le C/\omega + o(1) < 2$. Since
$S_{i^*} \ge (\alpha-o(1))\sqrt{en} = (\alpha-o(1))\sqrt{x}\,n^{2/3}(\ln n)^{1/3}$,
$$\Big(\tfrac13\Big)\frac{S_{i^*}}{\beta}\ln n \;\ge\; \Big(\frac{\alpha\sqrt{x}}{3b} - o(1)\Big)
\frac{n^{2/3}(\ln n)^{4/3}}{L} \;=\; \Big(\frac{\alpha\sqrt{x}}{3b} - o(1)\Big) L ,$$
so (2.1), (3.1) become
$$x \;\ge\; b + \frac{\alpha\sqrt{x}}{3b} - o(1), \qquad C \ge x - o(1), \qquad C \ge \omega b - o(1).
\tag{4.1}$$
(The $\beta = \Theta(L)$, $u = \Theta((n/\ln n)^{1/3})$ claims used in Step 2 follow from (4.1): the first
inequality forces $b \ge \alpha/(3\sqrt{x}) \ge \alpha/(3\sqrt2)$, and $b \le 2$; hence
$u = S_{i^*}/\beta = \Theta(\sqrt{x}\,n^{2/3}(\ln n)^{1/3}/L) = \Theta((n/\ln n)^{1/3})$.)

**Step 5 (the two-variable programme).** It remains to show
$$\inf\Big\{\max(x,\omega b) \;:\; x,b>0,\; x \ge b + \tfrac{\alpha\sqrt x}{3b}\Big\}
\;=\; c_{\mathrm{LB}}(\omega,\alpha). \tag{5.1}$$
Fix $x$ and set $K(x) := \alpha\sqrt{x}/3$. A feasible $b$ exists iff $\min_b (b+K/b) = 2\sqrt K \le x$,
i.e. iff $4K(x) \le x^2$, i.e. iff $x^{3/2} \ge 4\alpha/3$, i.e. iff $x \ge (4\alpha/3)^{2/3} = V_A$; and
then $b$ ranges over $[b_-(x), b_+(x)]$, the roots of $b^2 - xb + K(x) = 0$, with
$b_-b_+ = K$, $b_-+b_+ = x$. Since $\max(x,\omega b)$ is nondecreasing in $b$,
$$\inf_b \max(x,\omega b) = \max\big(x, \omega b_-(x)\big),$$
and (5.1) reduces to minimising $\Psi(x) := \max(x,\omega b_-(x))$ over $x \ge V_A$.

$b_-$ is strictly decreasing on $[V_A,\infty)$: implicitly differentiating $b^2 - xb + K(x) = 0$ on the
lower branch, where $\partial_b = 2b-x < 0$, gives
$b_-'(x) = \big(b_- - \tfrac{\alpha}{6\sqrt x}\big)/(2b_- - x)$, and
$b_- = K/b_+ > \alpha\sqrt x/(3x) = \alpha/(3\sqrt x) > \alpha/(6\sqrt x)$, so the numerator is positive
and the denominator negative. At $x = V_A$ the discriminant vanishes, so $b_-(V_A) = V_A/2$.

- If $\omega \le 2$: $\Psi(V_A) = \max(V_A, \omega V_A/2) = V_A$, while $\Psi(x) \ge x > V_A$ for
  $x > V_A$. Hence $\min\Psi = V_A$, attained at $x = V_A$, $b = V_A/2$. **The linear-algebra term is
  inactive at the optimum.**
- If $\omega > 2$: $\Psi(V_A) = \omega V_A/2 > V_A$, and $\Psi$ is the maximum of a strictly increasing
  and a strictly decreasing continuous function, with $\omega b_-(x) \to 0 < x$ as $x \to \infty$; so
  $\min\Psi$ is attained at the unique crossing $x = \omega b_-(x)$. There $b_- = x/\omega$,
  $b_+ = x(\omega-1)/\omega$, and $b_-b_+ = K(x)$ reads
  $x^2(\omega-1)/\omega^2 = \alpha\sqrt x/3$, i.e. $x^{3/2} = \alpha\omega^2/(3(\omega-1))$, i.e.
  $x = V_B(\omega,\alpha)$. Hence $\min\Psi = V_B$.

Combining with (4.1) gives $C \ge c_{\mathrm{LB}}(\omega,\alpha) - o(1)$. $\blacksquare$

Numerically confirmed by brute-force minimisation of (5.1) in `scripts/la_lower.py`
(`out/la_lower.log`): closed form and numerics agree to $5\cdot 10^{-7}$ relative at every
$\omega \in \{1, 1.25, 1.5, 1.75, 1.9, 2, 2.1, 2.25, 2.5, 3, 3.5\}$ and both $\alpha$.

### 2.1 Why the bound does not move for $\omega \le 2$, and what would move it

The optimum in Step 5 for $\omega \le 2$ sits at $b = x/2$, i.e. $\beta_{i^*} = e/2$, i.e.
$\pi(B_{i^*})^2 \asymp E$: **the lower bound's extremal configuration already balances sieving against
quadratic linear algebra.** This is the classical NFS balance, so a $U^2$ charge is exactly free there.
Nothing is lost and nothing is gained; $\omega = 2$ is the precise threshold.

The reason the bound cannot exploit the many-ring structure is that Step 1 discards all but one side:
the proof only ever uses $U \ge \pi(B_{i^*})$, whereas the construction of §3 has
$\ln U = \gamma + \beta_1$ with $\gamma = \ln V / L > 0$. Charging $\omega(\ln r + \min_i \beta_i)$ is not
available, because the model must cover $r = 2$. **The identified route to the $1.2114 \to 1.9019$ gap is
therefore: prove that harvesting $\gg 1$ relations per sieved element forces $\ln U \gg \beta_{i^*}$** —
i.e. convert "many rings" into "many unknowns" inside the lower bound. We have no such argument.

---

## 3. The construction with linear algebra charged

We re-optimise the *same* configuration family as `D2.draft.md` Theorem 1 (so every unconditional
ingredient — the Eisenstein family of D2 Lemma 3, pairwise distinctness, irreducibility,
$f_i(m)\equiv 0 \bmod N$, (N1$_r$), the norm bounds of D2 Lemma 4 — is unchanged), charging $U^{\omega}$.

### 3.1 The programme

With $t = 2$, $s = 1$, $c_0 := \ln|\mathcal{B}^*|/L$ (so $\ln A = \tfrac{c_0}{2}L$),
$d \sim \delta (n/\ln n)^{1/3}$, $\beta_0 := \ln B_1/L$ (linear side $f_1 = x-m$),
$\beta_1 := \ln B_i/L$ and $\gamma := \ln V/L \ge 0$ for the $V$ degree-$d$ sides, put
$$P_1 := \frac{1}{3\delta\beta_0}, \qquad \mu := \frac{\delta c_0}{2} + \frac{1}{\delta},
  \qquad P_2 := \frac{\mu}{3\beta_1},$$
the two per-side Dickman exponent losses. Two-stage testing gives
$$\ln\mathrm{cost}/L = \max\big(c_0,\; \gamma + c_0 - P_1,\; \omega\, \Upsilon\big),\quad
  \Upsilon := \max(\beta_0,\, \gamma+\beta_1) = \ln U/L, \quad
  R/L = \gamma + c_0 - P_1 - P_2,$$
and success requires $R > U$. Minimising $c := \ln\mathrm{cost}/L$ subject to $c_0 \le c$,
$\gamma + c_0 - P_1 \le c$, $\omega\Upsilon \le c$, $R \ge \beta_0$ and $R \ge \gamma+\beta_1$ defines
$c_{\mathrm{UB}}(\omega)$. At $\omega = 1$ this is exactly D2's programme, whose optimum is
$$c_* = (3125/486)^{1/3} = 1.859536, \quad c_0 = c,\;\; \beta_0 = \tfrac35 c,\;\;
\beta_1 = \tfrac{12}{25}c,\;\; \gamma = \tfrac{3}{25}c,\;\; \delta = \sqrt{10/(3c)},$$
which we reproduced independently (`scripts/la_upper2.py`, agreement to $3\cdot 10^{-11}$).

### 3.2 The first breakpoint: $\omega = 5/3$

**Proposition LA-2a.** *$c_{\mathrm{UB}}(\omega) = (3125/486)^{1/3} = 1.859536$ for every
$1 \le \omega \le 5/3$, with the same optimal parameters.*

*Proof.* At D2's optimum $\beta_0 = \tfrac35 c$ and $\gamma + \beta_1 = \tfrac{3}{25}c+\tfrac{12}{25}c
= \tfrac35 c$, so $\Upsilon = \tfrac35 c$ and the new constraint $\omega\Upsilon \le c$ reads
$\tfrac35\omega \le 1$, i.e. $\omega \le 5/3$. For such $\omega$ the point is still feasible, and
$c_{\mathrm{UB}}$ cannot be smaller than $c_*$ by Lemma LA-0. $\blacksquare$

So the round-2 construction was sitting at $U^{5/3} = \mathrm{Cost}$, not $U^{2} = \mathrm{Cost}$: it
undercharged its linear algebra by the exponent $1/3$, and that — nothing else — is why it beat
Coppersmith. **The stretch goal $c \ge 1.9019$ stays refuted for every $\omega \le 5/3$.**

### 3.3 The $\omega = 2$ value is exactly Coppersmith's constant

**Theorem LA-2b.** *For $\omega$ in the range where the stage-2 testing constraint is slack (numerically
$\omega \ge \omega_1 = 1.780776\ldots$, see §3.4), the optimum has $c_0 = c$,
$\beta_0 = \gamma+\beta_1 = c/\omega$, $R = \gamma+\beta_1$, and, writing $\psi := \beta_1/c$,*
$$c^3 \;=\; \frac{2}{9}\cdot\frac{\omega\psi+1}{\psi^2(1-\psi)^2}, \qquad
  \psi = \text{the positive root of } \; 3\omega\psi^2 + (4-\omega)\psi - 2 = 0,
  \qquad \delta^2 = \frac{2(\omega\psi+1)}{c}. $$
*At $\omega = 2$: $\psi = \tfrac{\sqrt{13}-1}{6}$, $\gamma/c = \tfrac12-\psi = \tfrac{4-\sqrt{13}}{6}$,
$\beta_0/c = \tfrac12$, and*
$$c_{\mathrm{UB}}(2) \;=\; \Big(\frac{92+26\sqrt{13}}{27}\Big)^{1/3} \;=\; 1.9018836118\ldots$$

*Proof.* Set $c_0 = c$, $\beta_0 = c/\omega$, $\gamma + \beta_1 = c/\omega$, $\beta_1 = \psi c$,
$\gamma = (1/\omega - \psi)c$. Then $P_1 = \omega/(3\delta c)$, $\mu = \delta c/2 + 1/\delta$,
$P_2 = \mu/(3\psi c)$. Both relation constraints coincide ($\beta_0 = \gamma+\beta_1$) and read
$\gamma + c - P_1 - P_2 \ge \gamma + \beta_1$, i.e.
$$c(1-\psi) \;\ge\; \frac{\omega}{3\delta c} + \frac{\delta}{6\psi} + \frac{1}{3\delta\psi c}
\;=\; \frac{1}{3\delta c}\Big(\omega + \frac1\psi\Big) + \frac{\delta}{6\psi}.$$
AM–GM over $\delta > 0$ minimises the right side at $\delta^2 = 2(\omega\psi+1)/c$, with value
$2\sqrt{\tfrac{\omega\psi+1}{18 c\,\psi^2}} = \tfrac{\sqrt2}{3}\cdot\tfrac{\sqrt{\omega\psi+1}}{\psi\sqrt c}$.
Hence $c^{3/2}\psi(1-\psi) \ge \tfrac{\sqrt2}{3}\sqrt{\omega\psi+1}$, i.e.
$c^3 \ge \tfrac29 (\omega\psi+1)/(\psi^2(1-\psi)^2)$. Minimising the right side over $\psi$:
$$\frac{d}{d\psi}\ln\frac{\omega\psi+1}{\psi^2(1-\psi)^2}
= \frac{\omega}{\omega\psi+1} - \frac2\psi + \frac{2}{1-\psi} = 0
\;\Longleftrightarrow\; 3\omega\psi^2 + (4-\omega)\psi - 2 = 0 .$$
For $\omega = 2$ this is $3\psi^2+\psi-1 = 0$, so $\psi = (\sqrt{13}-1)/6$ and
$\gamma/c = \tfrac12 - \psi = (4-\sqrt{13})/6$. Then
$$2\psi+1 = \tfrac{\sqrt{13}+2}{3},\quad \psi^2 = \tfrac{7-\sqrt{13}}{18},\quad
(1-\psi)^2 = \tfrac{31-7\sqrt{13}}{18},\quad \psi^2(1-\psi)^2 = \tfrac{(7-\sqrt{13})(31-7\sqrt{13})}{324}
= \tfrac{77-20\sqrt{13}}{81},$$
and, using $(77-20\sqrt{13})(77+20\sqrt{13}) = 5929-5200 = 729$,
$$c^3 = \frac{2}{9}\cdot\frac{\sqrt{13}+2}{3}\cdot\frac{81}{77-20\sqrt{13}}
= \frac{6(\sqrt{13}+2)}{77-20\sqrt{13}} = \frac{6(\sqrt{13}+2)(77+20\sqrt{13})}{729}
= \frac{6(414+117\sqrt{13})}{729} = \frac{92+26\sqrt{13}}{27}. \;\blacksquare$$

The stage-2 slackness required at $\omega = 2$ holds with a factor $2$ to spare:
$\gamma = 0.125033 < P_1 = 0.250089$. This reproduces D2's Proposition 1 (whose displayed intermediate
inequality has a stray factor of $c$ — $\delta c/6 + 2(1-\theta)/(3\delta c)$ should read
$\delta c/6 + 2(1-\theta)/(3\delta)$ after multiplying through by $c$ — but whose stated final relation
$c^3 \ge 64(1-\theta)/(9(1-4\theta^2)^2)$, optimum $\theta_* = (4-\sqrt{13})/6$ and closed form are all
correct; our $\psi$ and D2's $\theta$ satisfy $\psi = 1/2 - \theta$).

### 3.4 The full curve

A third active set occupies $5/3 \le \omega \le \omega_1$, where the linear-algebra caps
*and* the stage-2 testing cost are simultaneously binding ($\beta_0 = \gamma+\beta_1 = c/\omega$,
$\gamma = P_1$, $R = \Upsilon$); eliminating $\gamma$ gives, in the normalisation
$\tau := c^{-3/2}$, $D := \delta\sqrt c$,
$$\tau = \frac{k/\omega}{1 + k\omega/(3D)}, \qquad k := \frac{3(1-1/\omega)}{D/2 + 1/D},
\qquad c = \tau^{-2/3}, \quad \text{optimised over } D>0 .$$
The breakpoint $\omega_1$ is where the §3.3 branch first satisfies $\gamma \le P_1$. Results
(`scripts/la_upper3.py`, `out/la_upper3.log`; cross-checked against an unconstrained 4-variable search in
`scripts/la_upper2.py`, agreement to $10^{-11}$ at $\omega \in \{1, 2\}$ and $\le 6\cdot10^{-4}$ elsewhere,
the search being the weaker method):

| $\omega$ | 1 – 5/3 | 1.70 | 1.75 | $\omega_1 = 1.780776$ | 1.80 | 1.90 | 1.99 | **2.00** | 2.1 | 3.0 |
|---|---|---|---|---|---|---|---|---|---|---|
| $c_{\mathrm{UB}}$ | 1.859536 | 1.860424 | 1.864740 | 1.868933 | 1.871876 | 1.887017 | 1.900409 | **1.901884** | 1.916489 | 2.037884 |

$c_{\mathrm{UB}}$ is continuous and nondecreasing, constant on $[1,5/3]$, strictly increasing on
$[5/3,\,\infty)$, and $c_{\mathrm{UB}}(\omega) < c_{\mathrm{C}}$ for every $\omega < 2$ (verified on a
$10^{-3}$ grid over $[1,2)$), with equality exactly at $\omega = 2$ and $c_{\mathrm{UB}}(\omega) >
c_{\mathrm{C}}$ for $\omega > 2$.

### 3.5 Verdict on faithfulness

$\omega = 2$ is the unique exponent at which $\mathcal{M}_r^{\omega}$ neither beats Coppersmith's MNFS
constant (as $\omega < 2$ does) nor overcharges relative to it (as $\omega > 2$ does) on this family. That
$\omega = 2$ is independently the realistic charge for sparse block Lanczos/Wiedemann (§1.1) is a
non-trivial consistency check: a one-parameter repair of the cost axiom, fixed by algorithmic reality, lands
on the published constant *exactly*, in closed form, with the parameters coming out rational in $\sqrt{13}$.
**We take $\mathcal{M}_r^{2}$ to be the faithful version of the model, and recommend $\omega = 2$ as the
default for all future conjC work**, while noting (Lemma LA-0 + Theorem LA-1) that every lower bound proved
so far is unaffected by the change.

What this does *not* establish: that $c_{\mathrm{C}}$ is the optimum of $\mathcal{M}_r^{2}$ over **all**
configurations. It is the optimum over D2's family and testing policy. See the GAP list.

---

## 4. The $\alpha = 1/3$ exponent statement

**Confirmed, unchanged, and for a trivial reason.** The barrier asserts: no algorithm in the model achieves
$\mathrm{Cost} = L_N[\alpha]$ with $\alpha < 1/3$. By Lemma LA-0, $\mathrm{Cost}$ in
$\mathcal{M}_r^{\omega}$ dominates $\mathrm{Cost}$ in $\mathcal{M}_r^{1}$ pointwise, so

- D3 Theorems C1/C2 and D2 Theorem 2 hold verbatim in $\mathcal{M}_r^{\omega}$ for every $\omega \ge 1$,
  giving $\ln\mathrm{Cost} \ge (c - o(1)) n^{1/3}(\ln n)^{2/3}$ with $c > 0$; and
- the $L_N[1/4]$-shaped artefact exclusion (D3 Remark 4.1, D2 Theorem 2) is likewise preserved — it was
  driven by charging $\sum_i \pi(B_i)$ unknowns rather than $\pi(B)$, which (N3$_r^\omega$) keeps.

The exponent $1/3$ is therefore independent of $\omega$, and the barrier's actual claim never depended on
the defect. The constant does: $0.961500$ (lower, $\omega\le2$) and $1.901884$ (upper, $\omega=2$) bracket
the in-model truth, and the model is now tight at the top end.

---

## CLAIMED RESULTS

Within $\mathcal{M}_r^{\omega}$ (= $\mathcal{M}_r$ of D3 §1 with (N3$_r^\omega$) of §1 above), on the
model's standing axioms (N1$_r$), (N2$_r$)/(N2$_r^{\pm}$), (N3$_r$-dep):

1. **Lemma LA-0.** $\mathrm{Cost}$ is nondecreasing in $\omega$ on $[1,\infty)$; every lower bound proved
   at exponent $\omega$ holds at every $\omega' \ge \omega$. *Proved, unconditional.*
2. **Theorem LA-1 (revised lower bound).** Every algorithm in $\mathcal{M}_r^{\omega}$ satisfies
   $\ln\mathrm{Cost} \ge (c_{\mathrm{LB}}(\omega,\alpha)-o(1))\,n^{1/3}(\ln n)^{2/3}$, with
   $c_{\mathrm{LB}} = (16\alpha^2/9)^{1/3}$ for $1\le\omega\le2$ and
   $(\alpha^2\omega^4/(9(\omega-1)^2))^{1/3}$ for $\omega\ge2$; $\alpha = 1/\sqrt2$ for all $N$,
   $\alpha = \sqrt{1-\varepsilon/2}$ outside D3's power-saving exceptional set (with
   $t = o(n^{1/6}(\ln n)^{1/3})$).
3. **Answer to question 2: NO.** The extra term does **not** raise the all-$N$ constant above
   $(8/9)^{1/3} = 0.961500$ for any $\omega \le 2$, including the realistic $\omega = 2$; the
   non-exceptional constant likewise stays at $(16/9)^{1/3} = 1.211414$. The best constants we can prove
   are exactly those. They improve only for $\omega > 2$: e.g. $\omega = 3$ gives $(9/8)^{1/3}=1.040042$
   (all $N$) and $(9/4)^{1/3}=1.310371$ (non-exceptional). Structural reason (§2.1): the lower bound's
   extremal parameters already satisfy $\pi(B_{i^*})^2 \asymp E$, so a $U^2$ charge is free there;
   $\omega = 2$ is exactly the threshold.
4. **Proposition LA-2a.** $c_{\mathrm{UB}}(\omega) = (3125/486)^{1/3} = 1.859536$ for all
   $\omega \in [1,5/3]$: the round-2 construction sits at $U^{5/3} = \mathrm{Cost}$. Hence the stretch goal
   $c \ge 1.9019$ remains **refuted** in $\mathcal{M}_r^{\omega}$ for every $\omega \le 5/3$, and in fact
   for every $\omega < 2$ (§3.4).
5. **Theorem LA-2b — answer to question 3: YES, exactly.** With $\omega = 2$ the round-2 construction's
   constant rises from $1.859536$ to
   $c_{\mathrm{UB}}(2) = ((92+26\sqrt{13})/27)^{1/3} = 1.9018836118\ldots$, with exact optimal parameters
   $c_0 = c$, $\beta_0 = c/2$, $\beta_1 = \tfrac{\sqrt{13}-1}{6}c$, $\gamma = \tfrac{4-\sqrt{13}}{6}c$,
   $\delta^2 = 2(2\psi+1)/c$. This is Coppersmith's MNFS constant itself, not merely a bound above it.
   (Pedantic but required: $1.9018836 < 1.9019$ as decimals; the brief's "$1.9019$" is the rounding of this
   exact constant.) General $\omega \ge \omega_1 = 1.780776$: $c^3 = \tfrac29
   (\omega\psi+1)/(\psi^2(1-\psi)^2)$ with $3\omega\psi^2+(4-\omega)\psi-2 = 0$.
6. **Faithfulness.** $c_{\mathrm{UB}}$ is continuous, constant on $[1,5/3]$, strictly increasing on
   $[5/3,\infty)$, $< c_{\mathrm{C}}$ for $\omega<2$, $= c_{\mathrm{C}}$ at $\omega=2$, $> c_{\mathrm{C}}$
   for $\omega>2$. So $\omega = 2$ is the unique faithful exponent, and it coincides with the realistic
   sparse-linear-algebra charge. Recommend $\mathcal{M}_r^{2}$ as the standard model.
7. **Status of the stretch goal, revised.** In $\mathcal{M}_r^{2}$, $c \ge c_{\mathrm{C}} - \varepsilon$ is
   no longer refuted and is now *exactly calibrated*: $c_{\mathrm{C}}$ is attained, so any lower bound
   $> c_{\mathrm{C}}$ would be false. It remains unproved; the open gap is $1.211414 \to 1.901884$. The
   identified route (§2.1) is to force $\ln U \gg \beta_{i^*}$ from the many-relations-per-element structure.
8. **Answer to question 4: the $\alpha = 1/3$ exponent statement is unaffected** — confirmed, not
   corrected, by Lemma LA-0 (§4). So is the exclusion of $L_N[1/4]$-shaped artefacts.
9. **Correction to the task brief (§1.1).** $\omega = 2$ is **sparse** block Lanczos/Wiedemann
   ($\Theta(U^2 w)$ with $\ln w = o(L)$), not dense elimination; dense Gaussian elimination is
   $\omega = 3$; $\omega \approx 1$ is the information-theoretic cost of *reading* the matrix and
   corresponds to no known kernel algorithm. $\omega = 1$ is the right choice for an honest lower-bound
   model, $\omega = 2$ for testing faithfulness against a real algorithm.

### GAPs

- `GAP:` **Model axioms.** Everything is conditional on (N2$_r$) (the Dickman smoothness heuristic, upper
  bound, assumed to hold however the sieved set was chosen), (N2$_r^{-}$) (the constructive joint Dickman
  lower bound used by the upper bound), and (N3$_r$-dep) (no coincidental early $\mathbb{F}_2$
  dependencies). Unchanged by this round; these are the model's design assumptions, not results.
- `GAP:` **Inherited, not re-derived here.** Step 1 of Theorem LA-1 uses D3 Prop. 1 and Lemmas 1–4
  (equivalently D2 Lemmas 3–5): the resultant/Mahler height bound, the product-discriminant bound, the
  exceptional-set count, and $S_i + S_j \ge (\sqrt2-o(1))\sqrt{en}$. These involve no cost accounting, so
  (N3$_r^\omega$) cannot affect them, and they were spot-checked in
  `notes/spotcheck-conjC-r1.md`/`-r2.md`; but I re-proved only the optimisation layer, not the Diophantine
  layer. D3's Lemma 2(2) $\ln\Sigma$ correction and D2's Theorem 2 subcase analysis remain unverified by me.
- `GAP:` **Citation.** The closed form $((92+26\sqrt{13})/27)^{1/3}$ was confirmed only in
  Barbulescu–Pierrot, *The multiple number field sieve for medium and high characteristic finite fields*,
  eprint 2014/147 (abstract), where it is the constant for **discrete logarithms** in high characteristic.
  I could **not** verify from Coppersmith, *Modifications to the number field sieve*, J. Cryptology **6**
  (1993), 169–180 itself either (i) that this is the closed form of its factoring MNFS constant, or
  (ii) what linear-algebra cost that paper charges. The numerical agreement with the universally quoted
  $1.9019$ is strong but is not a verified attribution. Resolving this needs the 1993 paper.
- `GAP:` **Upper-bound optimum is family-relative.** $c_{\mathrm{UB}}(\omega)$ is the optimum over D2's
  configuration family (Eisenstein shifts, $t=2$, $s=1$, two-stage testing) and the five-parameter
  exponent ansatz $(c_0,\delta,\beta_0,\beta_1,\gamma)$. It is **not** proved to be the optimum of
  $\mathcal{M}_r^{\omega}$ over all configurations. In particular "Coppersmith's $1.9019$ is the in-model
  optimum" is established only in this family-relative sense.
- `GAP:` **Active sets assumed.** The regime-B formula (§3.4) and the choice $c_0 = c$ throughout §3 were
  read off numerically from the unconstrained search and then verified on the assumed active set; I did
  not prove by KKT that no other active set does better. The two main values ($\omega \le 5/3$ and
  $\omega = 2$) are *not* affected: both are exhibited by explicit feasible points (so they are genuine
  upper bounds), and $\omega \le 5/3$ is additionally pinned below by Lemma LA-0.
- `GAP:` **Construction re-verification at the new parameters.** D2's "rigorous verification of
  $\mathcal{C}_N$" (that $d \ge 2$, $(pN)^{1/d} > 2dp^2$, $A/d\to\infty$, $U_0 = n^{\gamma/\delta+o(1)}$,
  and the $u_i^{\pm}\ln u_i^{\pm}$ asymptotics) was not re-run line by line with the $\omega = 2$ constants.
  I checked only that it is parameter-agnostic given $\delta > 0$, $\gamma \ge 0$, $\beta_0,\beta_1 > 0$,
  all of which hold at the $\omega = 2$ optimum ($\delta = 1.4017$, $\gamma = 0.1250$,
  $\beta_0 = 0.9509$, $\beta_1 = 0.8259$, in units of $L$).
- `GAP:` **$\omega_1$.** The breakpoint $\omega_1 = 1.780776406\ldots$ was located numerically (bisection
  on $\gamma - P_1$ along the §3.3 branch); I did not put it in closed form. Nothing claimed depends on it
  beyond the shape of the curve between $5/3$ and $2$.
- `GAP:` **$U \ge \sum_i \pi(B_i)$ as a model choice.** Real NFS implementations shrink the matrix by
  filtering/merging below $\sum_i \pi(B_i)$. This is conservative in the correct direction for the lower
  bound, and for the upper bound it means §3's cost may be an overestimate — i.e. the true constant of this
  family at $\omega = 2$ could be below $c_{\mathrm{C}}$. The exactness of the match suggests not, but we
  have not quantified the slack.
- **No Gemini cross-check this round** (`agy` quota exhausted). §§2–3 were re-derived independently of the
  drafts and then cross-checked numerically by two different methods; the adversarial pass over this
  report's own claims is the GAP list above.
