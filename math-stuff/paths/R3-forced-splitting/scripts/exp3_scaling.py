"""Exp 3: how large can the forced-splitting gain be, and against which yardstick?
(a) measured gain ln(S/Ca) vs Dickman piece prediction ln(prod rho(u_i)/rho(u)) from exp1;
(b) asymptotic: for a^k-b^k with highly composite k, gain exponent
    g = ln prod_d rho(v_d) - ln rho(u)   vs  u log u,  in the L[1/3] parameter regime;
(c) the residual (structure beyond size): ln(S/Cpa) — fit vs size and #pieces."""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import sympy as sp
from common import rho
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out')
R = json.load(open(os.path.join(OUT, 'exp1.json')))
print('(a) measured vs predicted gain (exp1, structured families with >=2 pieces)')
X, Y, Z = [], [], []
for r in R:
    if r['npieces'] < 2 or r['Ca'] == 0 or r['hits'] < 100: continue
    g_meas = math.log(r['S'] / r['Ca']); g_pred = math.log(r['rhoP'] / r['rhoT'])
    resid = math.log(r['S'] / r['Cpa'])
    X.append(g_pred); Y.append(g_meas); Z.append((r['T'], r['npieces'], resid))
    print(f"  {r['family']:20s} T={r['T']} pieces={r['npieces']} ln gain meas={g_meas:5.2f} pred(rho)={g_pred:5.2f} residual ln(S/Cpa)={resid:+.3f}")
X, Y = np.array(X), np.array(Y)
sl, ic = np.polyfit(X, Y, 1)
print(f'  fit ln(S/Ca) = {sl:.3f} * ln(rhoP/rhoT) + {ic:.3f}   (corr {np.corrcoef(X, Y)[0,1]:.3f})')
res = np.array([z[2] for z in Z]); Ts = np.array([z[0] for z in Z]); npc = np.array([z[1] for z in Z])
A = np.vstack([np.ones_like(Ts), Ts, npc]).T
coef = np.linalg.lstsq(A, res, rcond=None)[0]
print(f'  residual fit ln(S/Cpa) = {coef[0]:+.3f} {coef[1]:+.4f}*T {coef[2]:+.3f}*pieces; mean {res.mean():+.3f} sd {res.std():.3f}')

def lnrho(u):
    if u <= 1: return 0.0
    if u < 39: return math.log(rho(u))
    # asymptotic ln rho(u) ~ -u(log u + log log u - 1 + (loglog u - 1)/log u)
    L = math.log(u); LL = math.log(L)
    return -u * (L + LL - 1 + (LL - 1) / L)

print('\n(b) asymptotic gain for a^k-b^k, k = highly composite <= kmax, in the L[1/3] regime')
print('  log2N   u     logB   k      pieces  maxpiece_frac  gain/(u ln u)   [gain = ln prod rho(v_d) - ln rho(u)]')
rows = []
for lg2N in (512, 1024, 4096, 2**14, 2**16, 2**18, 2**20):
    lnN = lg2N * math.log(2); llN = math.log(lnN)
    lnB = (8/9) ** (1/3) * lnN ** (1/3) * llN ** (2/3)       # GNFS optimum smoothness bound
    lnV = 2 * (8/3) ** (1/3) * lnN ** (2/3) * llN ** (1/3)    # GNFS norm size (both sides)
    u = lnV / lnB
    # best case: V = a^k - b^k with a=2 (smallest base): k = lnV/ln2; choose highly composite k <= that
    kmax = int(lnV / math.log(2))
    best = None
    for k in [m for m in (2, 6, 12, 60, 120, 360, 720, 2520, 5040, 27720, 55440, 720720, 1441440, 12252240, 232792560, 5354228880) if m <= kmax][-2:]:
        ds = sp.divisors(k); lam = math.log(2) / lnB   # each unit of degree contributes ln2/lnB to u
        vs = [int(sp.totient(d)) * lam for d in ds]
        g = sum(lnrho(v) for v in vs) - lnrho(k * lam)
        uu = k * lam
        best = (k, len(ds), max(vs) / uu, g / (uu * math.log(uu)), uu)
    rows.append((lg2N, best))
    print(f'  {lg2N:6d} {best[4]:6.1f} {lnB:6.1f} {best[0]:8d} {best[1]:6d} {best[2]:10.3f} {best[3]:12.3f}')
print('  (gain/(u ln u) -> 1 would mean the full Dickman penalty is cancelled; it is measured against ')
print('   rho of the *total* size, which is not the size that Lemma 1 constrains -- see REPORT.)')

print('\n(c) Murphy-alpha gain bound: e^{-alpha} <= B^{n-1} only if all p<=B have n roots;')
print('    realistic forced roots mod small primes cost coefficient height. Measured alphas (exp2):')
for fn in ('exp2.json',):
    for r in json.load(open(os.path.join(OUT, fn))):
        if r['T'] == 64: print(f"    n={r['deg']:2d} alpha={sum(r['alphas']):5.2f} alpha_generic={r['alpha_gen']:5.2f}  {r['family'][:30]}")
