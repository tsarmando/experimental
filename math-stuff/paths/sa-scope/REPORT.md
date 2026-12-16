# sa-scope — adjudication of the two conjC-r4 objections, and the correct scope of Wall II

Branch `prove/sa-scope`. **I had file access**; every primary source below was read in place
(`paths/sa-specialq/REPORT.md`, `paths/sa-highdeg/REPORT.md`, `paths/sa-n4r/REPORT.md`,
`runs/conjC/round_1/D3.draft.md`, `runs/conjC/round_4/{D1,D2}.draft.md` **and their verdict files**,
`notes/review-conjC-r4-audit.md`, the three spotchecks, `STATUS.md`, `out/n4r_params.log`,
`paths/sa-lean-c1/REPORT.md`). No second-family critique was available (`agy` quota exhausted to
2026-12-18/19); §7 is my own adversarial pass.

**Headline, stated before the argument so it can be checked against it.**

| Question | Verdict |
|---|---|
| Objection 1: do (N1$^{SQ}$) exception sets accumulate a factor $k$ and break Lemma SQ-1? | **NO.** The objection misreads the model: (N2$^{SQ}$), like (N2$_r$) before it, is imposed on *all* of $\mathcal{A}_j$, so (N1)-exceptional elements are already inside the counting bound. Lemma SQ-1's proof contains no step where exceptions are counted. |
| Objection 1, second half: is the drop to $(4/9)^{1/3}$ real? | **It is a real degradation, but of (SQ-U), not of Lemma SQ-1.** D1's family sits at $x_j/e \to 1/2$, violating (SQ-U) by exactly the factor 2 that maps $0.96150 \mapsto 0.76314$. It also violates axiom (D) (its union holds $\approx E^{1/2}$ distinct elements) and carries $\kappa=0$ on both used sides. It refutes nothing — **but it does prove that (SQ-U) is load-bearing**, which sa-specialq asserts rather than proves. |
| Can the chain-uniformity hypothesis be removed? | **YES, at a cost, and I prove the sharp constant.** Theorem SQ-1$''$ below: with (SQ-U) dropped entirely, Wall II still holds at $\mathbf{(3/8)^{1/3} = 0.721125}$, extremal at $x_j/e = 1/3$. The general law is $c \ge (8\theta/9)^{1/3}$, $\theta := x_{j^*}/e$. |
| Objection 2: is "the $t>\Sigma$ artefact is degenerate" established? | **NO — but not for the reason given.** The complement-sieving *mechanism* is wrong (wrong denominator; I verify $\mathcal{L}\cap\mathcal{B} \subseteq \Delta$ **exactly**, ratio $1$, not $10^{-4}$). The *conclusion* is nevertheless right, for the reason sa-highdeg itself lists as its GAP G1 and D2's Theorem 1 makes explicit — which I rebuilt in exact arithmetic and confirm. |
| sa-highdeg's fallback $\ln\mathrm{Cost} \ge (1/\sqrt2 - o(1))\sqrt{n\ln n}$ | **Arithmetically correct, and it is far *above* the $L[1/3]$ barrier, not below it.** `notes/review-conjC-r4-audit.md` and the draft STATUS paragraph have this backwards. But it is a theorem of $\mathcal{M}_r^{Q+}$, i.e. it needs the *added* axiom (N5$_r$). |
| D2's own Theorem 2(2) | Its verifier is right: FATAL, constant $1$ should be $1/\sqrt2$. **Theorem 2(3) was graded `checked and correct`** and independently delivers $(1/\sqrt2)\sqrt{n\ln n}$ in $\mathcal{M}_r$ with **no** added axiom, under $t > \Sigma_{\max}$ *and* box-filling. |

Numerics: `scripts/sascope_*.py` → `out/sascope_*.log`. Exact integer/`Fraction` arithmetic throughout
(resultants, HNF, LLL via `scripts/n4rlib.py`); no sympy/scipy.

---

## 1. What the two audits could and could not see — and what that changes

Both D1 and D2 declare `NOT VISIBLE` on the manuscripts they audit. Having read the manuscripts, I can
now say exactly where that mattered, and it is not uniform:

* **D1 invented (SQ-U).** D1 states (Prop 2(1), and again in its Claimed Results) that (SQ-U) means
  "all lattices have identical $x_j$ and $q_j \in [Q,2Q]$". The actual hypothesis is
  **$x_j \ge (1-o(1))\,e$** — a comparison of each lattice's region against the *total* enumeration.
  D1's Prop 3 family satisfies D1's guess and violates the real hypothesis by a factor $2$. Since that
  factor $2$ is *precisely* what produces $(4/9)^{1/3}$ from $(8/9)^{1/3}$ (§3.1), D1's "refutation" is
  the arithmetic of the hypothesis it did not see.
* **D2 did not need to see anything.** Its Theorem 1 is a self-contained construction and it is
  **correct** (§4.2, rebuilt exactly). It lands on a case sa-highdeg's §4 and GAP G1 already concede.
* **Both audit verdicts (`D1.verdict.md`, `D2.verdict.md`) are in-repo and independently found most of
  this.** D1's verdict FATAL 1 states outright that *"D1 exhibits zero counterexamples to Theorem
  SQ-1"*, and FATAL 4 shows D1's Prop 3 has $\kappa_{i,j}=0$ on both used sides (sides $3..r$ being
  dummies with $u_{i,j} = (n-o(n))/\ln 2$), i.e. **it is not a special-$q$ configuration at all**.
  Those verdicts were in the repo when the director's review note was written and they already
  contained the answer to half of Objection 1.

---

## 2. Objection 1, part A — the exception sets do **not** accumulate

### 2.1 Where (N1) exceptions enter the proof: nowhere

Read in place, the chain is:

* **(N1$^{SQ}$)** (`sa-specialq` §2.4) defines the threshold
  $\hat S_{j,i} := d_i(\ln A_j - \eta_{A_j} - C_1) + (t-1)h_i(s_j) - \ln Q_{j,i}$ and asserts it holds
  outside a set of size $o(E_j)$.
* **(N2$^{SQ}$)** bounds, *for all of $\mathcal{A}_j$ with no exception clause*,
  $\#\{a \in \mathcal{A}_j : \gamma_i(a) \ne 0\ B_i\text{-smooth } \forall i \in J\}
   \le E_j \prod_{i\in J}\rho(\hat u_{j,i})e^{C_2(\hat u_{j,i}+1)}$, with $\hat u_{j,i} = \max(0,\hat S_{j,i})/\beta_i$.
* **Lemma SQ-1** uses the pointwise inequality $\max(0,|I(a)|-1) \le \sum_{i \ne i_0}Y_i(a)$ (valid for
  *any* excluded index, since $|I(a)| \le \sum_i Y_i$ and $Y_i \le 1$), sums, pigeonholes over the $r$
  sides, and then applies **(N2$^{SQ}$)** to $M_{j,i^*} = \sum_{a\in\mathcal{A}_j}Y_{i^*}(a)$ — a sum
  over **all** of $\mathcal{A}_j$.
* **Lemma SQ-2** uses (N1$^{SQ}$) only as the *definition* of $\hat S_{j,i}$, then D3 Lemma 2(2) on the
  heights. No counting.

