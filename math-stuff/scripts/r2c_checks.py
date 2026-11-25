#!/usr/bin/env python3
"""R2-C audit-2 sanity checks.  Output: out/r2c_checks.txt

A. L[3/4] Lemma 6.3: re-add the paper's q-exponent; independent 2-D Burgess exponent.
B. L[3/4] Lemma 5.1(2): brute-force the Walsh-Hadamard positivity for products of prime
   powers (K=3,4), with and without the F2-linearity of the splitting signs.
C. Effective thresholds: Lemma 6.4 (via C_* of Lemma 6.3), L[3/4] Sec 9-10 margins,
   L[1/3] Lemma 3.6(4) o(1) term V^omega.
D. Empirical 2-D character sums  sum chi(a + b s) over Gaussian integers of norm <= W.
"""
from fractions import Fraction as Fr
import itertools, math, random

out = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

# ---------------- A ----------------
P("== A. Lemma 6.3 exponent bookkeeping")
terms = [Fr(1,3200), Fr(1,16000), Fr(-3,80), Fr(1,32000), Fr(-15,256), Fr(3,32), Fr(3,8000)]
P("paper's sum =", sum(terms), "(paper: -1/640)", sum(terms) == Fr(-1,640))
# 2-D Burgess: |S| << W^{1-1/r} q^{(r+1)/(4r^2)}  (W = number of lattice points ~ norm bound)
for r in (2,3,4,8,16):
    thr = Fr(r+1, 4*r)
    sav = lambda w: -Fr(1,r)*w + Fr(r+1, 4*r*r)   # exponent of q in |S|/W at W=q^w
    P(f"r={r:2d}: nontrivial iff W > q^{float(thr):.4f};  saving at W=q^0.3: q^{float(sav(Fr(3,10))):+.5f};"
      f" at W=q^{{91/300}}: q^{float(sav(Fr(91,300))):+.5f}")
P("paper uses r=8 (16th moment), W in [q^0.3, q^0.4]; claims saving q^{-1/4000}=q^-0.00025 (conservative).")
P("=> Lemma 6.3 lies INSIDE the classical Burgess range (count-threshold 1/4); it is not the barrier-breaking step.")

