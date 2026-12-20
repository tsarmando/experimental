"""CHECK B -- Objection 2: the Delta-density question with the RIGHT denominator.

The contested computation was |Delta cap box| / |box| with box = Z^t cap B(A)  (1e-04 .. 1e-10).
The quantity that matters for an algorithm that keeps its forced divisors is
      |Delta cap B(A)| / |L cap B(A)|,
because Q_i | N_i(a) holds ONLY for a in the forcing lattice L.
We rebuild sa-highdeg's own artefact exactly and decide, rigorously, whether
L cap B(A) \ Delta is empty for box radii A = mu*A_1 with mu = poly(n).
"""
import math, sys
sys.path.insert(0, "/home/armando/claude-scratch/factoring-in-p-sa/sa-scope/scripts")
from fractions import Fraction
from n4rlib import hnf_rows, lll, resultant

# ---- artefact of sa-highdeg section 2.1, (d1,d2)=(1,2), t=4 ------------------
N  = 4099*4111
m  = 4105
f1 = [-m, 1]                 # x - m          (coeffs low->high)
f2 = [16846848, 1, 1]        # x^2 + x + 16846848
assert (m - m) == 0 and (m*m + m + 16846848) % N == 0
t  = 4
d1, d2, Sig = 1, 2, 3
h1 = math.log(m); h2 = math.log(16846848); H = h1 + h2
ell = t*(t-1)*H/(t-Sig)
A1  = math.exp(ell/t)
k1  = round((d1*ell/t + (t-1)*h1)/math.log(2))
k2  = round((d2*ell/t + (t-1)*h2)/math.log(3))
Q1, Q2 = 2**k1, 3**k2
print(f"artefact: N={N} (n={math.log(N):.3f})  t={t} > Sigma={Sig}  H={H:.3f}")
print(f"  ell={ell:.2f}  ln A_1={ell/t:.2f}  Q1=2^{k1} (ln={k1*math.log(2):.2f})  Q2=3^{k2} (ln={k2*math.log(3):.2f})")

# Hensel-lift the simple roots
rho1 = m % Q1                                   # f1 linear
def hensel(f, r, p, k):
    mod = p
    while mod < p**k:
        mod2 = mod*mod
        fv = sum(c*pow(r, i, mod2) for i, c in enumerate(f)) % mod2
        fp = sum(i*c*pow(r, i-1, mod2) for i, c in enumerate(f) if i) % mod2
        r = (r - fv*pow(fp, -1, mod2)) % mod2
        mod = mod2
    return r % (p**k)
rho2 = hensel(f2, 0, 3, k2)
assert sum(c*pow(rho1, i, Q1) for i, c in enumerate(f1)) % Q1 == 0
assert sum(c*pow(rho2, i, Q2) for i, c in enumerate(f2)) % Q2 == 0
print(f"  Hensel roots verified: f1(rho1)=0 mod Q1, f2(rho2)=0 mod Q2")

# L = { a in Z[x]_{<t} : a(rho1)=0 mod Q1, a(rho2)=0 mod Q2 };  triangular basis
def crt(a1, n1, a2, n2):
    return (a1 + n1*(((a2-a1) * pow(n1, -1, n2)) % n2)) % (n1*n2)
D = Q1*Q2
rows = [[D] + [0]*(t-1)]
for j in range(1, t):
    cj = crt((-pow(rho1, j, Q1)) % Q1, Q1, (-pow(rho2, j, Q2)) % Q2, Q2)
    rows.append([cj] + [1 if i == j else 0 for i in range(1, t)])
B = hnf_rows([r[:] for r in rows], t)
det = 1
for i in range(t): det *= B[i][i]
print(f"  index [Z^t:L] = Q1*Q2 ? {det == D}   (ln det = {math.log(det):.2f} = ell = {ell:.2f})")

# verify forcing on random points
import random
random.seed(7)
bad = 0
for _ in range(200):
    c = [random.randint(-50, 50) for _ in range(t)]
    v = [sum(c[i]*B[i][j] for i in range(t)) for j in range(t)]
    if all(x == 0 for x in v): continue
    if resultant(v, f1) % Q1 != 0 or resultant(v, f2) % Q2 != 0: bad += 1
print(f"  forced-divisor check on 200 random lattice points: {bad} failures")