So the $o(E_j)$ clause is never invoked as a counting statement anywhere in Theorem SQ-1's proof.
D1's Proposition 2(2) assumes "(N2) applies on $\mathcal{A}_j \setminus \mathcal{E}_j$"; that is not
the model. **Objection 1 as posed is invalid against Lemma SQ-1.** The spotcheck's line-by-line
acceptance of Lemma SQ-1 is correct; I re-derived the weighted-sum $\le$ total-weight $\times$ max step
and it is sound ($\sum_j E_j\rho_j \le (\sum_j E_j)\max_j \rho_j$), and the excluded index
$i_0(j^*) \ne i^*$ is guaranteed because $j^*$ is maximised over $\{j : i_0(j)\ne i^*\}$.

Two further D1 sub-claims fail on reading:
* *"SQ-R fails to deliver (N1)'s $\ln A_j \to \infty$ at $E_j = 1$"* (Prop 2(1)) — **wrong**, and its
  own verifier says so (FATAL 2). It confuses the per-lattice *basis-coordinate* width with the
  *ambient coefficient* bound $A_j$ of (N1). In an index-$q$ lattice with $\lambda_1^{(\infty)} \gtrsim \sqrt q$,
  any ambient box containing even one nonzero point has $\ln A_j \ge \tfrac12 \ln q - O(1) \to \infty$.
* *"$\kappa_j = O(1)$ is a genuine extra restriction"* (Prop 4(3)) — **right**, see §3.3; but the family
  it exhibits does not escape, see §3.3.

### 2.2 What the objection *does* correctly identify (and this belongs in STATUS)

(N2$^{SQ}$) is **not a consequence of (N1$^{SQ}$) + Dickman**. The natural derivation
("typical norms are $\ge e^{\hat S}$, apply Dickman") yields
$M_{j,i} \le |\mathcal{E}_j| + E_j\rho(\hat u_{j,i})e^{C_2(\hat u_{j,i}+1)}$, and summing over $k$
lattices the first terms give $\sum_j|\mathcal{E}_j| \ge k$ whenever each exception set is non-empty —
exactly D1's point. Under that *weaker* axiom the relations can indeed be supplied by exceptional
elements, and the barrier argument has no purchase on them.

So the correct statement is: **the exception-set objection is an objection to deriving (N2) rather
than assuming it, and it applies verbatim to the single-lattice model $\mathcal{M}_r$** (where (N1$_r$)
likewise permits $o(E)$ exceptions, each worth up to $r-1$ relations, while (N2$_r$) is imposed on all
of $\mathcal{A}$). It is therefore **not** a special-$q$-specific defect and it does **not**
differentiate the contested scope from the uncontested scope. It is the standing "conditional on the
(N2) heuristic" caveat that Wall II has carried since conjC round 1, made sharper.

One honest consequence worth recording: (N2$^{SQ}$) as literally written rounds a *density* below $1$
down to an integer *count* of $0$, which is how the model silently forbids chains of many tiny
lattices. §3.2 turns that observation into a theorem instead of leaving it as a modelling accident.

---

## 3. Objection 1, part B — (SQ-U) is load-bearing, and the repair

### 3.1 The exact degradation law

Theorem SQ-1's proof passes through
$\hat S_{j^*,i_0}+\hat S_{j^*,i^*} \ge (\sqrt2-o(1))\sqrt{x_{j^*}\,n}$ (Lemma SQ-2(B) + (SQ-R) + (SQ-$\kappa$)),
then uses **(SQ-U)** to replace $x_{j^*}$ by $e$. Keeping $x_{j^*}$ explicit and writing

> $\theta := x_{j^*}/e$,  $x_j := t\ln(3A_j)+\ln c_1 \ge e_j + \ell_j$,  $e := \ln\sum_j E_j$,

gives $\hat S_{j^*,i^*} \ge (\sqrt{\theta/2}-o(1))\sqrt{e\,n}$, so D3 Lemma 5(2) applies with
$\alpha = \sqrt{\theta/2}$ and

> **Theorem SQ-1$'$ ($\theta$-law).** In $\mathcal{M}_r^{SQ}$ under (N1$^{SQ}$), (N2$^{SQ}$),
> (N3$^{SQ}$), (SQ-R), (SQ-$\kappa$), (SQ-T) — **(SQ-U) replaced by the parameter $\theta$** —
> $$\ln\mathrm{Cost}\;\ge\;\ln E\;\ge\;\Big(\big(\tfrac{8\theta}{9}\big)^{1/3}-o(1)\Big)\,n^{1/3}(\ln n)^{2/3},$$
> and off Lemma 3's exceptional set with $t = o(n^{1/6}(\ln n)^{1/3})$, the constant is
> $\big(\tfrac{16\theta(1-\varepsilon/2)}{9}\big)^{1/3}$.

$\theta = 1$ is (SQ-U) and recovers $0.96150$; $\theta = 1/2$ gives $(4/9)^{1/3} = 0.76314$.
`out/sascope_theta2.log` CHECK A1$'$ reproduces the law by direct numerical optimisation of the
model's own inequality system (slow convergence, as expected, since the constant is governed by
$\ln u \to \tfrac13\ln n$), and `out/sascope_fixedpoint.log` CHECK E2 reproduces it to 7 digits in the
leading-order programme: $\theta = 1, 0.75, 0.5, 0.25 \Rightarrow 0.9614997, 0.8735805, 0.7631428, 0.6057069$,
against the closed form to the last printed digit.

**D1's family is the $\theta = 1/2$ point.** Its own parameters force it there:
$\ln Q = \tfrac{c}{2}L$ (from $k \sim 9Q^2/(8\ln Q)$ and $E = kE_0$), $\ln A_j = \tfrac12\ln Q + O(\ln\ln n)$
(reduced basis $\|v^{(2)}\|_\infty \le 5\sqrt{2Q}$), hence $x_j = 2\ln A_j + O(1) = \ln Q + O(\ln\ln n) = \tfrac{c}{2}L$
while $e = cL$. `out/sascope_theta2.log` CHECK A2$'$ tracks the correction to $\theta = 1/2$:
$+0.537, +0.112, +0.040, +0.009, +0.002, +0.0003$ at $2^{10}\ldots2^{40}$ bits. So the audit's number
is not an independent discovery; it is $(8\cdot\tfrac12/9)^{1/3}$.

The family is in addition **illegal under axiom (D)** (disjointness). D1 itself records that
$\bigcup_j\mathcal{A}_j$ holds only $O(Q(\ln n)^4) \approx E^{1/2}$ distinct polynomials; after
de-duplication $\ln E_{\mathrm{distinct}} \le (\tfrac{c}{2}+o(1))L \approx 0.382L$, below both $0.96150L$
and its own $\ln U \approx \tfrac{c}{2}L$, so (N3$^{SQ}$) fails outright
(`out/sascope_theta.log` CHECK A3). And its verifier's FATAL 4 shows $\kappa_{i,j} = 0$ on both used
sides. Three independent disqualifications.

### 3.2 Removing (SQ-U) altogether: the sharp chain-uniformity-free constant

