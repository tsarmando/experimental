#!/usr/bin/env python3
"""Quantify the barrier for 'multiplicative-group torsion' SLPs  f(x) = x^E - 1  (any E whose
SLP has length s, so E < 2^s and E has at most s distinct prime factors).

Fact (rigorous): Pr_a[a^E = 1 mod p] = gcd(E, p-1)/(p-1). If this is >= 1/C then p-1 = d*c with
d | E and c <= C, so p-1 is (an S-unit) x (integer <= C), S = primes of E, |S| <= s.
Injection argument: #S-units <= X  <=  #y-smooth <= X  with y = the |S|-th prime.
Hence  #{p <= X : success >= 1/C}  <=  C * Psi(X, y_s).
Below: (1) Dickman-rho estimate of C*Psi(X,y)/X for p ~ 2^(n/2), s = n^2, n^3, C = n^2;
       (2) empirical check on random 40-bit primes with E = lcm(1..y).
Usage: pm1_barrier.py > out/pm1_barrier.txt
"""
import math, random

def rho_table(umax, h=1e-3):
    # Dickman rho via the stable identity u*rho(u) = int_{u-1}^{u} rho(t) dt (positive weights)
    n = int(umax/h)+2; r = [1.0]*n; k1 = int(round(1/h))
    for i in range(k1+1, n):
        u = i*h
        # integral over [u-1, u] ~ h*(sum r[i-k1+1..i-1]) + h/2*(r[i-k1] + r[i]); solve for r[i]
        inner = h*sum(r[i-k1+1:i])
        r[i] = (inner + h/2*r[i-k1]) / (u - h/2)
    return lambda u: r[min(int(u/h), n-1)] if u > 1 else 1.0

def nth_prime_approx(k):
    return k*(math.log(k)+math.log(math.log(k))) if k > 5 else 11

def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def main():
    rho = rho_table(42, h=2e-3)
    print("(1) Upper estimate of fraction of n/2-bit primes p on which some x^E-1 with SLP length s")
    print("    succeeds w.p. >= 1/C (C=n^2):   C*rho(u), u = ln(2^(n/2))/ln(y_s)")
    print("n     s       y_s        u      log2(C*rho(u))")
    for n in (128, 256, 512, 1024, 2048):
        for e in (2, 3, 4):
            s = n**e; y = nth_prime_approx(s); u = (n/2)*math.log(2)/math.log(y)
            val = n*n*rho(u)
            print(f"{n:5d} n^{e} {y:12.3g} {u:7.2f} {math.log2(val) if val>0 else float('-inf'):9.1f}")
    print()
    print("(2) Empirical: random 40-bit primes, E = lcm(1..y), success prob gcd(E,p-1)/(p-1)")
    rng = random.Random(7)
    P = []
    while len(P) < 3000:
        c = rng.getrandbits(40) | (1 << 39) | 1
        if is_prime(c): P.append(c)
    for y in (40, 400, 1600, 6400):
        E = 1
        for k in range(2, y+1): E = E*k//math.gcd(E, k)
        probs = [math.gcd(E, p-1)/(p-1) for p in P]
        for C in (1, 1600):
            frac = sum(1 for q in probs if q >= 1/C)/len(P)
            print(f"y={y:5d} (SLP len ~{int(1.5*E.bit_length())}), C={C:5d}: frac primes with success>=1/C = {frac:.4f}; mean success = {sum(probs)/len(P):.2e}")

if __name__ == '__main__':
    main()