# ---- LLL reduce and read off the geometry -----------------------------------
Bl = lll([[Fraction(x) for x in row] for row in B])
import itertools
prod_f = [0]*(d1+d2+1)                     # f1*f2
for i, a in enumerate(f1):
    for j, b in enumerate(f2): prod_f[i+j] += a*b
def divisible_by(v, g):
    """is polynomial v (as coeff list) divisible by g in Z[x]?"""
    v = [int(x) for x in v]
    while len(v) > 1 and v[-1] == 0: v.pop()
    if v == [0]: return True
    if len(v) < len(g): return False
    v = v[:]
    for k in range(len(v)-len(g), -1, -1):
        if v[k+len(g)-1] % g[-1]: return False
        q = v[k+len(g)-1]//g[-1]
        for i, c in enumerate(g): v[k+i] -= q*c
    return all(x == 0 for x in v)

print("\n  LLL basis of L:   ln(sup-norm) - ln A_1   |  divisible by f1*f2 (i.e. in Delta)")
norms = []
for row in Bl:
    r = max(abs(int(x)) for x in row)
    norms.append(r)
    print(f"      {math.log(r)-ell/t:+10.3f}                      {divisible_by(row, prod_f)}")
print(f"  ln rad(f1*f2) = {math.log(max(abs(x) for x in prod_f)):.3f}   (= H = {H:.3f})")

# Gram-Schmidt norms -> rigorous emptiness test for L cap B(A) \ Delta
def gso(Bm):
    n_ = len(Bm); mu = [[Fraction(0)]*n_ for _ in range(n_)]; Bs = []
    for i in range(n_):
        v = [Fraction(x) for x in Bm[i]]
        for j in range(i):
            num = sum(Fraction(Bm[i][k])*Bs[j][k] for k in range(n_))
            den = sum(Bs[j][k]*Bs[j][k] for k in range(n_))
            mu[i][j] = num/den
            v = [v[k] - mu[i][j]*Bs[j][k] for k in range(n_)]
        Bs.append(v)
    return Bs
Bs = gso([[int(x) for x in row] for row in Bl])
gs = [math.sqrt(float(sum(x*x for x in v))) for v in Bs]
order = sorted(range(t), key=lambda i: norms[i])
delta_idx = [i for i in range(t) if divisible_by(Bl[i], prod_f)]
print(f"\n  Gram-Schmidt ||b_i*||:  " + "  ".join(f"ln={math.log(g):.2f}" for g in gs))
print(f"  Delta-spanning basis indices: {delta_idx} (rank Delta = t-Sigma = {t-Sig})")

print("\n  Rigorous emptiness test.  Any v in L with ||v||_inf <= A has |c_i| <= A*sqrt(t)/||b_i*||;")
print("  so if A*sqrt(t) < ||b_i*|| for every i outside the Delta block, then L cap B(A) is inside Delta.")
print(f"{'mu':>10} {'ln A = ln(mu A_1)':>20} {'|Delta cap B|':>16} {'|L cap B| \\ Delta':>20} {'ratio':>8}")
for mu in (1, 10, 100, 1e3, 1e6, 1e12):
    A = mu*A1; lnA = math.log(A)
    nonD = [i for i in range(t) if i not in delta_idx]
    empty = all(A*math.sqrt(t) < gs[i] for i in nonD)
    nd = math.exp(math.log(max(abs(x) for x in prod_f)))
    cnt_delta = max(1.0, 2*A/nd + 1)
    print(f"{mu:>10.0e} {lnA:20.3f} {cnt_delta:16.3e} "
          f"{'EMPTY' if empty else 'nonempty':>20} {1.0 if empty else float('nan'):8.3f}")
print("\n  For comparison, the contested ratio with the AMBIENT denominator |Z^t cap B(A)|:")
for A in (10, 100, 1000):
    print(f"      A={A:6d}:  |Delta cap box|/|Z^4 cap box| ~ (2A+1)^(t-Sigma)/(2A+1)^t = {(2*A+1)**(Sig)**-1:.3e}"
          if False else
          f"      A={A:6d}:  |Delta cap box|/|Z^4 cap box| = (2A+1)^1/(2A+1)^4 = {1.0/(2*A+1)**3:.3e}")