(SQ-U) is justified in sa-specialq by an appeal to *real* special-$q$ sieving ("the $q$'s of a given
size cover the box"), which I confirm — with $k \approx Q/\ln Q$ and $E_j \approx E/k$ one gets
$x_j \ge e_j+\ell_j = e + \ln\ln Q \ge e$ — but that is an argument about one algorithm, not about the
model's adversary. It can be removed, using only axioms already in the model.

> **(SQ-S) saturation (a *consequence* of (N2$^{SQ}$), not a new hypothesis).** If lattice $j$
> contributes at least one $B_{i}$-smooth cofactor on side $i$, then $M_{j,i} \ge 1$ is an integer and
> (N2$^{SQ}$) with $J=\{i\}$ forces $1 \le E_j\rho(\hat u_{j,i})e^{C_2(\hat u_{j,i}+1)}$, i.e.
> $e_j \ge (1-o(1))\,\hat u_{j,i}\ln \hat u_{j,i}$.

Restrict Lemma SQ-1's max to $J := \{j : M_{j,i^*} \ge 1\}$ (free: the other lattices contribute $0$
to the sum). In units of $L = n^{1/3}(\ln n)^{2/3}$, writing $c = e/L$, $b = \beta_{i^*}/L$,
$\theta = x_{j^*}/e$, and using $\hat u \ln\hat u / L = \sqrt{\theta c/2}/(3b)$ together with
$e_j \le x_j$ (from $E_j \le c_1(3A_j)^t/D_j$), the two binding constraints are

$$\text{(R)}\quad c \;\ge\; b + \frac{\sqrt{\theta c/2}}{3b}, \qquad\qquad
  \text{(S)}\quad \theta c \;\ge\; \frac{\sqrt{\theta c/2}}{3b}.$$

Minimising $c$ over $b>0$ and $\theta \in (0,1]$: for $\theta \ge \tfrac12$ constraint (S) is slack at
the (R)-optimum $b = c/2$ and $\min c = (8\theta/9)^{1/3}$; for $\theta \le \tfrac12$ both are tight,
giving $b = c(1-\theta)$ and $9\theta(1-\theta)^2c^3 = \tfrac12$, i.e.
$c = \big(18\theta(1-\theta)^2\big)^{-1/3}$. Since $\max_{\theta}\theta(1-\theta)^2 = 4/27$ at
$\theta = 1/3$:

> **Theorem SQ-1$''$ (chain-uniformity-free).** In $\mathcal{M}_r^{SQ}$ under (N1$^{SQ}$), (N2$^{SQ}$),
> (N3$^{SQ}$), (SQ-R), (SQ-$\kappa$), (SQ-T) — **with (SQ-U) dropped entirely**, arbitrary chain length
> $k$, arbitrary and unbounded indices $D_j$, arbitrary per-lattice skews/boxes/forced divisors,
> adaptive testing and any linear-algebra exponent $\omega \ge 0$ —
> $$\ln\mathrm{Cost}\;\ge\;\ln E\;\ge\;\Big(\big(\tfrac{3}{8}\big)^{1/3}-o(1)\Big)\,n^{1/3}(\ln n)^{2/3},
>   \qquad \big(\tfrac{3}{8}\big)^{1/3} = 0.7211248,$$
> with the extremum at $x_{j^*}/e = 1/3$ and $\beta_{i^*} = \tfrac23 e$.

Verification: `out/sascope_fixedpoint.log`. CHECK E1 (grid search over $(\theta,b)$, no closed form
assumed) returns $c_{\min} = 0.7211248$ at $\theta = 0.33333$, $b/c = 0.66667$. CHECK E4 confirms the
closed form and the identity $8/(9\cdot 18^{1/3}) = (4/9)^{4/3}$ exactly (the $\theta=1/2$ crossing
point of the two branches). CHECK E5 tabulates the per-$\theta$ minimum against both branches and
confirms the switch at $\theta = 1/2$ and the global minimum $(3/8)^{1/3}$ at $\theta = 1/3$.

**Reading.** D1's family at $\theta = 1/2$, $c = 0.76314$ is a *feasible but non-extremal* point of
this programme. The chain's real purchase on Wall II is a factor
$(8/9)^{1/3}/(3/8)^{1/3} = 1.3334$ in the constant and nothing in the exponent — and it is bought
only by violating chain uniformity, which no published lattice sieve does.

### 3.3 (SQ-$\kappa$) is a genuine hypothesis, but the family that breaks it does not escape

D1's Proposition 4(3) is **correct and I verified it exactly** (`out/sascope_kappa.log` CHECK D):
with $f_1 = x-1$, $f_2 = (x-1)^d + pq^{d-1}(x-1) + pNq^d$ and $\Lambda_q = \{a_1(x-1)+uq\}$, one gets
$q \mid N_1(a)$ and $q^d \mid N_2(a)$ for every lattice point ($60/60$ random points at
$d = 2,3,5,8,13$), so $\kappa = d+1 = \Sigma \to \infty$ inside $\mathcal{M}_2$. So "$\kappa_j = O(1)$"
is **not** automatic and (SQ-$\kappa$) is a real restriction. CHECK D2 shows where it bites: at
$\Sigma \asymp (n/\ln n)^{1/3}$ — the NFS-optimal degree — Lemma SQ-2(B)'s lower bound
$\Sigma x_j/t + (t-1)n/\Sigma - \kappa x_j$ goes **negative** (e.g. $-537.97$ at $2^{14}$ bits,
$\Sigma = 22$), so (SQ-$\kappa$) is exactly the hypothesis the proof needs there.

But the mechanism has $t = 2 \le \Sigma = d+1$, so it falls under **Lemma SQ-4**, not (SQ-$\kappa$):
$\mathrm{Res}(f_1,f_2) = f_2(1) = pNq^d$, so $q^d \mid \mathrm{Res}$ and Lemma SQ-3 forces
$h_2 \ge n + d\ln q - d\ln 2$. CHECK D confirms this height absorption in exact arithmetic in every
row. The gain is paid back in the height; D1's Prop 4(2) says the same thing and its verifier graded it
`checked and correct`. **So (SQ-$\kappa$) is needed only for $t > \Sigma$ with unbounded $\kappa$, and
no instance of that is on the table.** I do not claim it is vacuous there.

---

## 4. Objection 2 — complement sieving, and what actually survives in $t > \Sigma$

### 4.1 The complement-sieving mechanism is wrong: the denominator is wrong

The contested computation is $|\Delta \cap \mathrm{box}|/|\mathrm{box}|$ with the box taken in the
**ambient** $\mathbb{Z}^t$. That ratio is $(2A+1)^{t-\Sigma}/(2A+1)^t$ and at $t=4,\Sigma=3$ equals
$1.08\cdot10^{-4}$, $1.23\cdot10^{-7}$, $1.25\cdot10^{-10}$ at $A = 10,100,1000$ — I reproduce the
contested figures exactly (`out/sascope_delta.log`, last block). But the forced divisors
$Q_i \mid N_i(a)$ hold **only on the forcing lattice $\mathcal{L}$**. The quantity that decides whether
an algorithm can sieve the complement is $|\Delta\cap\mathcal{B}(A)| / |\mathcal{L}\cap\mathcal{B}(A)|$.

