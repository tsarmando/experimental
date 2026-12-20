"""sa-highdeg end-to-end: the t > Sigma artefact at degree vector (1,2), run as a
real algorithm on a small semiprime.  Question: does the model-legal artefact
actually factor N, or is it degenerate?

Sides: f1 = x - m (d1=1), f2 = x^2 + b x + c monic, IMAGINARY quadratic (unit group +-1),
f1(m)=0, f2(m) = 0 mod N.  t = 4 > Sigma = 3.
Forced divisors: Q1 = p1^k1 | a(m), Q2 = p2^k2 | Norm(a(alpha)), via
L = {a : a(m) = 0 mod Q1, a(rho2) = 0 mod Q2}, rho2 = Hensel root of f2 mod p2^k2.
Then: relations, F2 kernel, exact square roots in Z[alpha], gcd.
"""
import sys, math
sys.path.insert(0, "/home/armando/claude-scratch/factoring-in-p-sa/sa-highdeg/scripts")
from n4rlib import resultant, lll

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

def primes_upto(B):
    s = [True]*(B+1); s[0:2] = [False,False]
    for i in range(2,int(B**0.5)+1):
        if s[i]:
            for j in range(i*i,B+1,i): s[j] = False
    return [i for i,v in enumerate(s) if v]

def factor_small(x, plist):
    x = abs(x); f = {}
    for p in plist:
        while x % p == 0: f[p] = f.get(p,0)+1; x //= p
        if x == 1: break
    return f, x          # remainder 1 means fully factored

def poly_eval(f, x):
    r = 0
    for c in reversed(f): r = r*x + c
    return r

def hensel(f, r, p, k):
    fp = [i*f[i] for i in range(1,len(f))]
    mod = p
    while mod < p**k:
        mod2 = min(mod*mod, p**k)
        d = poly_eval(fp, r) % mod2
        try: dinv = pow(d,-1,mod2)
        except ValueError: return None
        r = (r - poly_eval(f,r)*dinv) % mod2
        mod = mod2
    r %= p**k
    return r if poly_eval(f,r) % p**k == 0 else None

def crt(a1,m1,a2,m2):
    return (a1 + m1*((a2-a1)*pow(m1,-1,m2) % m2)) % (m1*m2)

LOG = []
def say(s): LOG.append(s); 

# ---- instance ----
p = 4099; q = 4111
while not isprime(p): p += 2
while not isprime(q): q += 2
N = p*q; n = math.log(N)
m = math.isqrt(N) + 1
b = 1
while True:
    c = (-(m*m + b*m)) % N
    disc = b*b - 4*c
    if c > 0 and disc < 0 and poly_eval([c,b,1], m) % N == 0:
        break
    b += 1
f1 = [-m, 1]; f2 = [c, b, 1]
h1 = math.log(m); h2 = math.log(c)          # M(x^2+bx+c) = c for |roots|>1
H = h1 + h2; t = 4; Sigma = 3
say(f"N = {N} = {p}*{q}   n = {n:.3f}  ({N.bit_length()} bits)")
say(f"f1 = x - {m};  f2 = x^2 + {b}x + {c}   disc = {disc} < 0 (imaginary quadratic, units = +-1)")
say(f"f2(m) mod N = {poly_eval(f2,m)%N};  Res(f1,f2) mod N = {resultant(f1,f2)%N}")
say(f"h1 = {h1:.3f}  h2 = {h2:.3f}  H = {H:.3f};  D3 Lemma 1 check: d2*h1+d1*h2 = {2*h1+h2:.3f} >= n-2ln2 = {n-2*math.log(2):.3f}  -> {2*h1+h2 >= n-2*math.log(2)}")
ell = t*(t-1)*H/(t-Sigma)
q1 = 1*ell/t + (t-1)*h1
q2 = 2*ell/t + (t-1)*h2
say(f"t = {t} > Sigma = {Sigma}:  ell = {ell:.3f} = {ell/n:.3f} n;  q1 = {q1:.3f}, q2 = {q2:.3f}; "
    f"q1+q2 = {q1+q2:.3f}  (kappa = {(q1+q2)/ell:.6f})")

