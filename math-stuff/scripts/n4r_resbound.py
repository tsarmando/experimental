"""Sanity check of the resultant upper bound used in Theorem 1:
   |Res(a,f)| <= ((deg a + 1) * max_j|a_j|)^{deg f} * M(f)^{deg a},
M(f) = Mahler measure.  (From Res(a,f) = lc(f)^{deg a} prod_u a(alpha_u) and
|a(alpha)| <= (deg a + 1) max|a_j| max(1,|alpha|)^{deg a}.)
"""
import random, math, sys
sys.path.insert(0, "scripts")
from n4rlib import resultant
import cmath

def mahler(f):
    # f = coeff list, index=degree; numeric roots by Durand-Kerner
    d = len(f)-1
    if d == 0: return abs(f[0])
    lc = f[-1]
    roots = [(0.4+0.9j)**k for k in range(1, d+1)]
    def p(z): return sum(c*z**i for i, c in enumerate(f))
    for _ in range(500):
        new = []
        for i, zi in enumerate(roots):
            den = lc
            for j, zj in enumerate(roots):
                if i != j: den *= (zi - zj)
            new.append(zi - p(zi)/den if den != 0 else zi)
        roots = new
    out = abs(lc)
    for z in roots: out *= max(1.0, abs(z))
    return out

random.seed(3)
worst = 0.0
for trial in range(600):
    df = random.randint(1, 4); t = random.randint(2, 7)
    f = [random.randint(-50, 50) for _ in range(df+1)]
    if f[-1] == 0: f[-1] = random.choice([-7, 11])
    a = [random.randint(-40, 40) for _ in range(t)]
    if a[-1] == 0: a[-1] = 3
    R = resultant(a, f)
    if R == 0: continue
    bound = ((t)*max(abs(x) for x in a))**df * mahler(f)**(t-1)
    ratio = abs(R)/bound
    worst = max(worst, ratio)
    if ratio > 1.0:
        print("VIOLATION", f, a, R, bound)
print("600 random trials; worst |Res| / bound = %.4f  (must be <= 1)" % worst)