# ---------------- B ----------------
P("\n== B. Lemma 5.1(2) Walsh-Hadamard positivity, brute force")
def dot(l, w): return sum(a*b for a, b in zip(l, w)) % 2
def b_local(l, g, alpha, chir, e):
    """b_l(r^e) from the definitions. l in V_r <=> l.g = 0 (r splits in F_l)."""
    if dot(l, g) == 0:            # split: p, pbar with chi*(p)=alpha, chi*(pbar)=chi(r)*alpha
        beta = chir*alpha
        return sum(alpha**j * beta**(e-j) for j in range(e+1))
    return (chir**(e//2)) if e % 2 == 0 else 0   # inert: chi*(rO)=chi(r)
def run(K, trials, linear, rng):
    Ls = list(itertools.product((0,1), repeat=K))
    worst = None; fails = 0
    for _ in range(trials):
        k = rng.randint(1,4); locs = []
        for _ in range(k):
            g = tuple(rng.randint(0,1) for _ in range(K))
            chir = rng.choice((1,-1)); e = rng.randint(1,4)
            if linear:
                v1 = tuple(rng.randint(0,1) for _ in range(K))
                al = {l: (-1)**dot(l, v1) for l in Ls}
            else:
                al = {l: rng.choice((1,-1)) for l in Ls}
            locs.append((g, chir, e, al))
        tot = 0
        for l in Ls:
            if not any(l):  # l = 0: paper's b0(n) = sum_w hat b_w(n); for l=0 b_l is the 'trivial' count
                continue
            pr = 1
            for g, chir, e, al in locs: pr *= b_local(l, g, al[l], chir, e)
            tot += pr
        # add b0(n) := prod_v (sum_w hat b_w(r^e)) computed from the paper's case table
        b0 = 1
        for g, chir, e, al in locs:
            if chir == 1: b0 *= e+1
            else: b0 *= (0 if e % 2 else 1)
        val = tot + b0
        if val < 0: fails += 1
        worst = val if worst is None else min(worst, val)
    return worst, fails
rng = random.Random(1)
for K in (3,4):
    w, f = run(K, 4000, True, rng)
    P(f"K={K} linear signs (as forced by compositum identity): min sum_l b_l(n) = {w}, negatives = {f}/4000")
    w, f = run(K, 4000, False, rng)
    P(f"K={K} arbitrary signs (no compositum identity):       min sum_l b_l(n) = {w}, negatives = {f}/4000")
P("(chi(r)=+1 cases only matter for linearity; chi(r)=-1 cases are sign-independent.)")

# ---------------- C ----------------
P("\n== C. Effective thresholds")
# C_* = prod_{l<2^800} max_{m>=1} (m+1)/l^{m/800}; ln C_* ~ integral over primes (PNT)
def f(lnl):
    best = 0.0
    for m in range(1, 4000):
        v = math.log(m+1) - m*lnl/800
        if v > best: best = v
        if m*lnl/800 > math.log(m+1) + 50: break
    return best
# sum over primes ~ int f(ln x)/ln x dx = int f(t) e^t / t dt, t=ln x, t in [ln 2, 800 ln 2]
T = 800*math.log(2); n = 20000; s = 0.0
for i in range(n):
    t = math.log(2) + (T-math.log(2))*(i+0.5)/n
    s += f(t)*math.exp(t - T)/t   # scaled by e^{-T} to avoid overflow
s *= (T-math.log(2))/n
log10_lnCstar = math.log10(s) + T/math.log(10)
P(f"Lemma 6.3: ln C_* ~ 10^{log10_lnCstar:.1f}; C_B' ~ C_*^(1/8) so ln(2C_B'+2) ~ 10^{log10_lnCstar-0.9:.1f}")
mthr = math.ceil(math.log2(8200) + (log10_lnCstar-0.9)*math.log2(10))
P(f"Lemma 6.4: m_thr ~ {mthr}, so the contradiction needs ln q >= 0.99*2^m_thr ~ 10^{mthr*math.log10(2):.0f}")
P("  (effective but astronomically large; Theorem 1.2 is an O()-statement so this is not a gap)")
# L[3/4] Prop 9.3 margin: prime-sum bound ~ L^{1.055} e^{lambda/2} e^{-0.17 L^0.005} must be << L^-4
def first(pred, lo=1.0, hi=4000.0):
    for _ in range(200):
        mid = (lo+hi)/2
        if pred(mid): hi = mid
        else: lo = mid
    return hi
# work with x = log10 L
x = first(lambda x: 0.17*10**(0.005*x) > (1.055+4+0.34)*x*math.log(10))
P(f"L[3/4] Lemma 9.2(1)/Prop 9.3: e^(-0.17 L^0.005) beats L^5.4 only for ln N >~ 10^{x:.0f}")
x2 = first(lambda x: 10**(0.01*x) > 10*x*math.log(10))
P(f"L[3/4] Sec 10 arch diagonal dominance kappa L^0.31 vs L^0.30 ln L (const~10): ln N >~ 10^{x2:.0f}")
x3 = first(lambda x: 1.38*10**(0.01*x) > 30, 1, 1000)
P(f"L[3/4] Sec 10(d) E_hi pair bound B^-2 e^(30L^0.35): ln N >~ 10^{x3:.0f}")
# L[1/3] Lemma 3.6(4): V^omega(f0) = L(1/3, 26 ln(0.6 lnlnN)/lnlnN) must be small vs ~2.5 margin
for lnlnN in (17.4, 50, 200, 1000, 5000):
    P(f"L[1/3] Lemma 3.6(4): lnlnN={lnlnN:6}: V^omega exponent c = {26*math.log(0.6*lnlnN)/lnlnN:.3f} (needs << 2.49)")
P("  At the ParamsValid threshold (lnN~3.7e7, lnlnN~17.4) the L(1/3,o(1)) is L(1/3,~4.3): Lemma 3.6(4)(a)'s")
P("  'L(1/3,1.50)' only holds for lnlnN >~ 100; harmless asymptotically (N0 is 'enlarged' in Thm 1.1 proof).")

# ---------------- D ----------------
P("\n== D. Empirical 2-D sums  S = sum_{0<a^2+b^2<=W} chi(a+b s mod p), s^2=-1")
def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p-1)//2, p) == 1 else -1
def sqrtm1(p):
    for c in range(2, p):
        if legendre(c, p) == -1: return pow(c, (p-1)//4, p)
for p in (1000033, 10000141, 100000037):
    if p % 4 != 1: continue
    s = sqrtm1(p)
    for expo in (0.25, 0.3, 1/3):
        W = int(p**expo); R = int(math.isqrt(W))
        S = 0; n = 0
        for a in range(-R, R+1):
            for b in range(-R, R+1):
                if 0 < a*a+b*b <= W:
                    S += legendre(a + b*s, p); n += 1
        P(f"p={p} W=p^{expo:.3f}={W:7d}: points={n:6d} |S|/points={abs(S)/n:.4f}  1/sqrt(points)={1/math.sqrt(n):.4f}")
P("(square-root cancellation at these toy sizes; consistent with, not evidence for, the asymptotic bound)")

open(__file__.rsplit('/scripts/',1)[0] + '/out/r2c_checks.txt','w').write("\n".join(out)+"\n")
