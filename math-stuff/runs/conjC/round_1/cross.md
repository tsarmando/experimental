# Cross-draft verification of D1–D4 (many-ring barrier, Conjecture C)

All four drafts were cut off at about 28k characters. The verdicts below cover only the visible text. Wherever a draft's main theorem fell past the cut, that is marked **NOT VISIBLE** rather than counted as an error.

---

## 1. Blind spots shared by several drafts

**B1. "Relations > unknowns" is only a sufficient condition for a dependency, not a necessary one.**
- D1, D3 and D4 all treat $R > \sum_{i\in I}\pi(B_i)$ as necessary.
- D1 and D4 claim that letting the effective bounds $Y_i$ or $B_i$ be chosen after the fact *excludes* the pitfall "dependencies live on primes $\le Y\ll B$". It does not. Even restricted to its own support, a dependency can exist with far fewer rows than $\pi(Y)$: two equal rows, or one norm that happens to be a square, are enough.
- The honest position is to state (N3) as a **heuristic axiom** ("generic rows"). It should be marked as an axiom, not a theorem, in every draft.

**B2. (N1) is assumed where it has not been proved.**
- D3's Proposition 1 proves (N1) only for the **full** box, and only when $\min(A_0,A_{t-1})/d_i\to\infty$. The model guarantees only $A_0, A_{t-1}\ge 1$, so very skewed boxes are not covered.
- D1 allows **arbitrary** subsets $\mathcal S\subseteq\mathcal B_{\rm prim}$ (it claims to cover special‑q and sub-sampling) but simply imposes (N1) on $\mathcal S$. An adversarial $\mathcal S$ made of small-norm elements breaks it. GAP.
- D4 uses the full box. D3 requires $\mathcal S$ to be dense, which is the most consistent choice.
- The reverse direction is safe: $E\le(3A)^t$ gives $\ln A\ge e/t-\ln 3$ for any $\mathcal S$.

**B3. The $O(d^2)$ slack in the counting and lattice bounds.**
- D2 (through $\psi(d)=\tfrac12 d^2+\dots$) and D4 (Lemma 4) both bound coefficients with Mahler's inequality $|c_k|\le\binom dk M$. This costs $\ln\prod_k\binom dk\sim d^2/2$.
- The result is vacuous for $d\gtrsim\sqrt n$, which is exactly the regime of the $L[1/4]$ artefacts.
- I believe Chern & Vaaler (2001, *J. reine angew. Math.* 540, 1–47), on the volume of the Mahler-measure star body, give a volume of only $e^{O(d\ln d)}$. That should cut this loss to $O(d\ln d)$; worth checking. Right now the large-degree regime is controlled only by the discriminant/potential lemmas (D1 Lemma 2, D3 Lemma 2, D4 Lemma 3), not by the lattice bounds.

**B4. The stretch constant 1.9019 probably cannot be reached in this model.**
- Coppersmith's 1.9019 comes from balancing sieving against linear algebra costing about $B^2$. D1 says so itself: "when linear algebra costs $U^2$".
- In $\mathcal M_r$ the linear-algebra exponent is free and the cost is only $E+\sum_a|T(a)|$. An MNFS run that pays nothing for linear algebra can rebalance and should beat 1.9019.
- So a lower bound of 1.9019 is likely false unless the model charges $(\sum_i\pi(B_i))^{2}$. No draft flags this.

**B5. Reducing many rings to one side needs a "drop the lowest-norm side" step.**
- Write $s_i=\#\{a: \text{side } i \text{ smooth}\}$. The relation count is $R=\sum_i s_i-\#\{a:k(a)\ge1\}$.
- Let $i_0=\arg\min_i S_i$, where the $S_i$ are the deterministic (N1) norm thresholds. Since $s_{i_0}\le\#\{a:k(a)\ge 1\}$, we get $R\le\sum_{i\ne i_0}s_i$. So some side $i\ne i_0$ has $s_i>\pi(B_i)$, and on that side $S_i\ge\tfrac12(S_i+S_{i_0})$.
- D4 states this step ("discarding the single minimum-norm side"). D3's Lemma 5 needs it, because its Lemma 4 bounds only pair sums $S_i+S_j$, but the step is **NOT VISIBLE** in D3. It must be checked; without it, D3's arbitrary‑$r$ claim fails.