p1 = 2; k1 = round(q1/math.log(p1)); Q1 = p1**k1
# degree-1 prime for f2
p2 = None
for cand in primes_upto(500):
    if cand == p1: continue
    for r in range(cand):
        if poly_eval(f2,r) % cand == 0 and (2*r+b) % cand != 0:
            p2 = cand; r2 = r; break
    if p2: break
k2 = round(q2/math.log(p2)); Q2 = p2**k2
rho2 = hensel(f2, r2, p2, k2)
say(f"Q1 = {p1}^{k1}: ln Q1 = {math.log(Q1):.3f} (target {q1:.3f})")
say(f"Q2 = {p2}^{k2}: ln Q2 = {math.log(Q2):.3f} (target {q2:.3f});  rho2 ok = {rho2 is not None}")
D = Q1*Q2; lnA = math.log(D)/t
say(f"ln D = {math.log(D):.3f};  ln A = ln D / t = {lnA:.3f}  (A = e^{lnA:.1f} ~ N^{lnA/n:.2f})")

rows = [[0]*t for _ in range(t)]
rows[0][0] = Q1*Q2
for j in range(1,t):
    rows[j][0] = crt((-pow(m,j,Q1)) % Q1, Q1, (-pow(rho2,j,Q2)) % Q2, Q2)
    rows[j][j] = 1
red = lll(rows)
say("LLL sup-norms (ln, vs ln A = %.2f): " % lnA + ", ".join(f"{math.log(max(abs(x) for x in v)):.2f}" for v in red))

