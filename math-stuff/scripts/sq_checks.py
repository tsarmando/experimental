"""Numerical checks for paths/sa-specialq (model M_r^SQ).  Dependency-free."""
import math, random

L13 = lambda n: n**(1/3)*math.log(n)**(2/3)

# ---------------- CHECK 0: Dickman rho ----------------
H = 0.005
NS = int(round(1/H))
def build_rho(umax=26):
    tab = [[1.0]*(NS+1)]                       # rho on [0,1]
    for k in range(1, umax):
        prev = tab[-1]; new = [prev[-1]]
        for i in range(1, NS+1):
            u = k + i*H
            seg = prev[i:]
            I = H*(sum(seg) - 0.5*(seg[0]+seg[-1])) if len(seg) >= 2 else 0.0
            I += H*(sum(new) - 0.5*(new[0]+new[-1])) if len(new) >= 2 else 0.0
            new.append(I/u)
        tab.append(new)
    return tab
TAB = build_rho()
UMAX = len(TAB)
def rho(u):
    if u <= 1: return 1.0
    if u >= UMAX: return 0.0
    k = int(u); i = int((u-k)/H)
    return TAB[k][min(i, NS)]
def lnrho(u):
    r = rho(u)
    return math.log(r) if r > 0 else -(u*math.log(u) - u)*1.0 - 1e9*0  # 0 -> treat as infeasible
print("CHECK 0  Dickman rho vs 1/floor(u)!   (rho(u) <= 1/floor(u)! required)")
ok0 = True
for u in range(2, 13):
    r = rho(u+0.5); b = 1.0/math.factorial(u); ok0 &= r <= b*1.0001
    print("   u=%4.1f  rho=%.4e   1/floor(u)!=%.4e  ok=%s" % (u+0.5, r, b, r <= b*1.0001))
print("   CHECK 0:", "PASS" if ok0 else "FAIL")

# ---------------- CHECK 1: Sigma*/t at the barrier optimum (reproduce g3) ----------------
print("\nCHECK 1  Sigma*/t at the barrier's own optimum; t=2, e=(8/9)^(1/3)*n^(1/3)(ln n)^(2/3)")
c0 = (8/9)**(1/3)
for bits in (1024, 4096, 16384, 65536):
    n = bits*math.log(2); e = c0*L13(n); t = 2
    Sst = math.sqrt(t*(t-1)*n/e)
    lo, hi = 1e-3, 1e5
    for _ in range(300):                      # ternary search, independent minimisation
        a, b = lo+(hi-lo)/3, hi-(hi-lo)/3
        fa = a*e/t + (t-1)*n/a; fb = b*e/t + (t-1)*n/b
        if fa < fb: hi = b
        else: lo = a
    print("   %6d bits  n=%9.1f  e=%7.2f  Sigma*=%7.3f (num %7.3f)  Sigma*/t=%6.2f"
          % (bits, n, e, Sst, (lo+hi)/2, Sst/t))
print("   g3 reported Sigma*/t = 3.4 / 5.1 / 7.7 / 11.7 -> compare last column")

# ---------------- CHECK 2: shared-root special-q (kappa=2) trade ----------------
print("\nCHECK 2  shared-root special-q, d1=1,d2=d: d/dtheta of pairwise cofactor threshold")
print("   coeff = (1+d)/t + (t-1)/d - 2    (>=0 means the special-q is neutral or harmful)")
bad = [(t, d, (1+d)/t+(t-1)/d-2) for t in range(2, 41) for d in range(1, 41)
       if t <= 1+d and (1+d)/t+(t-1)/d-2 < -1e-12]
print("   t<=Sigma rows (t,d<=40) with NEGATIVE coeff (an escape):", bad if bad else "NONE")
for t in (2, 3, 4):
    print("   t=%d: " % t + "  ".join("d=%d:%+.3f" % (d, (1+d)/t+(t-1)/d-2) for d in range(1, 8)))
print("   t=2 closed form (d-1)(d-2)/(2d) matches:",
      all(abs(((1+d)/2+1/d-2) - (d-1)*(d-2)/(2*d)) < 1e-12 for d in range(1, 40)))
tot = [1 for t in range(2, 41) for d in range(1, 41) if t > 1+d]
neg = [(t, d) for t in range(2, 41) for d in range(1, 41)
       if t > 1+d and (1+d)/t+(t-1)/d-2 < 0]
