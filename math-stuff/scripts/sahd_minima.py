"""sa-highdeg: the successive minima of the forced-divisor lattice L_max, at the
artefact parameters, for several degree vectors and t (including the control t = Sigma).

Prediction (this report's Lemma B + Theorem C):
  * Delta := f1*f2*Z[x]_{<t-Sigma} is contained in L_max whenever t > Sigma, every element
    of Delta has N_1 = N_2 = 0, and rad(f1 f2 x^i) <= 2^Sigma e^H.  So
    lambda_j(L_max) <= 2^Sigma e^H  for j <= t-Sigma,  while A = D^{1/t} = e^{(t-1)H/(t-Sigma)}.
  * prod_{j>t-Sigma} lambda_j >= A^Sigma e^{(Sigma-1)H} / (t! 2^{Sigma(t-Sigma)}),
    so the USEFUL directions are ~ A e^{(Sigma-1)H/Sigma} long, i.e. e^{Omega(n)} longer
    than the box, and every useful a has cofactor product >= e^{(Sigma-1)H - o(H)}.
  * at t = Sigma, Delta = 0 and nothing is forced: the control.
"""
import sys, math, itertools
sys.path.insert(0, "/home/armando/claude-scratch/factoring-in-p-sa/sa-highdeg/scripts")
from n4rlib import resultant, lll, sublattice_det

def isprime(x):
    if x < 2: return False
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        if x % a == 0: return x == a
    d = x-1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        y = pow(a,d,x)
        if y in (1,x-1): continue
        for _ in range(s-1):
            y = y*y % x
            if y == x-1: break
        else: return False
    return True

def ev(f,x):
    r = 0
    for c in reversed(f): r = r*x + c
    return r

def mahler_log(f):
    deg = len(f)-1
    while deg > 0 and f[deg] == 0: deg -= 1
    lc = f[deg]
    if deg == 0: return math.log(abs(lc))
    c = [complex(x)/lc for x in f[:deg+1]]
    z = [complex(0.4,0.9)**k for k in range(deg)]
    for _ in range(400):
        nw = []
        for i in range(deg):
            num = sum(c[j]*z[i]**j for j in range(deg+1)); den = 1+0j
            for j in range(deg):
                if j != i: den *= (z[i]-z[j])
            nw.append(z[i]-num/den if den != 0 else z[i])
        z = nw
    return math.log(abs(lc)) + sum(math.log(max(1.0,abs(r))) for r in z)

def has_rational_root(f):
    deg = len(f)-1
    if f[0] == 0: return True
    def divs(k):
        k = abs(k); o = []
        i = 1
        while i*i <= k and i < 200000:
            if k % i == 0: o += [i,k//i]
            i += 1
        return set(o)
    for pp in divs(f[0]):
        for qq in divs(f[deg]):
            for sp in (pp,-pp):
                if sum(f[j]*sp**j*qq**(deg-j) for j in range(deg+1)) == 0: return True
    return False

def irred(f):
    deg = len(f)-1
    if deg == 1: return True
    if has_rational_root(f): return False
    if deg == 2:
        D = f[1]**2-4*f[0]*f[2]
        return not (D >= 0 and math.isqrt(D)**2 == D)
    if deg == 3: return True
    return True     # deg 4: screened only for rational roots -> flagged in output

def hensel(f,r,p,k):
    fp = [i*f[i] for i in range(1,len(f))]
    mod = p
    while mod < p**k:
        mod2 = min(mod*mod, p**k)
        d = ev(fp,r) % mod2
        try: dinv = pow(d,-1,mod2)
        except ValueError: return None
        r = (r - ev(f,r)*dinv) % mod2; mod = mod2
    r %= p**k
    return r if ev(f,r) % p**k == 0 else None

def crt(a1,m1,a2,m2): return (a1 + m1*((a2-a1)*pow(m1,-1,m2) % m2)) % (m1*m2)

def polymul(a,b):
    r = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j] += x*y
    return r

def polydivexact(a, b):
    """a / b exactly over Z, or None"""
    a = a[:];
    while len(a) > 1 and a[-1] == 0: a.pop()
    db = len(b)-1
    q = [0]*(len(a)-db) if len(a) > db else None
    if q is None: return None
    for i in range(len(a)-1, db-1, -1):
        if a[i] % b[db]: return None
        c = a[i]//b[db]; q[i-db] = c
        for j in range(db+1): a[i-db+j] -= c*b[j]
    return q if all(x == 0 for x in a) else None