# ---- enumerate, build relations ----
R = 5
recs = []
divfail = 0
import itertools
for cv in itertools.product(range(-R,R+1), repeat=t):
    if all(x == 0 for x in cv): continue
    a = [sum(cv[i]*red[i][j] for i in range(t)) for j in range(t)]
    N1 = poly_eval(f1 and a, 0) if False else resultant(a, f1)
    if N1 == 0: continue
    N2 = resultant(a, f2)
    if N2 == 0: continue
    if N1 % Q1 or N2 % Q2: divfail += 1; continue
    recs.append((a, N1, N2, N1//Q1, N2//Q2))
say(f"enumerated coefficient box [-{R},{R}]^{t}: {len(recs)} usable, divisibility failures {divfail}")
if recs:
    g1s = [abs(r[3]) for r in recs]; g2s = [abs(r[4]) for r in recs]
    say(f"cofactor gamma_1: max {max(g1s)} (ln {math.log(max(g1s)):.2f});  "
        f"gamma_2: max {max(g2s)} (ln {math.log(max(g2s)):.2f})")
    say(f"   compare ln Q1 = {math.log(Q1):.2f}, ln Q2 = {math.log(Q2):.2f}, n = {n:.2f}")
    say(f"   => the artefact's claim (cofactors poly-size while ln Q_i = Theta(n)) is "
        f"{'CONFIRMED' if max(g2s) < N else 'REFUTED'}")

B = 2000
plist = primes_upto(B)
rel = []
for (a,N1,N2,g1,g2) in recs:
    F1, rem1 = factor_small(g1, plist)
    F2, rem2 = factor_small(g2, plist)
    if rem1 != 1 or rem2 != 1: continue
    F1[p1] = F1.get(p1,0) + k1
    F2[p2] = F2.get(p2,0) + k2
    rel.append((a,N1,N2,F1,F2))
say(f"fully-factored relations (both cofactors {B}-smooth): {len(rel)}")

cols = []
for (_,_,_,F1,F2) in rel:
    for pp in F1: 
        if ('s1',pp) not in cols: cols.append(('s1',pp))
    for pp in F2:
        if ('s2',pp) not in cols: cols.append(('s2',pp))
cols = [('sgn1',0),('sgn2',0)] + cols
say(f"F2 matrix: {len(rel)} rows x {len(cols)} cols (unknowns)  -> relations exceed unknowns: {len(rel) > len(cols)}")

idx = {cc:i for i,cc in enumerate(cols)}
M = []
for (a,N1,N2,F1,F2) in rel:
    v = 0
    if N1 < 0: v |= 1 << idx[('sgn1',0)]
    if N2 < 0: v |= 1 << idx[('sgn2',0)]
    for pp,ee in F1.items():
        if ee & 1: v |= 1 << idx[('s1',pp)]
    for pp,ee in F2.items():
        if ee & 1: v |= 1 << idx[('s2',pp)]
    M.append(v)

# F2 kernel by gaussian elimination with history
nr = len(M)
hist = [1 << i for i in range(nr)]
piv = {}
kernel = []
for i in range(nr):
    v = M[i]; h = hist[i]
    while v:
        bpos = v.bit_length()-1
        if bpos in piv:
            v ^= piv[bpos][0]; h ^= piv[bpos][1]
        else:
            piv[bpos] = (v,h); break
    if v == 0: kernel.append(h)
say(f"F2 kernel vectors found: {len(kernel)}")

# ---- square roots and gcd ----
def mul_in_order(x, y, b, c):
    """(u1+v1 a)(u2+v2 a) with a^2 = -b a - c"""
    u1,v1 = x; u2,v2 = y
    return (u1*u2 - c*v1*v2, u1*v2 + u2*v1 - b*v1*v2)

def sqrt_in_order(U, V, b, c):
    """exact square root of U+V*alpha in Z[alpha], alpha^2=-b alpha - c, or None"""
    # Tr(xi^2) = 2U - bV ; N(xi^2) = U^2 - b U V + c V^2
    Tsq = 2*U - b*V
    Nsq = U*U - b*U*V + c*V*V
    if Nsq < 0: return None
    nm = math.isqrt(Nsq)
    if nm*nm != Nsq: return None
    for sN in (nm, -nm):
        val = Tsq + 2*sN
        if val < 0: continue
        T = math.isqrt(val)
        if T*T != val: continue
        for sT in (T,-T):
            # 2u - v b = sT ; u^2 - u v b + v^2 c = sN
            # => u = (sT + v b)/2
            # (sT+vb)^2/4 - (sT+vb)vb/2 + v^2 c = sN
            # sT^2/4 + sT v b/2 + v^2b^2/4 - sT v b/2 - v^2 b^2/2 + v^2 c = sN
            # sT^2/4 - v^2 b^2/4 + v^2 c = sN
            num = sT*sT - 4*sN
            den = b*b - 4*c
            if den == 0 or num % den: continue
            vv = num//den
            if vv < 0: continue
            v0 = math.isqrt(vv)
            if v0*v0 != vv: continue
            for v in (v0,-v0):
                if (sT + v*b) % 2: continue
                u = (sT + v*b)//2
                if mul_in_order((u,v),(u,v),b,c) == (U,V): return (u,v)
    return None

found = []
for kv in kernel[:40]:
    S = [i for i in range(nr) if (kv >> i) & 1]
    if not S or len(S) % 2: 
        pass
    prod1 = 1
    for i in S: prod1 *= rel[i][1]
    if prod1 < 0: continue
    X = math.isqrt(prod1)
    if X*X != prod1: continue
    el = (1,0)
    for i in S:
        a = rel[i][0]
        # a(alpha) in Z[alpha]: reduce a mod f2
        aa = a[:]
        for dd in range(len(aa)-1, 1, -1):
            cf = aa[dd]; aa[dd] = 0
            aa[dd-1] -= cf*b; aa[dd-2] -= cf*c
        el = mul_in_order(el, (aa[0], aa[1]), b, c)
    s = sqrt_in_order(el[0], el[1], b, c)
    if s is None: continue
    Y = (s[0] + s[1]*m) % N
    g = math.gcd((X - Y) % N, N); g2_ = math.gcd((X+Y) % N, N)
    found.append((len(S), g, g2_))
say(f"kernel vectors with BOTH exact square roots: {len(found)} of {min(40,len(kernel))} tried")
nontriv = [f for f in found if 1 < f[1] < N or 1 < f[2] < N]
for f in found[:15]:
    say(f"   |S|={f[0]:3d}  gcd(X-Y,N)={f[1]}  gcd(X+Y,N)={f[2]}")
say(f"NONTRIVIAL FACTORISATIONS: {len(nontriv)}  -> artefact {'IS a real algorithm here' if nontriv else 'produced NO factor (degenerate)'}")
print("\n".join(LOG))
