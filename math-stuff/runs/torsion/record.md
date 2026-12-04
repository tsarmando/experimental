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

## [round 3] D1: Prove T2 unconditionally for a fixed non-CM elliptic curve E/Q and every A > 0 (round-2 draft D1 proves it only under GRH, and ledger Theorem D2.1 only for A < 2). Either remove GRH from D1's argument
verdict: REJECT; cross: REJECT
fatal objection: **

1. **The assigned target is not proved.** The task was to prove T2 without GRH for a fixed non-CM curve $E/\mathbb{Q}$ and **every** $A>0$. The alternative was to push the unconditional range above $A<2$ using an averaged or large-sieve bound over attainable group orders. The draft does neither:
   - Theorem 1 stays inside $0<A<2$. It improves the exponent there but does not enlarge the range.
   - For $A\ge2$ the draft explicitly leaves general $K$ open (§1 item 4, Remark 1).
   - The $A\ge2$ results in Theorem 2(2) only cover restricted classes of $K$. In (i) every prime factor exceeds $
draft: round_3/D1.draft.md

## [round 3] D2: Extend round-2 Theorem T1 to genus-2 Jacobians and to higher-dimensional tori T_k (k >= 3), averaged over curves/parameters, unconditionally for every A > 0: identify the Deuring-type class-number cou
verdict: REJECT; cross: REJECT
fatal objection: n/a
draft: round_3/D2.draft.md

## [round 3] D3: Close the sharpness question left as GAP in round-2 draft D2: for A > 1 and K = lcm(1..y) with y of order (log X)^A, prove the lower bound X^{-1/A+o(1)} on the averaged ECM success probability (this n
verdict: ACCEPT; cross: ACCEPT
fatal objection: ** None.

**
draft: round_3/D3.draft.md
