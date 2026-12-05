"""E3 (decisive structural test): is the pair (N_1(a), N_2(a)) confined to a sublattice of Z^2
of determinant >= N?   That confinement is the ONLY ingredient of g3's Prop. 6.
Prediction: yes for d_1=d_2=1 (the map is linear and N_i(a) = +-lc_i^{t-1} a(m) mod N), det = N;
no (det = 1) as soon as max(d_1,d_2) >= 2.
"""
import random, math, sys
sys.path.insert(0, "scripts")
from n4rlib import resultant, sublattice_det, lll

random.seed(20261205)

def irreducible_deg2(c):
    if c[2] == 0: return False
    D = c[1]*c[1] - 4*c[0]*c[2]
    if D < 0: return True
    r = math.isqrt(D)
    return r*r != D

def polys_1_d(N, d):
    m = int(round(N ** (1.0/d)))
    while (m+1)**d <= N: m += 1
    while m**d > N: m -= 1
    c = []; x = N
    for _ in range(d):
        c.append(x % m); x //= m
    c.append(x)
    assert sum(ci*m**i for i, ci in enumerate(c)) == N
    return [-m, 1], c, m

def two_quadratics(N):
    for m in range(math.isqrt(N)+1, math.isqrt(N)+60):
        rows = [[N, 0, 0], [-pow(m,1,N), 1, 0], [-pow(m,2,N), 0, 1]]
        red = sorted(lll(rows), key=lambda v: sum(x*x for x in v))
        good = [v for v in red if any(v) and sum(vi*pow(m,i,N) for i,vi in enumerate(v)) % N == 0
                and v[2] != 0 and irreducible_deg2(v)]
        if len(good) >= 2 and good[0] != good[1]:
            return good[0], good[1], m
    return None

def check_congruence(N, f1, f2, t, trials=25):
    l1, l2 = f1[-1], f2[-1]; ok = 0; tot = 0
    A = max(2, int(N ** (1.0/t)))
    for _ in range(trials):
        a = [random.randrange(-A, A+1) for _ in range(t)]
        if a[-1] == 0: a[-1] = 1
        n1, n2 = resultant(a, f1), resultant(a, f2)
        if n1 == 0 or n2 == 0: continue
        tot += 1
        d = (pow(l2, t-1, N)*n1 - pow(l1, t-1, N)*n2) % N
        s = (pow(l2, t-1, N)*n1 + pow(l1, t-1, N)*n2) % N
        if d == 0 or s == 0: ok += 1
    return ok, tot

def test(N, f1, f2, t, trials=40, label=""):
    pairs = []
    A = max(2, int(N ** (1.0/max(1, t))))
    for _ in range(trials):
        a = [random.randrange(-A, A+1) for _ in range(t)]
        if a[-1] == 0: a[-1] = 1
        n1, n2 = resultant(a, f1), resultant(a, f2)
        if n1 and n2: pairs.append((n1, n2))
    det = sublattice_det([list(p) for p in pairs], 2)
    r = "rank<2" if det is None else str(det)
    rel = "-" if det is None else "%.6g" % (det/N)
    print("  %-22s t=%d  det(image lattice)=%18s  det/N=%10s  (#pairs=%d)"
          % (label, t, r, rel, len(pairs)))
    return det

def main():
    p, q = 1000003, 999983
    N = p*q
    print("N = %d (%d bits) = %d*%d\n" % (N, N.bit_length(), p, q))
    print("(a) d_1 = d_2 = 1: f_1 = x - m, f_2 = c x - b, c = m+3, b = c*m - N  (so |Res| = N)")
    m = math.isqrt(N); c = m + 3; b = c*m - N
    print("    m=%d c=%d b=%d Res=%d" % (m, c, b, resultant([-m,1],[-b,c])))
    for t in (2, 3, 4, 5, 6):
        test(N, [-m,1], [-b,c], t, label="(1,1)")
        ok, tot = check_congruence(N, [-m,1], [-b,c], t)
        print("       congruence lc_2^(t-1)N_1 = +-lc_1^(t-1)N_2 mod N : %d/%d samples" % (ok, tot))
    print("\n(b) d_1 = 1, d_2 = d >= 2 (f_2 = base-m expansion of N):")
    for d in (2, 3):
        f1, f2, mm = polys_1_d(N, d)
        print("      f_1 = x - %d,  f_2 = %s" % (mm, f2))
        for t in (3, 4, 5, 6):
            test(N, f1, f2, t, label="(1,%d)" % d)
            ok, tot = check_congruence(N, f1, f2, t)
            print("       same congruence test (expected to FAIL): %d/%d" % (ok, tot))
    print("\n(c) d_1 = d_2 = 2 (both irreducible, common root mod N):")
    g = two_quadratics(N)
    if g is None:
        print("      could not build two irreducible quadratics")
    else:
        g1, g2, mm = g
        R = resultant(g1, g2)
        print("      f_1 = %s, f_2 = %s, m = %d, Res = %d, N | Res: %s" % (g1, g2, mm, R, R % N == 0))
        for t in (3, 5, 6, 7):
            test(N, g1, g2, t, label="(2,2)")

main()