I rebuilt sa-highdeg's own §2.1 artefact exactly — $N = 4099\cdot4111$, $f_1 = x - 4105$,
$f_2 = x^2+x+16846848$, $t=4 > \Sigma=3$, Hensel-lifted $Q_1 = 2^{144}$, $Q_2 = 3^{182}$,
$[\mathbb{Z}^4:\mathcal{L}] = Q_1Q_2$ verified, $0/200$ forced-divisor failures — and computed its
Gram–Schmidt profile: $\ln\|b_i^*\| = 24.96,\;91.19,\;91.78,\;91.83$ against $\ln A_1 = 74.88$, with
exactly one LLL basis vector divisible by $f_1f_2$. Since any $v \in \mathcal{L}$ with
$\|v\|_\infty \le A$ has $|c_i| \le A\sqrt t/\|b_i^*\|$, and $\mathrm{span}_{\mathbb{Q}}(\Delta)\cap\mathbb{Z}[x]_{<t} = \Delta$
exactly (Gauss's lemma, $f_1f_{i^*}$ monic), this is a **rigorous emptiness certificate**:

| $\mu = A/A_1$ | $|\Delta\cap\mathcal{B}(A)|$ | $\mathcal{L}\cap\mathcal{B}(A)\setminus\Delta$ | ratio |
|---|---|---|---|
| $1$ | $9.6\cdot10^{21}$ | **EMPTY** | $1.000$ |
| $10$ | $9.6\cdot10^{22}$ | **EMPTY** | $1.000$ |
| $10^{2}$ | $9.6\cdot10^{23}$ | **EMPTY** | $1.000$ |
| $10^{3}$ | $9.6\cdot10^{24}$ | **EMPTY** | $1.000$ |
| $10^{6}$ | $9.6\cdot10^{27}$ | **EMPTY** | $1.000$ |
| $10^{12}$ | $9.6\cdot10^{33}$ | nonempty | — |

So for every $\mu$ up to $e^{16.1}\approx 10^{7}$ — i.e. for every $\mu = \mathrm{poly}(n)$, which is
the artefact's entire cost claim — **every one of the $\approx 10^{22}$ sieved points lies in $\Delta$
and has both norms zero**. There is no complement to sieve. The ratio is $1$, not $10^{-4}$.

And an algorithm that leaves $\mathcal{L}$ has no forced divisor at all ($Q_i \nmid N_i(a)$ for
$a \notin \mathcal{L}$), so it is a plain $\mathcal{M}_r$ box sieve with $q_i = 0$, $\kappa = 0$ —
**already covered by Theorem C1 at $(8/9)^{1/3}$**. Hence:

> **Answer to the question as posed: yes, sa-highdeg's argument needs the algorithm to work inside a
> forcing lattice, and that is not a limitation — the forcing lattice *is* the artefact.** "Box sieving
> that avoids $\Delta$" is not an escape from the barrier; it is the case the barrier already proves.
> Minkowski is being applied to the right object.

### 4.2 But the conclusion is still not established — D2's Theorem 1 is correct

Theorem C(2)/(3) deduces from Minkowski that the **useful** minima sit at $A_1e^{(\Sigma-1)H/\Sigma}$.
Minkowski gives only the *product* $\prod_{j>t-\Sigma}\lambda_j \ge A_1^\Sigma e^{(\Sigma-1)H}/(t!2^{\Sigma(t-\Sigma)})$
and hence $\lambda_t$; it does not bound the *shortest* useful vector. sa-highdeg concedes exactly this
as **GAP G1** (§6 item 3) and explicitly declines a counting kill (§6 item 5: *"#distinct rows
$\lesssim (2\mu t)^{\Sigma-1}$ still exceeds $\pi(B_{\max})$ because $\Sigma-1\ge d_{\max}$"*).

D2's Theorem 1 makes the gap concrete with a **principal-ideal-aligned** forcing lattice, and I
rebuilt it in exact arithmetic on the same $(f_1,f_2)$ at the artefact scale $\ln A_1 = 3H = 74.879$
(`out/sascope_d2thm1.log`). With $a_0 = Cx^3 + 1$, $C = \lfloor A_1\rfloor$,
$\mathcal{L} = \{a : a(m) \equiv 0 \bmod |N_1(a_0)|,\ a(\alpha) \in (a_0(\alpha))\}$:

* $\ln|N_1(a_0)| = 99.839$ (predicted $\ln A_1 + 3h_1 = 99.839$), $\ln|N_2(a_0)| = 199.677$
  (predicted $2\ln A_1 + 3h_2 = 199.677$), coprime, $\ln\det\mathcal{L} = \ell = 299.516$, $\ell/t = \ln A_1$ ✓;
* LLL profile, as $\ln(\text{sup-norm}) - \ln A_1$:
  $-49.919$ (in $\Delta$, both norms $0$), $\mathbf{+0.000}$ (**not** in $\Delta$, cofactor product
  $e^{+0.000} = 1$), $+24.960$, $+24.960$;
* Theorem C(2)'s prediction for the useful minima is $+16.640$.

So there **is** a useful lattice vector of radius exactly $A_1$ with cofactor $1$, while Minkowski's
product constraint is respected exactly tightly ($0 + 24.960 + 24.960 = 49.920 = (\Sigma-1)H$).
**D2's Theorem 1 is correct and Theorem C(2)/(3)'s stated conclusion does not hold for every forcing
lattice.** (D2's verdict flags only a sign slip in the determinant display, repaired by absolute
values; the geometry is `checked and correct`.)

For *this* instance the artefact still fails: the useful points are $\{c\,a_0 + \Delta\}$ with
$|c| \le \mu$, cofactors $c^{d_i}$, giving $\approx 2\mu$ distinct rows of rank $\le \pi(\mu)+O(1)$
against $\pi(B_2) \approx \mu^2/(2\ln\mu)$ unknowns. But that is an instance count, not a theorem, and
sa-highdeg's §6 item 5 says the general counting kill is unavailable.

**Verdict on Objection 2.** The director's mechanism is wrong; the director's conclusion is right:
*"sa-highdeg's 'the artefact is degenerate' is not established"* — for the reason sa-highdeg itself
lists as GAP G1. What is established is: **the artefact is degenerate for freely-chosen (generic,
$\mathfrak{p}^{k}$-type) ideals**, which is Lemma B + Theorem C + eleven measured rows across
$(1,2),(1,3),(2,2)$ with $t=\Sigma$ controls, plus my §4.1 emptiness certificate. The residual
principal-aligned case is closed **only** in $\mathcal{M}_r^{Q+} = \mathcal{M}_r^Q + $ (N5$_r$), i.e.
by adding an axiom.

Separately: **`paths/sa-n4r/REPORT.md` negative claim 6 is unsupported.** It asserts "the useful
region genuinely contains $\approx E$ lattice points with simultaneously small cofactors
($\hat u_i \le 1$)", citing `out/n4r_params.log`. That log checks *parameter consistency* only
(columns $\ell/n, q_i/n, \ln A/n, u_i$, "free?"); `scripts/n4r_params.py` contains no lattice-point
enumeration, no LLL and no counting. §4.1 above contradicts the claim directly for the generic
artefact. It should be downgraded to "the model's inequalities do not forbid $E$".

### 4.3 The fallback bound

$\ln\mathrm{Cost} \ge (1/\sqrt2-o(1))\sqrt{n\ln n}$ follows correctly from Theorem D's
$u^Q \ge (1-o(1))n/X$ via $X^2 \ge (1-o(1))\,n\ln(n/X)$ and $\ln(n/X) = (\tfrac12-o(1))\ln n$.
**It is a much stronger bound than the $L[1/3]$ barrier, not a weaker one:**
$\sqrt{n\ln n}/L = n^{1/6}(\ln n)^{-1/6} \to \infty$. `out/sascope_theta.log` CHECK A4:

| bits | $L$ | $(1/\sqrt2)\sqrt{n\ln n}$ | ratio to $0.96150\,L$ |
|---|---|---|---|
| 1024 | 31.28 | 48.27 | **1.605** |
| 16384 | 99.67 | 230.26 | **2.403** |
| $2^{20}$ | 509.67 | 2214.66 | **4.519** |

`notes/review-conjC-r4-audit.md` ("a real bound, but far below the $L[1/3]$ barrier") and the current
STATUS paragraph have this inverted; so does the phrase "Gemini offers a weaker replacement". Fix it.

What *is* true is the hypothesis cost: Theorem E is a theorem of $\mathcal{M}_r^{Q+}$, not of
$\mathcal{M}_r^Q$. Two independent anchors reduce the exposure:
* **D2's Theorem 2(3)** — graded `checked and correct` by its verifier — derives the **same constant**
  $(1/\sqrt2-o(1))\sqrt{n\ln n}$ in $\mathcal{M}_r$ with **no** (N5$_r$), under
  $t > \Sigma_{\max}$ for *all* active pairs **and** box-filling $E \ge c_0(2A)^t$. Those are the two
  hypotheses $\mathcal{M}_r^Q$ lacks.
* **D2's Theorem 2(1)** raises a quantifier point I accept as a scope caveat: the $t>\Sigma$ claim must
  be stated with $\Sigma_{\max}$ over all active pairs. If $t > d_1+d_{i^*}$ for the pigeonholed pair
  only while some active subset has $\max(d_i+d_j) \ge t$, an algorithm restricted to that subset is
  back in the $t \le \Sigma$ regime. I did not independently verify D2's construction here (its
  verifier graded Theorem 2(1) `checked and wrong` for including $t=2$ and using passive sides), but
  the *quantifier* observation stands on its own and costs nothing to respect.
* **D2's own Theorem 2(2)** (constant $1$) is indeed FATAL as its verifier says; the correct constant
  under those hypotheses is $1/\sqrt2$, and D2's Section 3 proves only that. Not usable as stated.

Theorem F ($2\cdot3^{-4/3} = 0.46224$, uniform in $t,\kappa$) is stated for $r = 2$ only and also needs
(N5$_r$); sa-highdeg's own GAP G4 declines it for $r>2$. I do not strengthen it.

---

## 5. Where each hypothesis is actually needed (summary table)

| Hypothesis | Needed for | Satisfied by real algorithms? | Status |
|---|---|---|---|
| (N1$_r$)/(N1$^{SQ}$) | defines $S_i$, $\hat S_{j,i}$ | proved as a theorem for full boxes (D3 Prop 1) | proved for boxes; **assumed** for lattice-restricted $\mathcal{A}_j$ |
| (N2$_r$)/(N2$^{SQ}$) | all counting | — | **heuristic**, strictly stronger than (N1)+Dickman (§2.2) |
| (N3$_r$)/(N3$^{SQ}$) | relations $>$ unknowns | yes | heuristic (sufficiency of rank) |
| (D) disjointness | keeps $E$ honest | yes | model axiom; kills D1's family |
| (SQ-R) $x_j = o(n)$ | $\kappa_jx_j = o(\sqrt{x_jn})$ | yes, by $n^{1-o(1)}$ margin | mild |
| (SQ-$\kappa$) $\kappa_j = O(1)$ or $o(\sqrt{n/x_j})$ | Lemma SQ-2(B) | $\kappa = 1$; $\kappa=2$; $\kappa=\Sigma/t$ | **genuine** (§3.3); $\kappa = d+1$ exists but has $t\le\Sigma$ |
| (SQ-U) $x_j \ge (1-o(1))e$ | the constant $0.96150$ | **yes** for real special-$q$ (equality) | **genuine and load-bearing**; droppable at $0.72112$ (§3.2) |
| (SQ-T) $t$ bounds | error terms, C2 | yes | technical |
| (N5$_r$) forced-divisor smoothness charge | the whole $t>\Sigma$ conclusion | charges $1$ to GNFS/MNFS/special-$q$ | **added axiom**, sa-highdeg GAP G5 |
| box-filling $E \ge c_0(2A)^t$ | D2 Thm 2(3) | yes for box sieves, no for sparse subsets | alternative to (N5$_r$) |
| $t > \Sigma_{\max}$ (all active pairs) | D2 Thm 2(1,3) | vacuous for GNFS ($t=2$) | **quantifier fix**, adopt |

---

## 6. Numerics index

| check | file | content |
|---|---|---|
| A1, A3, A4 | `out/sascope_theta.log` | $\theta$-law by direct optimisation; D1 family de-duplication; $\sqrt{n\ln n}$ vs $L$ |
| A1$'$, A2$'$ | `out/sascope_theta2.log` | leading-order $\theta$-law; D1 family $\to \theta = 1/2$ |
| B | `out/sascope_delta.log` | artefact rebuilt exactly; $\mathcal{L}\cap\mathcal{B}(\mu A_1) \subseteq \Delta$ certificate; contested ambient ratios reproduced |
| C | `out/sascope_d2thm1.log` | D2 Theorem 1 rebuilt exactly; useful vector at $+0.000$, cofactor $1$; Minkowski product tight |
| D, D2 | `out/sascope_kappa.log` | $\kappa = d+1$ exact divisibility ($60/60$, $d\le13$); height absorption $h_2 \ge n + d\ln q$; where SQ-2(B) goes negative |
| E1–E5 | `out/sascope_fixedpoint.log` | $(3/8)^{1/3}$ fixed point: grid search, closed form, per-$\theta$ branches |

All exact algebra at $25$–$40$ bits with exact integer/`Fraction` arithmetic. Scripts:
`scripts/sascope_{theta,theta2,delta,d2thm1,kappa,fixedpoint}.py`.

---

## 7. Adversarial self-pass

1. *"You claim (N2$^{SQ}$) covers the exceptions — did you check it is applied to all of $\mathcal{A}_j$
   and not to $\mathcal{A}_j \setminus \mathcal{E}_j$?"* Re-read `sa-specialq` §2.4 and D3 §1 verbatim.
   Both read `#{a ∈ A_j : ...}` over the whole set, with no exception clause. Confirmed.
2. *"Then (N1)+(N2) may be jointly inconsistent: if $|\mathcal{E}_j| > E_j\rho(\hat u)$ and the
   exceptional elements are smooth, (N2) is violated by (N1)-legal data."* **Accepted, and stated in
   §2.2.** This is the honest content of Objection 1. It does not break the theorem (the theorem
   assumes (N2)); it bounds how much the model can be trusted. Recorded as **GAP G4**.
3. *"Is $\theta$ well defined? Lemma SQ-1's $j^*$ is the $\rho$-maximiser, not the $x$-minimiser."*
   Correct; $\theta := x_{j^*}/e$ for the $j^*$ the lemma produces, and the lemma's max is restricted
   to $J = \{j : M_{j,i^*}\ge1\}$ (free). §3.2 uses (SQ-S) at that same $j^*$ and that same side $i^*$,
   so the two constraints are about one lattice and one side. Checked.
4. *"Theorem SQ-1$''$ uses $e_j \le x_j$ — but $x_j \ge e_j + \ell_j$, so you discarded $\ell_j$."*
   Yes, deliberately: discarding $\ell_j \ge 0$ is in the adversary's favour, so the constant is a
   valid lower bound and real special-$q$ (where $\ell_j = \ln q > 0$) does strictly better.
5. *"Does (SQ-S) hold for real special-$q$?"* Needs $E_j\rho(\hat u) \ge 1$, i.e.
   $e - \ln Q \ge \hat u\ln\hat u \approx \beta$; at the extremal parameters $e = 0.96L$,
   $\beta = 0.48L$ this is $\ln Q \le \beta$, i.e. the special-$q$ are factor-base primes — exactly the
   real case. So (SQ-S) is faithful.
6. *"$(3/8)^{1/3}$ inherits D3 Lemma 5(2); are its $o(1)$'s uniform in $\alpha = \sqrt{\theta/2}$?"*
   Lemma 5(2)'s $\varepsilon_1 = \alpha/60$ and the $\beta$-window $\varepsilon_1 L < \beta < 2.1L$
   shrink with $\alpha$. (SQ-S) keeps $\theta \ge$ a positive absolute constant at the optimum
   ($\theta = 1/3$), so $\alpha \ge \sqrt{1/6}$ and the window is non-degenerate — but I did **not**
   re-derive Lemma 5(2) with $\alpha$ as a free parameter. **GAP G1.**
7. *"Your emptiness certificate is one 25-bit $N$ at one degree vector."* Yes. The mechanism is an
   identity (Lemma B) and the certificate is rigorous *for that lattice*; `out/sahd_minima.log`
   independently shows the same profile across $(1,2),(1,3),(2,2)$ and $t = \Sigma\ldots\Sigma+3$ with
   correct $t=\Sigma$ controls. No large-$N$ verification: **GAP G5**.
8. *"You say the artefact is not killed by geometry, yet you also say it produces nothing. Which?"*
   Both, and they are compatible: geometry kills the *generic* ideal choice (§4.1, measured, end-to-end
   run gives $0$ relations and $0$ factors); it does **not** kill the *principal-aligned* choice
   (§4.2), which is excluded only by (N5$_r$) or by D2 Thm 2(3)'s hypotheses. I resisted the
   temptation to let the first result stand in for the second.
9. *"Did you verify D1's and D2's constructions yourself rather than trusting the verdict files?"*
   Yes for D1 Prop 4(3) (CHECK D), D1 Prop 3's $\theta$ and de-duplication (CHECKS A2$'$, A3), and D2
   Theorem 1 (CHECK C). I did **not** rebuild D1 Prop 3's full $r = 2Q+2$ polynomial family or D2
   Theorem 2's weighted-sum proof; for those I rely on the in-repo verdicts plus the structural
   arithmetic. **GAP G6.**
