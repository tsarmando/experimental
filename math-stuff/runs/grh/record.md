# Record of attempts

(empty)

## [round 1] D1: G1: under GRH for Dirichlet L-functions, prove a rigorous Las Vegas factoring bound L_N[1/3, c] with c as small as you can establish (target: well below 105, ideally near (64/9)^{1/3} = 1.9230), by re
verdict: REJECT; cross: REJECT
fatal objection: n/a
draft: round_1/D1.draft.md

## [round 1] D2: G2: under GRH, improve the deterministic factoring exponent below N^{1/5}, using polylog deterministic quadratic nonresidues (Ankeny) and now-unconditional class-group analyses; or prove that the Poll
verdict: REJECT; cross: REJECT
fatal objection: false as stated by a concrete $t=0$ counterexample, and its proof from Lemmas B1–B2 fails across both the $W \ge X$ and $\theta \ge 1/2$ parameter regimes).
- **Theorem 3:** (a) **checked and correct** (conditional on GAP-3); (b) **checked and wrong** (unproved and false universality claim); (c) **checked and correct** (explicit non-claim / accurate status remark).
- **Lemma A1:** **checked and wrong** (first bound $|\log L(1,\chi_D)-S(x)| \le \varepsilon(x)$ is **checked and correct** for all $2 \le x \le q$; second bound $W \le 3\varepsilon\hat h \ll \sqrt q\log^3 q/\sqrt x$ is **false** for
draft: round_1/D2.draft.md

## [round 1] D3: G3: decide whether GRH permits alpha < 1/3. Either exhibit a GRH-conditional algorithm with alpha < 1/3, naming exactly which axiom of model M_r (N1_r norm size, N2_r Dickman smoothness, N3_r relation
verdict: REJECT; cross: REJECT
fatal objection: 1. **Explicit Counterexample to Theorem 3(2) and Proposition 1 (as stated in Sections 2 and 3).**
   Both **Theorem 3(2)** (Section 2) and **Proposition 1** (Section 3) state that under $\mathrm{GRH}_{\mathrm{Dir}}$ (treated as a theorem for this run), for *every* abelian extension $K/\mathbb{Q}$ of degree $d = [K:\mathbb{Q}] \ge 1$ and conductor $q_K \ge 1$, whenever $M \ge B \ge 4$, $B \ge d^2(\ln(q_K B))^4$, $u = \frac{\ln M}{\ln B} \ge 3$ ($u \to \infty$), and $u\ln u \le B^{1/4}$, the count $I_K(M,B)$ of $B$-smooth integral ideals of $\mathcal{O}_K$ of norm $\le M$ satisfies
   $$I_K(M,B)
draft: round_1/D3.draft.md

## [round 1] D4: G4: audit which steps of the Cogentic L[1/3] construction (Siegel-free hybrid smooth weight Lemma 3.2/3.5; Stark-Chebotarev square certification in Section 5; the 3-adic Newton-Hensel square roots) be
verdict: REJECT; cross: REJECT
fatal objection: **Claimed Result 3 is false at $d = 2$ (explicit counterexample) and unproved for Galois extensions $K/\mathbb{Q}$ of degree $d \ge 3$.**
Draft D4 states as Claimed Result 3:
> *"3. **(Unconditional)** Square certification over $K$ of degree $\ge 2$ involves non-abelian Artin L-functions $L(s,\mathrm{Ind}\chi_v)$; for $d \ge 3$ non-Galois and for $d = 2$ with $N(v)\notin K^{*2}$, the closure is non-abelian. So its effective Chebotarev content is **not discharged**: no GRH-quality error, no polylog least prime, and no real-zero exclusion outside Stark's window."*

This fails in two independent 
draft: round_1/D4.draft.md