print("   t>Sigma rows: %d total, %d with NEGATIVE coeff (escape regime)" % (len(tot), len(neg)))

# ---------------- CHECK 3: does shared-root special-q beat plain NFS? ----------------
print("\nCHECK 3  best in-model ln(Cost)/L13(n): plain box vs shared-root special-q, t=2")
def best_cost(n, thetas_of):
    Lr = L13(n); best = None
    es = [0.7+0.03*i for i in range(120)]
    bs = [0.15+0.03*i for i in range(120)]
    for dd in list(range(2, 80)) + list(range(80, 400, 7)):
        for ce in es:
            e = ce*Lr
            for th in thetas_of(e, n, dd):
                Lb = (e+th)/2
                v1 = Lb + n/dd - th
                v2 = dd*Lb + (n+th)/dd - th
                if v1 < 0 or v2 < 0: continue
                V = v1+v2
                for cb in bs:
                    beta = cb*Lr
                    u = V/beta
                    if u >= UMAX: continue
                    r = rho(u)
                    if r <= 0: continue
                    if e + math.log(r) > beta - math.log(beta):
                        c = max(e, beta)/Lr
                        if best is None or c < best[0]: best = (c, dd, ce, th/Lr, cb)
                        break
    return best
plain = lambda e, n, d: (0.0,)
sharedq = lambda e, n, d: [0.0] + [0.1*k*e for k in range(1, 21)] + [0.25*k*n/d for k in range(1, 13)]
for bits in (2048, 8192):
    n = bits*math.log(2)
    p = best_cost(n, plain); s = best_cost(n, sharedq)
    print("   %5d bits   plain c=%.4f (d=%3d)    shared-q c=%.4f (d=%3d, theta/L=%.2f)"
          % (bits, p[0], p[1], s[0], s[1], s[3]))
print("   (shared-q must not be < plain; theta/L = 0 expected at its optimum)")

# ---------------- CHECK 4: AM-GM step of Theorem SQ-1 ----------------
print("\nCHECK 4  AM-GM step:  Sigma*e/t + (t-1)n/dmax >= sqrt(2 e n)  whenever t <= Sigma")
viol = 0; tested = 0
for bits in (512, 1024, 4096, 65536):
    n = bits*math.log(2)
    for ce in (0.2, 0.5, 0.9615, 1.2114, 1.9019, 3.0):
        e = ce*L13(n); tgt = math.sqrt(2*e*n)
        for t in range(2, 40):
            for d1 in range(1, 60):
                for d2 in range(d1, 60):
                    if t > d1+d2: continue
                    tested += 1
                    if (d1+d2)*e/t + (t-1)*n/max(d1, d2) < tgt*(1-1e-9): viol += 1
print("   tested %d parameter sets, violations: %d" % (tested, viol))

# ---------------- CHECK 5: chaining gives nothing ----------------
print("\nCHECK 5  weighted Dickman:  sum_j E_j*g(u_j)  <=  E*g(u_min)")
random.seed(7); worst = 0.0; fails = 0
for _ in range(20000):
    k = random.randint(1, 10)
    es = [random.uniform(0.5, 14.0) for _ in range(k)]
    us = [random.uniform(1.0, 15.0) for _ in range(k)]
    E = sum(math.exp(x) for x in es)
    lhs = sum(math.exp(es[i])*rho(us[i]) for i in range(k))
    rhs = E*rho(min(us))
    if rhs > 0: worst = max(worst, lhs/rhs)
    elif lhs > 0: fails += 1
print("   max ratio over 20000 random chains = %.6f  (must be <= 1); zero-denominator fails = %d"
      % (worst, fails))

# ---------------- CHECK 6: exact instance of the shared-root mechanism ----------------
print("\nCHECK 6  exact instance: f2(m)=N*q forces q | Res(a,x-m) AND q | Res(a,f2)")
def res_lin(a0, a1, coef):
    d = len(coef)-1
    return sum(coef[i]*((-a0)**i)*(a1**(d-i)) for i in range(d+1))
def nextprime(x):
    x |= 1
    while True:
        x += 2
        if x % 3 and all(x % r for r in range(5, int(x**0.5)+1, 2)): return x