10. *"Lemma A (every forcing is ideal-theoretic) is the hinge of §4.1 — did you re-derive it?"* No.
    I checked its *use* (direction $\mathcal{L} \subseteq \mathcal{L}_{\max}$) and sa-highdeg's own
    re-derivation in its §6 item 4, but did not re-derive the $\mathbb{Z}_p$-valuation argument.
    **GAP G7.** It is not needed for §4.1's certificate, which is computed on the explicit
    $\mathcal{L}$ directly.
11. *"Is $(3/8)^{1/3}$ actually new, or is it D1's $(4/9)^{1/3}$ under another name?"* It is strictly
    smaller and it is a *lower bound that holds*, whereas $(4/9)^{1/3}$ was offered as an *upper* bound
    on what the chain forces. They coincide only at $\theta = 1/2$, the crossing of the two branches
    (CHECK E4/E5). Do not conflate them.

**GAPs, all of them.**
* **G1.** D3 Lemma 5(2) not re-derived with $\alpha$ free; the uniformity of its $o(1)$'s in $\theta$
  is assumed. Affects Theorems SQ-1$'$ and SQ-1$''$.
* **G2.** Lemma SQ-2(B)'s extreme-$\Sigma$ error bookkeeping (sa-specialq's own GAP) inherited unchecked.
* **G3.** (SQ-S) needs $\hat u_{j^*,i^*} \ge (1/\sqrt2-o(1))\sqrt{x_{j^*}n}/\beta_{i^*}$, hence (SQ-R)
  and (SQ-$\kappa$) *at $j^*$*. Nothing is claimed for chains where those fail at the contributing lattice.
