# Director review — R2-A nfs-barrier (round 2)

Verdict: **useful conditional barrier; accept with labels.** Branch path/R2-A-nfs-barrier @ 81eec36.

What is solid (unconditional): Lemma 1 — N | Res(f1,f2) ≠ 0 ⇒ |Z[x]/(f1,f2)| ≥ N ⇒ d2·h1 + d1·h2 ≥ log N − o
(h = log Mahler measure). This is the one hard fact forcing norm size up.
What is conditional: Theorems A/B (cost ≥ L[1/3, (32/9)^{1/3}] all N; ≥ L[1/3, (64/9)^{1/3}−ε] outside an
exceptional set, two rings) rest on (N2) the ρ(u) smoothness heuristic and (N1) norm-size model. It is the
standard NFS optimisation read as a lower bound — a clean statement of *why* 1/3, not a new hardness
result. Many-ring case (Conjecture C) open; Coppersmith's MNFS 1.902 shows B's constant is two-ring only.

Key consequence (accepted): going below α = 1/3 in any sieve of this shape requires ≥ L[1/3] sieved
elements whose norms are smooth **by construction** (algebraic identity), not by chance. That is precisely
what small-char descent has (x^q − x = ∏(x−a)) — and it matches P2's F1–F3 analysis from the other side.

Director synthesis (sets round-3 direction): R2-A's "smooth by construction" and R2-B's factor-count
question are the same object seen twice — a low-height integer polynomial identity F = ∏ (many
low-degree factors) with a short description. R2-A needs it with *low height* (small norms); R2-B needs
it with *short SLP* (dense roots mod p). Round 3 should attack this single object:
  "Low-height / short-SLP polynomials in Z[x] with many small-degree Q-factors, and the smoothness of their
   values at small arguments."
Gaps noted: Prop D (deriving N1 for arbitrary sieved sets via Bean's inequality) conditional; N1 is an
assumption for non-box sets.