def build(t, roots):      # roots = [(rho,P), ...]
    rows = [[0]*t for _ in range(t)]
    M = 1
    for _,P in roots: M *= P
    rows[0][0] = M
    for j in range(1,t):
        (r1,P1),(r2,P2) = roots
        rows[j][0] = crt((-pow(r1,j,P1)) % P1, P1, (-pow(r2,j,P2)) % P2, P2)
        rows[j][j] = 1
    return rows

def primes_upto(B):
    s = [True]*(B+1); s[0]=s[1]=False
    for i in range(2,int(B**.5)+1):
        if s[i]:
            for j in range(i*i,B+1,i): s[j]=False
    return [i for i,v in enumerate(s) if v]
PR = primes_upto(2000)

def deg1_prime(f, avoid):
    for p in PR:
        if p in avoid: continue
        fp = [i*f[i] for i in range(1,len(f))]
        for r in range(p):
            if ev(f,r) % p == 0 and ev(fp,r) % p != 0: return p,r
    return None,None

OUT = []
def run(N, f1, f2, t, tag, R=2):
    n = math.log(N); d1,d2 = len(f1)-1, len(f2)-1; S = d1+d2
    h1,h2 = mahler_log(f1), mahler_log(f2); H = h1+h2
    OUT.append(f"--- {tag}: d=({d1},{d2}) Sigma={S} t={t}  n={n:.2f} h1={h1:.2f} h2={h2:.2f} H={H:.2f}")
    OUT.append(f"    irred {irred(f1)}/{irred(f2)}  N|Res(f1,f2) {resultant(f1,f2)%N==0}  "
               f"D3 L1: (d2h1+d1h2)/n = {(d2*h1+d1*h2)/n:.3f}")
    if t <= S:
        # control: no forced balance equation; use ell = t*(t-1)*H (arbitrary) to compare
        ell = t*(t-1)*H
        OUT.append(f"    CONTROL t<=Sigma: Delta = f1*f2*Z[x]_(<{t-S}) is EMPTY (rank {max(0,t-S)})")
    else:
        ell = t*(t-1)*H/(t-S)
    q1 = d1*ell/t + (t-1)*h1; q2 = d2*ell/t + (t-1)*h2
    p1,r1 = deg1_prime(f1, set()); p2,r2 = deg1_prime(f2, {p1})
    if p1 is None or p2 is None: OUT.append("    no degree-1 primes"); return
    k1 = max(1,round(q1/math.log(p1))); k2 = max(1,round(q2/math.log(p2)))
    P1,P2 = p1**k1, p2**k2
    rho1 = hensel(f1,r1,p1,k1); rho2 = hensel(f2,r2,p2,k2)
    if rho1 is None or rho2 is None: OUT.append("    hensel fail"); return
    rows = build(t, [(rho1,P1),(rho2,P2)])
    D = P1*P2; lnA = math.log(D)/t
    det = sublattice_det(rows,t)
    red = lll(rows)
    rads = sorted(max(abs(x) for x in v) for v in red)
    f1f2 = polymul(f1,f2)
    radf1f2 = max(abs(x) for x in f1f2)
    OUT.append(f"    ln Q1={math.log(P1):.2f} ln Q2={math.log(P2):.2f} ln D={math.log(D):.2f} "
               f"index-ok={det==D}  ln A={lnA:.2f}")
    OUT.append(f"    ln rad(f1*f2) = {math.log(radf1f2):.2f}   (bound H + Sigma ln2 = {H+S*math.log(2):.2f}); "
               f"ln A - ln rad(f1f2) = {lnA-math.log(radf1f2):+.2f}")
    OUT.append("    LLL basis: " + ", ".join(f"{math.log(r)-lnA:+.2f}" for r in rads) + "   (ln lambda_j - ln A)")
    # which reduced vectors are degenerate (divisible by f1 or f2)?
    degen = 0; useful_min = None
    for v in red:
        vv = v[:]
        isdeg = (polydivexact(vv,f1) is not None) or (polydivexact(vv,f2) is not None)
        if isdeg: degen += 1
        else:
            r = max(abs(x) for x in vv)
            useful_min = r if useful_min is None else min(useful_min, r)
    OUT.append(f"    reduced basis vectors divisible by f1 or f2: {degen} of {t}  (predicted >= {max(0,t-S)})")
    # enumerate and measure cofactors of USEFUL vectors
    best = None; worstg = 0; cnt = 0; degcnt = 0
    RR = R if t <= 5 else 1
    for cv in itertools.product(range(-RR,RR+1), repeat=t):
        if all(x==0 for x in cv): continue
        a = [sum(cv[i]*red[i][j] for i in range(t)) for j in range(t)]
        N1 = resultant(a,f1); N2 = resultant(a,f2)
        if N1 == 0 or N2 == 0: degcnt += 1; continue
        assert N1 % P1 == 0 and N2 % P2 == 0, "divisibility failed"
        cnt += 1
        g = abs(N1)//P1 * (abs(N2)//P2)
        r = max(abs(x) for x in a)
        if best is None or g < best[0]: best = (g, r, abs(N1)//P1, abs(N2)//P2)
    if best:
        g, r, g1, g2 = best
        pred = (S-1)*H/S if t > S else 0.0
        OUT.append(f"    enumeration [-{R},{R}]^{t}: {cnt} useful, {degcnt} degenerate (N_i = 0)")
        OUT.append(f"    SMALLEST useful cofactor product: ln(g1*g2) = {math.log(g):.2f}  "
                   f"(ln g1={math.log(max(1,g1)):.2f}, ln g2={math.log(max(1,g2)):.2f});  = {math.log(g)/n:.2f} n")
        OUT.append(f"    its ln rad - ln A = {math.log(r)-lnA:+.2f};  predicted useful excess "
                   f"(Sigma-1)H/Sigma = {pred:+.2f}  -> cofactor prediction (Sigma-1)H = {(S-1)*H if t>S else 0:.2f}")
    OUT.append("")
    print("\n".join(OUT[_START[0]:]), flush=True)
    _START[0]=len(OUT)

_START=[0]
p = 4099; q = 4111
while not isprime(p): p += 2
while not isprime(q): q += 2
N = p*q
OUT.append(f"N = {N} = {p}*{q}  ({N.bit_length()} bits), n = {math.log(N):.3f}")
OUT.append("")

m = math.isqrt(N)+1
# (1,2): f1 = x-m, f2 monic quadratic through m
b = 1
while True:
    c = (-(m*m+b*m)) % N
    if c > 0 and b*b-4*c < 0 and irred([c,b,1]): break
    b += 1
f2q = [c,b,1]
for t in (3,4,5,6):
    run(N, [-m,1], f2q, t, f"deg(1,2) t={t}")

# (1,3): m3 = N^(1/3), f2 = base-m3 cubic
m3 = int(round(N**(1/3)))
while m3**3 > N: m3 -= 1
while True:
    cs = []; x = N
    for _ in range(4): cs.append(x % m3); x //= m3
    if x == 0 and cs[3] != 0:
        for j in range(3):
            if cs[j] > m3//2: cs[j] -= m3; cs[j+1] += 1
        if cs[3] != 0 and irred(cs) and ev(cs,m3) % N == 0: break
    m3 -= 1
    if m3 < 3: raise SystemExit("no cubic found")
for t in (4,5,6):
    run(N, [-m3,1], cs, t, f"deg(1,3) t={t}")

# (2,2): two short quadratics through m
rows = [[N,0,0],[(-m)%N,1,0],[(-m*m)%N,0,1]]
rr = sorted(lll(rows), key=lambda v: max(abs(x) for x in v))
cands = []
for cv in itertools.product(range(-3,4), repeat=3):
    if all(x == 0 for x in cv): continue
    v = [sum(cv[i]*rr[i][j] for i in range(3)) for j in range(3)]
    if v[2] == 0: continue
    if not irred(v): continue
    if ev(v, m) % N != 0: continue
    if any(resultant(v, w) == 0 for w in cands): continue
    cands.append(v)
cands.sort(key=lambda v: max(abs(x) for x in v))
OUT.append(f"deg(2,2) candidate quadratics found: {len(cands)}; two shortest: "
           f"{cands[0] if cands else None}, {cands[1] if len(cands)>1 else None}")
if len(cands) >= 2:
    for t in (4,5,6):
        run(N, cands[0], cands[1], t, f"deg(2,2) t={t}")
else:
    OUT.append("deg(2,2): could not find two irreducible quadratics")
print("\n".join(OUT[_START[0]:]), flush=True)