* **G4.** (N1)+(N2) joint consistency at small $E_j$ (§2.2) is open; (N2) remains a heuristic.
* **G5.** Exact numerics at 25–40 bits only; no large-$N$ verification.
* **G6.** D1's Prop 3 polynomial family and D2's Theorem 2 proofs not rebuilt; in-repo verdicts relied on.
* **G7.** sa-highdeg Lemma A not re-derived. Also its GAP G2 (monic), G3 (coprime ideal norms),
  G6 (skew) are inherited unexamined.
* **G8.** Citations (Pollard, Franke–Kleinjung, de Bruijn, Rosser–Schoenfeld, Mahler) unverified — no
  network. Only the in-repo `sources/integer_factorization/paper.txt` quotations are checked.
* **G9.** $\Sigma_{\max}$ quantifier fix adopted on D2's structural observation; its Theorem 2(1)
  construction was graded wrong by its own verifier and I did not repair it.

---

## 8. CORRECT SCOPE OF WALL II

*Publishable statement. Every clause below is either proved in-repo against axioms named here, or
marked as hypothesis/heuristic. Nothing is asserted beyond that.*

**Wall II — smoothness by construction (index calculus): scope as of 2026-12-16.**

The $L_N[1/3]$ *exponent* statement and the counting core are not in dispute: the pigeonhole, the
Dickman tail bound and the optimisation that turns "a side with $S \ge \alpha\sqrt{en}$ and more than
$\pi(B)$ smooth norms" into $e \ge (16\alpha^2/9)^{1/3}n^{1/3}(\ln n)^{2/3}$ are machine-checked in
Lean 4 (9 theorems, 3 standard axioms, constant verified tight), modulo an explicit $\rho \le 1$
hypothesis. All constants below are instances of that one machine-checked map $\alpha \mapsto
(16\alpha^2/9)^{1/3}$.

All statements are **conditional on the model's smoothness heuristic (N2)**, which bounds the count of
simultaneously smooth norms over the *whole* sieved set by the Dickman product. (N2) is strictly
stronger than "(N1) + Dickman": the natural derivation leaves an exception term that, over a chain of
$k$ lattices, is $\ge k$. That is the standing heuristic exposure and it is the same in the
single-lattice and multi-lattice models; it is not a special-$q$-specific defect.

Write $L := n^{1/3}(\ln n)^{2/3}$, $n = \ln N$.

**(1) Single-lattice box sieves — PROVED (in $\mathcal{M}_r$).** For every $N$, every $r = r(N)\ge2$,
every $t \ge 2$, every skew, arbitrary per-side smoothness bounds and arbitrary adaptive testing, and
any linear-algebra exponent $\omega \ge 0$:
$\ln\mathrm{Cost} \ge ((8/9)^{1/3}-o(1))L = (0.96150-o(1))L$; and
$\ge ((16/9)^{1/3}-\varepsilon)L = (1.21141-\varepsilon)L$ for $N$ outside a set of size
$\le X^{1-\varepsilon/2}$ in $[X,2X]$, when $t = o(n^{1/6}(\ln n)^{1/3})$.
Hypotheses: (N1$_r$) — a *theorem* for full skewed boxes — (N2$_r$), (N3$_r$).
This covers classical GNFS/SNFS, Coppersmith MNFS, and all $t \le \Sigma$ geometry.

