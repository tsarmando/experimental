#!/usr/bin/env python3
"""Upper bounds on the SLP length of a nonzero multiple of B# (all primes <= B) built by
'torsion covering': M = prod_i Z_i where Z_i is the 'identity test' value of [E]P_i in an
algebraic group G_i over Z (computed division-free, so M is an honest integer SLP value).

  G = G_m  (Pollard p-1):  Z = a^E - 1,   p covered iff ord_p(a) | E
  G = Montgomery curves (ECM, x-only projective ladder): Z = Z-coord of [E](x0:1) on
      By^2 = x^3 + A x^2 + x;   p covered iff Z == 0 mod p (order on E_A or its twist | E)

E = lcm(1..y).  Ring-op cost model (constant-free SLP, constants built from 1):
  p-1 : bitlen(E) squarings + popcount(E) mults + 1 sub + O(log a) for the base
  ECM : 19 ops per bit of E (x-only ladder: xDBL 9 + xADD 10) + O(log A + log x0) constants
Plus (#instances - 1) mults to multiply the Z_i together.
Greedy: add instances (bases / curves) until every prime <= B is covered; minimise over y.
Compare with: trivial B# (sum of building each prime ~ 1.5 log2 p ... we use the simple
product-of-counter bound 2*pi(B)) and Strassen-type ~ sqrt(B) log2(B)^2 for B!.
Usage: cover_cost.py > out/cover_cost.txt
"""
import math, random, sys

def primes_upto(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]

def lcm_upto(y):
    E = 1
    for k in range(2, y+1): E = E*k//math.gcd(E,k)
    return E

def ladder_Z(E, A, x0, p):
    """x-only Montgomery ladder mod p for [E](x0:1); returns Z mod p."""
    a24 = (A+2) * pow(4, -1, p) % p if p > 2 else None
    if a24 is None: return 0  # treat p=2 separately (always covered cheaply below)
    X1, Z1 = 1, 0          # infinity
    X2, Z2 = x0 % p, 1
    for bit in bin(E)[2:]:
        if bit == '1':
            X1, Z1, X2, Z2 = *_add(X1,Z1,X2,Z2,x0,p), *_dbl(X2,Z2,a24,p)
        else:
            X1, Z1, X2, Z2 = *_dbl(X1,Z1,a24,p), *_add(X1,Z1,X2,Z2,x0,p)
    return Z1 % p

def _dbl(X,Z,a24,p):
    s=(X+Z)*(X+Z)%p; d=(X-Z)*(X-Z)%p; t=s-d
    return s*d%p, t*(d+a24*t)%p

def _add(X1,Z1,X2,Z2,x0,p):
    u=(X1-Z1)*(X2+Z2)%p; v=(X1+Z1)*(X2-Z2)%p
    return (u+v)*(u+v)%p, x0*(u-v)*(u-v)%p

def const_cost(c):  # SLP length to build |c| from 1 (binary method)
    c = abs(c)
    return 0 if c <= 1 else c.bit_length()-1 + bin(c).count('1')-1

def cover(B, y, kind, rng, max_inst=400):
    P = primes_upto(B)
    E = lcm_upto(y)
    unc = set(P)
    inst, cost = 0, 0
    tried = 0
    while unc and inst < max_inst:
        tried += 1
        if kind == 'pm1':
            a = 1 + tried          # bases 2,3,4,...
            newc = {p for p in unc if p != a and a % p and pow(a, E, p) == 1}
            if a % 2 == 0: newc |= ({2} & unc) if False else set()
            c = E.bit_length() + bin(E).count('1') + 1 + const_cost(a)
        else:
            A = rng.randrange(3, 10**4); x0 = rng.randrange(2, 10**4)
            newc = {p for p in unc if p == 2 or ladder_Z(E, A, x0, p) == 0}
            c = 19*E.bit_length() + const_cost(A) + const_cost(x0) + 3
        if not newc:
            if tried > 4*max_inst: break
            continue
        unc -= newc; inst += 1; cost += c
    return (cost + inst - 1) if not unc else None, inst, len(unc)

def factor_small(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f

def order(a,p,fpm1):
    o=p-1
    for q in fpm1:
        while o%q==0 and pow(a,o//q,p)==1: o//=q
    return o

def pm1_needed_y(B, bases=(2,3,5,7,11,13)):
    """smallest y s.t. every prime p<=B (p not dividing all bases) has some base a with
    ord_p(a) | lcm(1..y); y needed for ord = largest prime power dividing ord."""
    worst=0
    for p in primes_upto(B):
        fp=factor_small(p-1); best=None
        for a in bases:
            if a%p==0: continue
            o=order(a,p,fp)
            need=max([q**e for q,e in factor_small(o).items()] or [1])
            best=need if best is None else min(best,need)
        worst=max(worst,best or 1)
    return worst

def main():
    rng = random.Random(1)
    print("B  pi(B)  trivial_B!=2B  sqrtB*log2(B)^2 | pm1(6 bases): y_needed cost | frac primes covered by pm1 @ y=log2(B)^2 | ecm best (y, #curves, cost)")
    for B in [100, 300, 1000, 3000, 10000, 30000]:
        P = primes_upto(B)
        triv = 2*B
        strass = int(math.sqrt(B)*math.log2(B)**2)
        yn = pm1_needed_y(B)
        E = lcm_upto(yn)
        cpm1 = 6*(E.bit_length()+bin(E).count('1')+1+3)+5
        y0 = int(math.log2(B)**2); E0=lcm_upto(y0)
        cov0 = sum(1 for p in P if any(a%p and pow(a,E0,p)==1 for a in (2,3,5,7,11,13)))
        be = None
        for y in sorted(set([int(B**f) for f in (0.15,0.2,0.25,0.3,0.35,0.4,0.5)])):
            if y < 3: continue
            c, inst, unc = cover(B, y, 'ecm', rng, max_inst=400)
            if c is not None and (be is None or c < be[2]): be = (y, inst, c)
        print(B, len(P), triv, strass, '|', yn, cpm1, '|', f"{cov0}/{len(P)}", '|', be, flush=True)

if __name__ == '__main__':
    main()
