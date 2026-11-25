#!/usr/bin/env python3
"""R2-B: f_E = x^E - 1. r(f_E) = d(E) Q-irreducible factors (the Phi_d, d|E).
SLP length <= binary-chain(E) + 1. n_f(p) = gcd(E, p-1) for p not dividing E.
Shows (a) r grows like 2^{Theta(L/log L)} for primorial/lcm E; (b) the root density at primes
p in [X, 2X] is E_p[gcd(E,p-1)]/p, tiny; (c) the Burnside/Chebotarev average E_{p<=Y} n(p) only
approaches r once Y >> E (pre-asymptotic regime is the one that matters)."""
import math, random

def sieve(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return s

def d(E):
    c, n, q = 1, E, 2
    while q*q <= n:
        e = 0
        while n % q == 0: n//=q; e+=1
        c *= e+1; q += 1
    return c*(2 if n > 1 else 1)

def chain(E): return E.bit_length()-1 + bin(E).count('1')-1

random.seed(1)
S = sieve(2*10**7)
def primes_window(X, k):
    out = []
    while len(out) < k:
        p = random.randrange(X, 2*X)
        if S[p]: out.append(p)
    return out

print("# family: E = lcm(1..B)   (L = binary-chain(E)+1)")
print("B   L   log2 r=log2 d(E)   L/log2 L   mean gcd(E,p-1)/p, p in [X,2X], X=1e6 | X=1e7")
for B in [4, 8, 12, 16, 24, 32, 48, 64, 96, 128]:
    E = 1
    for i in range(1, B+1): E = E*i//math.gcd(E, i)
    L = chain(E)+1; r = d(E)
    dens = []
    for X in (10**6, 10**7):
        P = primes_window(X, 4000)
        dens.append(sum(math.gcd(E, p-1)/p for p in P)/len(P))
    print(f"{B:4d} {L:5d} {math.log2(r):8.1f} {L/math.log2(L):8.1f}   {dens[0]:.2e} | {dens[1]:.2e}")

print("\n# Burnside convergence for E = 720720 (r = d(E) = %d): mean n(p) over primes p <= Y" % d(720720))
E = 720720
for Y in [10**3, 10**4, 10**5, 10**6, 10**7, 2*10**7]:
    tot = cnt = 0
    for p in range(3, Y+1):
        if S[p] and E % p: tot += math.gcd(E, p-1); cnt += 1
    print(f"Y={Y:>9}: mean n(p) = {tot/cnt:8.2f}   (limit r = {d(E)})")
