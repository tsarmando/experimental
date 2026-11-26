"""Shared helpers: Dickman rho, batch B-smoothness test, size-matched controls."""
import math, random
import gmpy2
from gmpy2 import mpz

_RHO = None; _H = 1e-3
def _build_rho(umax=40.0):
    # stable integral form: u rho(u) = int_{u-1}^{u} rho(t) dt; window sum recomputed (no cancellation)
    import numpy as _np
    n = int(umax/_H)+2; m = int(round(1/_H)); r = _np.ones(n)
    for i in range(m+1, n):
        u = i*_H
        S = r[i-m+1:i].sum()
        r[i] = (_H/u)*(S + 0.5*r[i-m]) / (1 - _H/(2*u))
    return list(r)
def rho(u):
    global _RHO
    if _RHO is None: _RHO = _build_rho()
    if u <= 1: return 1.0
    x = u/_H; i = int(x); f = x-i
    return _RHO[i]*(1-f) + _RHO[i+1]*f

def primes_upto(B):
    s = bytearray([1])*(B+1); s[0]=s[1]=0
    for i in range(2, int(B**0.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(B+1) if s[i]]

_PP = {}
def primorial(B):
    if B not in _PP:
        p = mpz(1)
        for q in primes_upto(B): p *= q
        _PP[B] = p
    return _PP[B]

def is_smooth(n, B):
    n = abs(mpz(n))
    if n <= 1: return True
    g = gmpy2.gcd(n, primorial(B))
    while g > 1:
        n //= g
        g = gmpy2.gcd(n, g)
    return n == 1

def control(V, rng):
    """uniform random integer within +-1/8 of |V| (size-matched control)."""
    V = abs(int(V)); w = max(V >> 3, 1)
    return V - w + rng.randrange(2*w+1)

def logu(V, B):
    return math.log(abs(V))/math.log(B) if abs(V) > 1 else 0.0

def alpha_murphy(rootcount, B):
    """Murphy alpha for a binary form: sum_p log p (1/(p-1) - r_p p/(p^2-1)), r_p=projective roots."""
    a = 0.0
    for p in primes_upto(B):
        r = rootcount(p)
        a += math.log(p)*(1/(p-1) - r*p/(p*p-1))
    return a

import numpy as np
def _ev_mod(coeffs, xs, m):
    r = np.zeros_like(xs)
    for c in coeffs: r = (r * xs + (c % m)) % m
    return r
def alpha_form(coeffs, B, psmall=60):
    """Murphy-type alpha of the binary form F(x,y)=y^n f(x/y), f = coeffs (high->low, ints),
    for coprime (a,b): alpha = sum_{p<=B} log p * (1/(p-1) - E[v_p(F(a,b))]).
    Small p: E[v_p] by exact enumeration mod p^e (truncated); large p: projective root count."""
    n = len(coeffs) - 1
    a = 0.0
    for p in primes_upto(B):
        if p <= psmall:
            e = max(1, int(math.log(20000) / math.log(p))); m = p ** e
            xs = np.arange(m, dtype=np.int64)
            # pairs (x,1) and (1, p*t) represent all coprime classes up to scaling
            v1 = _ev_mod(coeffs, xs, m)                       # F(x,1)
            rev = coeffs[::-1]                                  # F(1,y) = y^n f(1/y)
            v2 = _ev_mod(rev, (p * xs) % m, m)                  # F(1, p t)
            def val(v):
                out = np.zeros(len(v)); t = v.copy(); mask = np.ones(len(v), bool)
                for _ in range(e):
                    mask &= (t % p == 0); out += mask; t = np.where(mask, t // p, t)
                return out
            # weights: classes x mod p^e (p^e of them, weight p/(p+1)), classes (1,pt) weight 1/(p+1)
            Ev = val(v1).mean() * p / (p + 1) + val(v2[:m // p]).mean() / (p + 1)
            a += math.log(p) * (1 / (p - 1) - Ev)
        else:
            xs = np.arange(p, dtype=np.int64)
            r = int((_ev_mod(coeffs, xs, p) == 0).sum()) + (1 if coeffs[0] % p == 0 else 0)
            a += math.log(p) * (1 / (p - 1) - r * p / (p * p - 1))
    return a