**(2) Multi-lattice / special-$q$ chains — PROVED, with the chain-uniformity hypothesis now priced.**
In $\mathcal{M}_r^{SQ}$ (chain of $k$ lattices, unbounded $k$, unbounded indices $D_j$, per-lattice
re-randomisation of skew/box/forced divisors, disjoint sieved sets, cost charged at $\omega = 2$):
* with **(SQ-U)** $x_j \ge (1-o(1))e$ — which real special-$q$ sieving satisfies with equality, since
  the $q$'s of a given size cover the box — the constants of (1) hold **verbatim**: $0.96150$ for all
  $N$, $1.21141$ off the exceptional set. No condition relating $\kappa$ to $\Sigma/t$, and no
  condition relating $t$ to $\Sigma$, is required.
* **with (SQ-U) dropped entirely**, the barrier survives at
  $\ln\mathrm{Cost} \ge ((3/8)^{1/3}-o(1))L = (0.721125-o(1))L$, extremal at $x_{j^*}/e = 1/3$. The
  general law is $(8\theta/9)^{1/3}$ with $\theta := x_{j^*}/e$, capped below by the model's own (N2)
  saturation.
Further hypotheses: **(SQ-R)** each lattice's sieving region has log-area $x_j = o(n)$ (real NFS:
$x_j \asymp L = n^{o(1)}$, a margin of $n^{1-o(1)}$); **(SQ-$\kappa$)** payment rate
$\kappa_j = O(1)$, or $o(\sqrt{n/x_j})$ — a **genuine** restriction, since $\kappa = d+1 \to \infty$
is reachable in $\mathcal{M}_2$, though every known instance of that has $t \le \Sigma$ and is covered
by the height-absorption route (the forced divisor divides $\mathrm{Res}(f_1,f_{i^*})$, so the gain is
paid back in the Mahler heights); **(SQ-T)** $t = o(\sqrt n/(\ln n)^2)$, plus D3's own $t$-bound and
exceptional set for the $1.21141$ branch.
*The $(4/9)^{1/3} = 0.76314$ family offered against this is not a counterexample: it sits at
$x_j/e \to 1/2$, violating (SQ-U) by exactly the factor $2$ that produces its constant; its union
holds only $\approx E^{1/2}$ distinct elements, violating disjointness; and it carries $\kappa = 0$ on
both of its used sides. It is a feasible, non-extremal point of the law above.*

**(3) The regime $t > \Sigma$ with a forced divisor — NOT CLOSED in $\mathcal{M}_r^Q$; closed only
under an added charge.**
* **Confirmed by both sides, and verified exactly:** for $t > \Sigma := d_1+d_{i^*}$ the sublattice
  $\Delta = f_1f_{i^*}\cdot\mathbb{Z}[x]_{<t-\Sigma}$ has rank $t-\Sigma$, lies in every forcing
  lattice, is short ($\lambda_j \le 2^\Sigma e^H$), and both norms vanish identically on it.
* **Complement sieving is not an escape.** On the explicit artefact, $\mathcal{L}\cap\mathcal{B}(\mu A_1)$
  is contained in $\Delta$ *exactly*, for every $\mu$ up to $\approx10^{7}$ — i.e. for every
  $\mu = \mathrm{poly}(n)$, the artefact's whole cost claim — so the complement is **empty**, not thin.
  (The $10^{-4}$–$10^{-10}$ figures measure $\Delta$'s share of the *ambient* box $\mathbb{Z}^t$,
  which is the wrong denominator: the forced divisors hold only on $\mathcal{L}$.) An algorithm that
  leaves $\mathcal{L}$ has no forced divisor and is covered by (1).
* **But degeneracy is established only for generic (freely chosen, $\mathfrak{p}^k$-type) ideals.** The
  Minkowski step bounds $\lambda_t$ and the product of the useful minima, not the shortest useful
  vector; there exist principal-ideal-aligned forcing lattices with a useful vector of radius exactly
  $A_1$ and cofactor $1$ (verified in exact arithmetic, with the Minkowski product tight). This is the
  original report's own GAP G1 and it is real.
* **What closes the regime, and at what price.** Charging the forced divisor's own smoothness once, at
  the model's own Dickman rate — axiom (N5$_r$), which charges $1$ to GNFS, Coppersmith MNFS and real
  special-$q$ and $e^{7\cdot10^5}$ to the artefact — gives
  $\ln\mathrm{Cost} \ge (1/\sqrt2-o(1))\sqrt{n\ln n}$ for $t > \Sigma$, which is **far above** the
  $L[1/3]$ barrier ($\sqrt{n\ln n}/L = n^{1/6}(\ln n)^{-1/6} \to \infty$; $1.6\times$ at 1024 bits,
  $4.5\times$ at $2^{20}$ bits). **(N5$_r$) is an added axiom, not a theorem of $\mathcal{M}_r^Q$.**
  Independently, the same constant is obtained in $\mathcal{M}_r$ with no added axiom under
  $t > \Sigma_{\max}$ (over *all* active pairs, not just the pigeonholed one) together with box-filling
  $E \ge c_0(2A)^t$.
* **Therefore:** the $t > \Sigma$ regime with a genuinely free single forced divisor and
  $\max(d_1,d_{i^*}) \ge 2$ **remains open in $\mathcal{M}_r^Q$ as originally stated**, narrowed to the
  principal-aligned case. It is closed in $\mathcal{M}_r^{Q+} = \mathcal{M}_r^Q + $(N5$_r$), and closed
  in $\mathcal{M}_r$ under $t > \Sigma_{\max}$ + box-filling. **No real algorithm lives there:**
  classical GNFS sieves $t = 2 \le \Sigma$, and Coppersmith MNFS has no forced divisor at all.

**(4) Bracket, unchanged.** Charging linear algebra at $\omega = 2$ makes the in-model optimum
$((92+26\sqrt{13})/27)^{1/3} = 1.9018836$, exactly Coppersmith's MNFS constant. With the lower bounds
above, the truth for box-type sieves is bracketed in $[1.2114, 1.9019]$ off the exceptional set and
$[0.9615, 1.9019]$ for all $N$. GRH cannot weaken any of it (absorption lemma: gains of size
$o(u\log u)$ are absorbed). The withdrawn factor-2 density-rigidity transfer stays withdrawn.

**(5) What is genuinely open.**
(a) Fully non-uniform chains in which the per-lattice sets are too small for (N2) to be a density
statement — i.e. the regime where (N1)+(N2) may be jointly inconsistent (§2.2). This is a model
question, not an algorithm question.
(b) $t > \Sigma$ with a principal-aligned forced divisor and $\max(d_1,d_{i^*}) \ge 2$, in
$\mathcal{M}_r^Q$ without (N5$_r$) and without box-filling.
(c) $\kappa_j$ unbounded *together with* $t > \Sigma$ (no instance known; (SQ-$\kappa$) is needed only
there).
(d) The level-set bound sa-n4r identified — how many points of a lattice in a box can have $|N_i|$
within a constant factor of its minimum — which would close (b) by counting instead of by axiom.
(e) The constant between $1.2114$ and $1.9019$.

