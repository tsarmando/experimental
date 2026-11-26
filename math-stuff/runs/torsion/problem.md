# Problem: torsion barrier for ECM-type straight-line programs

Setting. A "torsion SLP" of length s for factoring picks an algebraic group G over Z/NZ (multiplicative
group, 1-dim torus, elliptic curve E_{a,b}, Jacobian), a point P, and an integer exponent K computed by an
addition chain of length ≤ s (so K < 2^s), computes [K]P mod N and tests for the identity mod an unknown
prime p | N (via gcd). It succeeds mod p iff ord_p(P) | K.

Known (rigorous, elementary): for G_m, if Pr_a[a^K ≡ 1 mod p] ≥ 1/C then p − 1 = (S-unit)·c with c ≤ C,
S = primes of K (|S| ≤ s). Hence #{p ≤ X succeeding} ≤ C·Ψ(X, y) with y ≈ s, and by de Bruijn
Ψ(X,(log X)^A) = X^{1−1/A+o(1)}: for s = n^A, X = 2^{n/2} the succeeding fraction is 2^{−n/(2A)+o(n)}.
Same proof for p+1 tori and fixed CM curves.

Target theorems.
T1 (ECM averaged). For s = (log X)^A, the fraction of pairs (p, E) with p ∈ [X, 2X] prime and E/F_p
uniformly random (or random (a,b,P) mod p), for which ord(P) | K for some fixed K < 2^s (K may depend on X
but not on p), is ≤ X^{−c(A)} with explicit c(A) > 0. Likely tools: Deuring/Lenstra distribution of #E(F_p)
in the Hasse interval (Lenstra 1987 Ann. Math. Prop. 1.9: class-number weighted bound), Kronecker class
number bounds, Brun–Titchmarsh, counts of S-smooth-times-small integers in short intervals (averaged over p).
T2 (fixed non-CM curve or genus-2 Jacobian). Same for a fixed curve over Q and varying p (Sato–Tate / Serre
image of Galois / Lang–Trotter-type tools); any conditional (GRH) version acceptable if labelled.
T3 (union). Extend to a polylog-size family of torsion SLPs (union bound) and to the "random point" variant.
A counterexample (a K with short chain whose divisors cover a non-negligible share of group orders) is also
a valid answer and would be important.