**B6. Nobody uses pair averaging for moderate $r$.**
- Each element gives $k-1\le\binom k2$ rows, so $R\le\sum_{i<j}P_{ij}$, where $P_{ij}$ counts elements smooth on both sides $i$ and $j$.
- Since $\sum_{i<j}(\pi_i+\pi_j)=(r-1)\sum_i\pi_i$, some pair has $P_{ij}>(\pi_i+\pi_j)/(r-1)$.
- Combined with $\rho(u)\rho(v)\le\rho(u+v)e^{O(u+v)}$, this recovers Theorem A, $(32/9)^{1/3}$, whenever $\ln r=o(n^{1/3}(\ln n)^{2/3})$. It also recovers Theorem B for non-exceptional $N$, because D3's exceptional set is uniform in $r$.
- The best currently achievable statement is therefore a hybrid of this pair bound and the single-side bound of B5.

---

## 2. Contradictions and cross-checks

- **D2 and D4 agree, and show the lattice bound is sharp.**
  - D2's Theorem 3.2 gives $(D+1)H\ge n+\ln(2r+1)-O(D^2)$.
  - D4's Eisenstein family $N=m^d+3$ has $r\asymp N^{1/d}$ polynomials, all with $h\le n/d+\ln4$. Plugging $\ln r\approx n/d$ into D2's bound gives $H\gtrsim n/d$.
  - So D4's family is extremal for D2's bound. But D4's description "zero $\ln r$ penalty" is **misleading**: the baseline height is $n/(d+1)$, not $n/d$, and the family pays exactly $(\ln r)/(d+1)$ over it. D4's Proposition 1(2) also matches $(n+\ln r)/(d+1)$.
  - I checked Proposition 1(1) and it is correct: $f_k(m)=(3k+1)N$, Eisenstein at 3, primitive, and $\|f_k\|_2\le 4m$.
- **The height lemmas compare as follows.**
  - D3 Lemma 2 uses Mahler (1964, *Michigan Math. J.* 11, 257–262): $|\mathrm{disc}\,G|\le D^D M(G)^{2D-2}$, applied to $G=\prod\hat f_i$. It gives $(\Sigma-1)(h_1+h_2)\ge n-\tfrac12\Sigma\ln\Sigma$. I checked it and it is correct, elementary and correctly cited.
  - It matches D1's potential-theory Lemma 2, whose leading factor is about $2d$, and beats D4's Lemma 3 (factor 3, hence $n/(6d)$).
  - D3's $k$-polynomial version, $(\Sigma_k-1)\sum h_i\ge\binom k2 n-\dots$, is about twice as strong as D2's Jensen subset bound for large $k$. The two are consistent.
- **Headline constants.** D4 gets $2/3$ for all $N$, and $(8/9)^{1/3}$ when $d=o(\sqrt n)$. If the B5 step is present, D3 gets $(8/9)^{1/3}\approx0.96$ for all $N$ (using $\alpha=\sqrt2/2$ in $e\ge(16\alpha^2/9)^{1/3}n^{1/3}(\ln n)^{2/3}$; I re-derived this optimisation). This does not contradict D4: D3 simply has the stronger lemma. D1's bounded‑$r$ constant is not visible, but by B6 it should be $(32/9)^{1/3}$.
- **D1 oversteps its assignment.** It says "Theorem D proves no regime for any $r$…", which goes beyond the bounded‑$r$ direction it was given. Treat that as unverified.

---

## 3. Errors in individual drafts (visible parts)