N = 1000003*999983
random.seed(11)
for d, seed in ((2, 10**6+11), (3, 10**6+30), (4, 10**6+500), (5, 2*10**6+7)):
    Q = nextprime(seed); M = N*Q
    m = int(M**(1.0/d))
    while (m+1)**d <= M: m += 1
    while m**d > M: m -= 1
    coef, x = [], M
    while x: coef.append(x % m); x //= m
    f1 = [-m, 1]
    assert sum(coef[i]*m**i for i in range(len(coef))) == M
    good = True; shareroot = (sum(coef[i]*pow(m, i, Q) for i in range(len(coef))) % Q == 0)
    for _ in range(50):
        a1 = random.randint(1, 10**6)
        a0 = (-a1*m) % Q + Q*random.randint(0, 50)
        if res_lin(a0, a1, f1) % Q or res_lin(a0, a1, coef) % Q: good = False; break
    print("   d=%d deg f2=%d q=%d  f2(m)==N*q:%s  share root mod q:%s  q|both norms:%s  gcd(q,N)=%d  kappa=2 vs Sigma/t=%.2f -> %s"
          % (d, len(coef)-1, Q, True, shareroot, good, math.gcd(Q, N), (1+d)/2,
             "VIOLATES kappa<=Sigma/t" if 2 > (1+d)/2 else "within kappa<=Sigma/t"))
print("\nALL CHECKS DONE")

# ---------------- CHECK 7: in-model adversary optimisation over chained special-q ----------------
# Per lattice (tight w.r.t. the lattice, as in real special-q sieving): x_j = e_j + l_j = t*lnA_j.
#   Shat_1+Shat_2 = Sigma*lnA_j + (t-1)*H - kappa*l_j,  H = n/Sigma - ln Sigma  (model's own bound)
#   Shat_{i*} >= half ; u = Shat_{i*}/beta ; need E*rho(u) > pi(B) ~ e^beta/beta ; E = e^e
#   ln Cost = max(e, 2*beta - 2*ln beta)   [omega = 2]
print("\nCHECK 7  in-model optimisation: can chained special-q lower ln(Cost)/L13(n)?")
def opt(n, kappa, lfracs, t_gt_Sigma=False):
    Lr = L13(n); best = None
    for t in range(2, 9):
        for Sig in list(range(2, 40)) + list(range(40, 400, 11)):
            if t_gt_Sigma != (t > Sig): continue
            H = n/Sig - math.log(Sig)
            if H < 0: continue
            for ce in [0.6+0.08*i for i in range(40)]:
                e = ce*Lr
                for lf in lfracs:
                    l = lf*e if lf <= 50 else (lf-100)*n
                    x = e + l                      # log-area of the per-lattice region
                    L = x/t
                    S = Sig*L + (t-1)*H - kappa*l
                    if S <= 0: continue
                    Si = S/2
                    for cb in [0.15+0.08*i for i in range(40)]:
                        beta = cb*Lr; u = Si/beta
                        if u >= UMAX: continue
                        r = rho(u)
                        if r <= 0: continue
                        if e + math.log(r) > beta - math.log(beta):
                            c = max(e, 2*beta - 2*math.log(beta))/Lr
                            if best is None or c < best[0]: best = (c, t, Sig, ce, lf, cb, L/n)
                            break
    return best
PLAIN=[0.0]; CHAIN=[0.0]+[0.25*j for j in range(1,41)]+[100+0.5*j for j in range(1,13)]
for bits in (2048, 65536):
    n = bits*math.log(2)
    a = opt(n, 1.0, PLAIN); b = opt(n, 1.0, CHAIN); c = opt(n, 2.0, CHAIN)
    print("   %5d bits  t<=Sigma  plain (l=0)     c=%.4f  (t=%d,Sigma=%d)" % (bits, a[0], a[1], a[2]))
    print("                       special-q k=1   c=%.4f  (t=%d,Sigma=%d, l/e=%.2f, lnA/n=%.2e)" % (b[0], b[1], b[2], b[4], b[6]))
    print("                       special-q k=2   c=%.4f  (t=%d,Sigma=%d, l/e=%.2f, lnA/n=%.2e)" % (c[0], c[1], c[2], c[4], c[6]))
    d = opt(n, 1.0, CHAIN, t_gt_Sigma=True)
    print("                       t>Sigma         " + ("c=%.4f  (t=%d,Sigma=%d, l/e=%.2f, lnA/n=%.3f) <- escape needs lnA/n=Theta(1)"
          % (d[0], d[1], d[2], d[4], d[6]) if d else "no feasible point in grid"))
print("   kappa=1/2 columns must NOT be below the plain column; l/e=0 expected at their optimum.")
print("\nCHECK 7 DONE")
