"""E2: the d_1 = d_{i*} = 1 case, for ALL t.
(1) exact congruence tying the two norms;
(2) the lattice Lambda containing all cofactor PAIRS, its determinant and its first minimum
    lambda_1 -- the quantity g3's Prop. 6 silently assumes to be > C;
(3) adversarial construction making lambda_1(Lambda) = O(1) (equal leading coefficients);
(4) the elementary dichotomy: two non-proportional pairs force 2*C_1*C_2 >= det Lambda;
(5) what a proportional family of cofactor pairs produces: a congruence independent of the sieve.
"""
import random, math, sys
sys.path.insert(0, "scripts")
from n4rlib import resultant, sublattice_det, lll

random.seed(7)

def lin_pair_lattice(N, m):
    """short (b,c) with b = c*m mod N  ->  f = c x - b has root m mod N."""
    rows = [[N, 0], [m, 1]]           # (b,c) with b = c*m mod N
    return sorted(lll(rows), key=lambda v: sum(x*x for x in v))

def lam1(a_coef, N, C):
    """first minimum (sup-norm) of Lambda = {(x,y): a_coef*x = y mod N}, searched up to C."""
    best = None
    rows = [[1, a_coef % N], [0, N]]
    red = lll(rows)
    for v in red:
        s = max(abs(v[0]), abs(v[1]))
        if any(v) and (best is None or s < best): best = s
    return best, red

def main():
    p, q = 1000003, 999983
    N = p*q; m = math.isqrt(N)
    print("N = %d (%d bits)\n" % (N, N.bit_length()))

    print("(1) exact sign in the congruence, f_1 = c_1 x - b_1, f_2 = c_2 x - b_2, root m mod N")
    v = lin_pair_lattice(N, m)
    (b1, c1), (b2, c2) = v[0], v[1]
    print("    f_1 = %d x - %d,  f_2 = %d x - %d,  Res = %d, N | Res: %s"
          % (c1, b1, c2, b2, resultant([-b1,c1],[-b2,c2]), resultant([-b1,c1],[-b2,c2]) % N == 0))
    for t in (2,3,4,5,6,7):
        bad = 0
        for _ in range(30):
            A = max(2, int(N ** (1.0/t)))
            a = [random.randrange(-A, A+1) for _ in range(t)]
            if a[-1] == 0: a[-1] = 1
            n1, n2 = resultant(a, [-b1,c1]), resultant(a, [-b2,c2])
            if (pow(c2, t-1, N)*n1 - pow(c1, t-1, N)*n2) % N: bad += 1
        print("    t=%d : c_2^(t-1) N_1(a) = c_1^(t-1) N_2(a) mod N fails for %d/30 samples" % (t, bad))

    print("\n(2) Lambda = {(x,y): c_2^(t-1) Q_1 x = c_1^(t-1) Q_2 y mod N}; det = N (Q_i coprime to N).")
    print("    generic construction (c_1,c_2 from LLL): lambda_1(Lambda), Q_1=Q_2=1")
    for t in (2,3,4,5,6,7,9,12):
        kap = (pow(c1, t-1, N) * pow(pow(c2, t-1, N), -1, N)) % N
        L1, red = lam1(kap, N, None)
        print("      t=%2d  kappa_0=%-14d lambda_1 = %-12d  (sqrt(N) = %d)" % (t, kap, L1, math.isqrt(N)))

    print("\n(3) ADVERSARIAL choice c_1 = c_2 = c (allowed in M_r: both linear, irreducible,")
    print("    non-associate, same projective root; price is h_2 = O(n) instead of O(n/2)).")
    c = c1; bb1 = b1; bb2 = b1 + N          # c x - b_1 and c x - (b_1 + N): same root mod N
    R = resultant([-bb1, c], [-bb2, c])
    print("    f_1 = %d x - %d, f_2 = %d x - %d, Res = %d, N | Res: %s" % (c, bb1, c, bb2, R, R % N == 0))
    for t in (3,5,7,12):
        kap = 1
        L1, red = lam1(kap, N, None)
        print("      t=%2d  kappa_0 = 1  =>  lambda_1(Lambda) = %d   (short vector %s)" % (t, L1, red[0]))
    print("    => Prop. 6's count O(C^2/N + 1) is NOT valid here: Lambda contains (1,1),(2,2),...,")
    print("       so there are ~C cofactor pairs in [-C,C]^2 with C = poly(n).")

    print("\n(4) Dichotomy (elementary, replaces the Minkowski-II step): if two cofactor pairs")
    print("    (g1,g2),(g1',g2') in Lambda are NOT proportional then N = det Lambda <= |g1 g2' - g2 g1'|")
    print("    <= 2 C_1 C_2.  Numerical check on random pairs of Lambda-points:")
    kap = (pow(c1, 3, N) * pow(pow(c2, 3, N), -1, N)) % N
    L1, red = lam1(kap, N, None)
    pts = []
    for i in range(-3, 4):
        for j in range(-3, 4):
            v0 = [i*red[0][0] + j*red[1][0], i*red[0][1] + j*red[1][1]]
            if any(v0): pts.append(v0)
    viol = 0; checked = 0
    for _ in range(400):
        u1, u2 = random.sample(pts, 2)
        d = u1[0]*u2[1] - u1[1]*u2[0]
        if d == 0: continue
        checked += 1
        if abs(d) % N != 0: viol += 1
    print("      %d independent pairs checked; |det| not a multiple of N in %d cases" % (checked, viol))

    print("\n(5) proportional family: cofactor pairs (j*u, j*v), j = 1..J.  Any even subset S with")
    print("    prod_{j in S} j a square makes BOTH sides square simultaneously, and then")
    print("    y/x = (Q_2 v / (Q_1 u))^{|S|/2} EXACTLY in Q, so the congruence X^2 = Y^2 mod N has")
    print("    Y/X = omega^{|S|/2} with omega fixed by the construction: the candidate factor is")
    print("    gcd(num(omega^k - 1), N), k = 1..E/2 -- a family computable without any sieving.")
    u_, v_ = 1, 1
    Q1, Q2 = 3**5, 2**7
    om_num, om_den = Q2*v_, Q1*u_
    print("      example Q_1=%d Q_2=%d u=v=1: gcd(Q_2^k - Q_1^k, N) for k=1..8 : %s"
          % (Q1, Q2, [math.gcd(Q2**k - Q1**k, N) for k in range(1, 9)]))

main()