**D4**
- Lemma 4 claims $\prod_{k}\binom Dk\le 2^{D(D+1)/2}$. This is **false** for large $D$: the true value is $e^{(1/2+o(1))D^2}\approx 2^{0.72D^2}$, and the stated bound does not follow from $\binom Dk\le 2^D$, which gives $2^{D(D+1)}$. The first term of Lemma 4 is therefore overstated. It should be about $-D/2$, not $-(D/2)\ln2$.
- The $Y_k\ge1$ argument in the same proof is garbled, though the underlying idea is fine.
- Proposition 1(2) produces primitive lattice polynomials but never proves they are **irreducible**, so it does not yet give an admissible $\mathcal M_r$ family. GAP.

**D3**
- Lemma 4(2), the non-exceptional case, assumes $t=o(n^{1/6}(\ln n)^{1/3})$ without justification. GAP for large $t$.
- Proposition 1's hypothesis is not implied by the model (see B2).

**D2**
- Theorem 3.2 needs the embedded polynomials to span $\mathbb R^{D+1}$. Without that assumption, nothing is proved.
- The order-statistic bound in Theorem 2.3(2) contains $n$ only when $f=x$ is present. Otherwise it gives just $\ln k/(d+1)$. So per-side lower bounds of the form $h_{(k)}\gtrsim(n+\ln k)/(D+1)$, which is what (N1) needs, are **not** delivered.
- I checked Lemmas 1.1, 1.2, 2.1, 2.2 and 3.1 (the fiber induction) and they are correct.

**D1**
- Lemma 0 is correct; I checked the bound $\sum_p p^{-2}<109/225$.
- Proposition 1, Lemma 1 and the visible part of Lemma 2 are correct. The circle-measure energy argument is valid, and its constants combine to $(2+1/d_i)$ and $\Sigma\ln\Sigma$ as stated.
- The MNFS coverage arithmetic is consistent: $u_1\ln u_1\approx\frac{2}{3\delta c}n^{1/3}(\ln n)^{2/3}$, and adaptive testing keeps the cost at $(1+o(1))E$.

---

## 4. Relative strength

- **Strongest height tool:** D3 Lemma 2, followed by D1 Lemma 2, then D4 Lemma 3.
- **Strongest lattice / counting results:** D2. They are sharp up to $O(D^2)$, as D4's family confirms.
- **Best arbitrary‑$r$ constant:** D3, about 0.96, conditional on B5 being in the part that was cut.
- **Best model specification:** D1 (it is the only one with an adaptive-testing cost rule and full MNFS coverage), followed by D4 (post-hoc $Y_i$).

---

## 5. Verdicts

**DRAFT D1: ACCEPT** — The model is precise, covers Coppersmith's MNFS with an adaptive cost rule, and the visible lemmas are correct. Required fixes:
- (N1) for arbitrary $\mathcal S$ (B2).
- Restate (N3) as a heuristic axiom (B1).
- Drop or substantiate the claims about any $r$ ("Theorem D").
- The bounded‑$r$ theorem is not visible; it should reach $(32/9)^{1/3}$ via B6.

**DRAFT D2: ACCEPT** — It meets its direction: the determinant‑$N$ lattice bound is proved, and D4's construction shows it is sharp. Limitations to state:
- The $O(D^2)$ slack (B3).
- The spanning hypothesis in Theorem 3.2.
- No per-side order-statistic bound containing $n$, so it is not yet directly usable in (N1).

**DRAFT D3: ACCEPT** — It has the strongest pair-height lemma (Mahler-discriminant, correct and cited) and an exceptional set that is uniform in $r$. Conditions:
- The step reducing to a single side while avoiding the lowest-norm side must be verified in the part that was cut (B5).
- The restriction on $t$ in Lemma 4(2) and the hypothesis of Proposition 1 are GAPs.

**DRAFT D4: ACCEPT (with mandatory corrections)** — It answers its direction (no counterexample; the artefacts are explained by the cycle-rank argument and the lowest-norm-side argument), and Proposition 1(1) is correct and informative. Mandatory corrections:
- Fix the false $\prod\binom Dk\le2^{D(D+1)/2}$ in Lemma 4.
- Prove irreducibility in Proposition 1(2).
- Reword "zero $\ln r$ penalty".
- Its constant $2/3$ is dominated by D3's.