**(6) One-line version for the abstract.** *The $L[1/3,(8/9)^{1/3}]$ barrier is proved, conditional on
the model's Dickman heuristic, for single-lattice box sieves at every $r$, $t$, skew and smoothness
profile, and for special-$q$ chains of unbounded length and index under a chain-uniformity hypothesis
that real lattice sieving satisfies with equality — and at $L[1/3,(3/8)^{1/3}]$ without it. The regime
in which the sieved degree window exceeds the sum of two side degrees and a forced divisor is chosen
freely is covered only after the model is charged for the forced divisor's own smoothness; no known
algorithm lies in that regime.*

---

## CLAIMED RESULTS

**Adjudications.**

1. **Objection 1 (exception-set accumulation vs Lemma SQ-1): REFUTED.** (N2$^{SQ}$), like (N2$_r$), is
   imposed on all of $\mathcal{A}_j$; Lemma SQ-1's proof never counts (N1)-exceptional elements.
   D1's Proposition 2(2) assumes an axiom the model does not have. Lemma SQ-1 and Theorem SQ-1 stand
   as proved, under their stated hypotheses.
2. **Objection 1's residue, upheld and quantified: (SQ-U) is load-bearing.** The audit's
   $(4/9)^{1/3} = 0.76314$ is exactly $(8\theta/9)^{1/3}$ at $\theta = x_j/e = 1/2$, and its family
   sits there; the family additionally violates disjointness (D) (union $\approx E^{1/2}$ distinct
   elements) and has $\kappa = 0$ on both used sides. It refutes nothing and discovers nothing new.
3. **Theorem SQ-1$'$ ($\theta$-law), new.** With (SQ-U) replaced by $\theta := x_{j^*}/e$:
   $\ln\mathrm{Cost} \ge ((8\theta/9)^{1/3}-o(1))L$, and $((16\theta(1-\varepsilon/2)/9)^{1/3})L$ off
   the exceptional set. Verified numerically to 7 digits at $\theta = 1, 0.75, 0.5, 0.25$.
4. **Theorem SQ-1$''$ (chain-uniformity-free barrier), new and sharp.** With (SQ-U) **dropped**, using
   only the model's own (N2$^{SQ}$) via the saturation consequence (SQ-S) $e_j \ge (1-o(1))\hat u\ln\hat u$:
   $\ln\mathrm{Cost} \ge ((3/8)^{1/3}-o(1))L = (0.7211248-o(1))L$, extremal at $\theta = 1/3$,
   $\beta_{i^*} = \tfrac23e$, from $9\theta(1-\theta)^2c^3 = \tfrac12$ and
   $\max_\theta\theta(1-\theta)^2 = 4/27$. Confirmed by an assumption-free grid search
   ($c = 0.7211248$ at $\theta = 0.33333$, $b/c = 0.66667$) and by the branch table (switch at
   $\theta = 1/2$, where the two branches cross at $(4/9)^{1/3}$ exactly).
5. **(SQ-$\kappa$) is a genuine hypothesis.** $\kappa = d+1 \to \infty$ is reachable in
   $\mathcal{M}_2$ (D1 Prop 4(3)), verified exactly for $d = 2,3,5,8,13$ ($60/60$ points,
   $q^d \mid N_2(a)$), and at $\Sigma \asymp (n/\ln n)^{1/3}$ Lemma SQ-2(B)'s bound goes negative. But
   every such instance has $t = 2 \le \Sigma$ and is covered by the height-absorption route:
   $q^d \mid \mathrm{Res}(f_1,f_2) = f_2(1) = pNq^d$ forces $h_2 \ge n + d\ln q - d\ln2$, verified
   exactly in every row.
6. **Objection 2's mechanism (complement sieving): REFUTED, with a certificate.** The contested ratio
   used the ambient $\mathbb{Z}^t$ box as denominator (reproduced exactly: $1.08\cdot10^{-4}$,
   $1.23\cdot10^{-7}$, $1.25\cdot10^{-10}$). Inside the forcing lattice,
   $\mathcal{L}\cap\mathcal{B}(\mu A_1) \subseteq \Delta$ **exactly** for all $\mu \le \approx10^{7}$
   (Gram–Schmidt certificate on the rebuilt artefact; $\approx10^{22}$ sieved points, all with both
   norms zero). An algorithm leaving $\mathcal{L}$ loses the forced divisor and is covered by
   Theorem C1. **sa-highdeg's argument does need the algorithm to be inside a forcing lattice, and
   that is correct, not a limitation.**
7. **Objection 2's conclusion: UPHELD, for a different reason.** Theorem C(2)/(3) bounds $\lambda_t$
   and the product of the useful minima, not the shortest useful vector. D2's Theorem 1 is correct:
   rebuilt in exact arithmetic, a principal-aligned forcing lattice at the artefact scale has a useful
   (non-$\Delta$) vector at radius exactly $A_1$ with cofactor product $1$, against Theorem C(2)'s
   predicted $e^{+16.64}$, with the Minkowski product tight ($0 + 24.960 + 24.960 = (\Sigma-1)H$).
   This is sa-highdeg's own GAP G1. **"The $t>\Sigma$ artefact is degenerate" is established for
   generic ideals only**; the spotcheck's unqualified ACCEPT overstates the report, which hedges
   correctly in its §4 and §6.
8. **The fallback bound: arithmetically correct, and inverted in the review note.**
   $(1/\sqrt2-o(1))\sqrt{n\ln n}$ is **above** the $L[1/3]$ barrier by $n^{1/6}(\ln n)^{-1/6} \to \infty$
   ($1.605\times$ at 1024 bits, $4.519\times$ at $2^{20}$). It is a theorem of $\mathcal{M}_r^{Q+}$,
   i.e. it needs the added axiom (N5$_r$). D2's Theorem 2(3), graded `checked and correct` by its own
   verifier, gives the same constant in $\mathcal{M}_r$ with no added axiom under $t > \Sigma_{\max}$
   plus box-filling. D2's Theorem 2(2) (constant $1$) is indeed fatally wrong, as its verifier found.
9. **Correction to `paths/sa-n4r/REPORT.md` negative claim 6.** "The useful region genuinely contains
   $\approx E$ lattice points with $\hat u_i \le 1$" is unsupported: `out/n4r_params.log` records
   parameter consistency only and `scripts/n4r_params.py` performs no lattice-point count. Result 6 is
   contradicted by the §4.1 certificate for the generic artefact and should read "the model's
   inequalities do not forbid $E$".
10. **Procedural.** Both audit *verdict* files already contained much of this — `D1.verdict.md` FATAL 1
    states that D1 exhibits zero counterexamples to Theorem SQ-1, and FATAL 4 that its family has
    $\kappa = 0$ on both used sides. The review note's "two objections survive the lack of access"
    should have been checked against them.

**Not claimed.** I do not claim (N2) is derivable; I do not claim (N5$_r$); I do not claim the
$t > \Sigma$ principal-aligned case is closed; I do not claim Theorem F's $0.46224$ for $r > 2$; I do
not claim any constant above $1.2114$; I did not verify any external citation.
