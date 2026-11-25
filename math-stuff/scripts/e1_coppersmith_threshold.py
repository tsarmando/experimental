"""E1: Coppersmith / Howgrave-Graham factoring with high bits of p known.
For N=pq (balanced, nb bits), p = a + x0 with a = known high part, x0 < 2^k unknown.
Lattice: N^{m-i} f^i (i=0..m), x^j f^m (j=1..t-1), f(x)=x+a, scaled by X=2^k.
Measure the largest k recovered for each (m,t); theory: k -> nb/4 as m->inf.
"""
import sys, random, time
from fpylll import IntegerMatrix, LLL
from sympy import Poly, symbols, nextprime, ZZ
from sympy.polys.polytools import poly_from_expr

x = symbols('x')
def polymul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            r[i+j] += ai*bj
    return r

def hg_attack(N, a, k, m, t):
    X = 1 << k
    f = [a, 1]  # coeff list low->high
    polys = []
    fi = [1]
    for i in range(m+1):
        polys.append([c*N**(m-i) for c in fi])
        if i < m: fi = polymul(fi, f)
    fm = fi
    for j in range(1, t):
        polys.append([0]*j + fm)
    d = len(polys)
    deg = d  # max degree m+t-1 -> d columns
    B = IntegerMatrix(d, d)
    for r, pc in enumerate(polys):
        for c, coef in enumerate(pc):
            B[r, c] = coef * X**c
    LLL.reduction(B)
    for row in range(min(3, d)):
        coeffs = [B[row, c] // X**c for c in range(d)]
        g = Poly(list(reversed(coeffs)), x, domain=ZZ)
        if g.is_zero: continue
        for r0 in g.ground_roots():
            if 0 <= r0 < X and N % (a + r0) == 0 and 1 < a + r0 < N:
                return int(a + r0)
    return None

def trial(nb, k, m, t, seed):
    rnd = random.Random(seed)
    p = nextprime(rnd.getrandbits(nb//2) | (1 << (nb//2 - 1)))
    q = nextprime(rnd.getrandbits(nb//2) | (1 << (nb//2 - 1)))
    N = p*q
    a = (p >> k) << k
    return hg_attack(N, a, k, m, t) == p

if __name__ == '__main__':
    nb = int(sys.argv[1]) if len(sys.argv) > 1 else 512
    out = []
    print(f"nb={nb}  theoretical limit k < nb/4 = {nb//4} unknown bits (= half of p's {nb//2} bits)")
    for m in [1, 2, 3, 4, 6, 8, 10]:
        t = m  # near-optimal t ~ m for beta=1/2
        d = m + t
        # theoretical bound for this (m,t): X^{d(d-1)/2} * N^{m(m+1)/2} < (N^{1/2})^{m d} / ~
        best = None
        lo = 2
        for k in range(lo, nb//4 + 4, 2):
            t0 = time.time()
            ok = all(trial(nb, k, m, t, s) for s in range(3))
            if ok: best = k
            else: break
        tb = (nb/2*m*d - nb*m*(m+1)/2) / (d*(d-1)/2)
        line = f"m={m} t={t} dim={d}: max unknown bits recovered k={best}  (det-bound predicts ~{tb:.1f}); fraction of p's bits needed known = {(1-(best or 0)/(nb/2)):.3f}"
        print(line, flush=True)
