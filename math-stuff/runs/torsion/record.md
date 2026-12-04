# Record of attempts

(empty)

## [round 1] D1: Prove T1 (ECM averaged over p in [X,2X] and random curves) with explicit c(A) > 0.
verdict: REJECT; cross: REJECT
fatal objection: 1. **Unproved flat-triple cases in Lemma 1(3) and Theorem 1(1), contradicting the self-reported `GAP` count of $0$:**
   In Section 1, Models 2a, 2b, 3a, and 3b at a fixed prime $p$ are defined as **two-stage** probability distributions (first sample a smooth curve $(a,b) \in \mathcal{S}_p$ or $\mathbb{F}_p$-isomorphism class $[E]$ uniformly, then sample $P$ uniformly from $E(\mathbb{F}_p)$ or $E(\mathbb{F}_p) \setminus \{O\}$). Because $\#E(\mathbb{F}_p)$ varies across $(p + 1 - 2\sqrt{p}, p + 1 + 2\sqrt{p})$, these two-stage distributions are **not** uniform on the sets of triples $\Omega_p^
draft: round_1/D1.draft.md

## [round 1] D2: Prove T2 for a fixed non-CM elliptic curve over Q (unconditionally, or under GRH clearly labelled).
verdict: ACCEPT; cross: REJECT
fatal objection: None.
draft: round_1/D2.draft.md

## [round 2] D1: Remove the A < 2 restriction unconditionally for a fixed elliptic curve E/Q: bound #{p in [X,2X] : #E(F_p) in a given set T of integers} better than |T| * X^{1/2}/log X when T is a set of S-smooth-tim
verdict: REJECT; cross: REJECT
fatal objection: **
- **Assigned scope not met.** The task was to remove the $A<2$ restriction *unconditionally* for a fixed $E/\mathbb Q$, or at least to extend the unconditional range of $A$. The draft proves nothing unconditional beyond round 1; Theorem D2.1 still covers only $A<2$. Its main result needs GRH for $\zeta_{\mathbb Q(E[d])}$, $d\le X^{1/20}$. The draft says this openly in its "Result" paragraph, §0 and §4, so this is a shortfall in scope, not a mathematical error. No mathematical error was found.

**
draft: round_2/D1.draft.md

## [round 2] D2: Prove T1 (ECM averaged over p in [X,2X] and uniformly random curves/points mod p) for every fixed A > 0 with explicit c(A) > 0, using the Deuring/Lenstra class-number distribution of #E(F_p) over the 
verdict: ACCEPT; cross: ACCEPT
fatal objection: ** None.

**
draft: round_2/D2.draft.md

## [round 2] D3: T3: extend the fixed-curve and averaged results to (a) a union of polylog(X) many torsion SLPs over different groups (G_m, tori, elliptic curves), and (b) genus-2 Jacobians (fixed curve, unconditional
verdict: ?; cross: REJECT
fatal objection: n/a
draft: round_2/D3.draft.md
