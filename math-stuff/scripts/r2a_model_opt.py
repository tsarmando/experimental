"""R2-A: optimise the two-ring / r-ring smoothness-sieve model.
Asymptotic: units n^{1/3}(ln n)^{2/3} for log E (=c), log B (=b); D = delta (n/ln n)^{1/3}.
Norm log-size S = (Sigma/t) e + (t-1) kappa n / Sigma ; u log u ~ (1/3) S/b * scale.
Constraint (two rings): e >= b + (delta*e/t + (t-1)*kappa/delta)/(3b) ; cost exponent = max(e, lam*b).
kappa=1: resultant only (all N, SNFS-tight); kappa=2: resultant+counting (most N, GNFS).
"""
from math import log, exp, sqrt
def linspace(a,b,k): return [a+(b-a)*i/(k-1) for i in range(k)]
def brentq(f,a,b):
    fa,fb=f(a),f(b)
    if fa*fb>0: raise ValueError
    for _ in range(200):
        m=(a+b)/2; fm=f(m)
        if fa*fm<=0: b,fb=m,fm
        else: a,fa=m,fm
    return (a+b)/2

def asym_c(kappa, t=2, lam=2.0, extra=0.0):
    # extra: added slack on the left (e.g. 2 log r) in same units, as multiple of cost exponent c
    best = 1e9
    for b in linspace(0.05, 3, 600):
        # smallest e satisfying constraint, minimising over delta
        def g(e):
            sterm = 2*sqrt(e/t*(t-1)*kappa)  # min over delta of delta*e/t+(t-1)kappa/delta
            return e*(1+extra) - b - sterm/(3*b)
        try:
            e = brentq(g, 1e-6, 50)
        except ValueError:
            continue
        c = max(e, lam*b)
        best = min(best, c)
    return best

print("== asymptotic model constants (two rings) ==")
for kappa, name, ref in [(1, "resultant only (all N)", (32/9)**(1/3)), (2, "resultant+counting (most N)", (64/9)**(1/3))]:
    for lam in (1.0, 2.0):
        for t in (2, 3, 4):
            print(f"kappa={kappa} [{name}] lin.alg exp={lam} t={t}: c_min={asym_c(kappa,t,lam):.4f}   ref={ref:.4f}")
print("\n== crude r-ring union bound: e + 2 log r >= ..., log r <= c, e<=c (extra=2 => factor 3) ==")
for kappa in (1,2):
    print(f"kappa={kappa}: c_min >= {asym_c(kappa,2,1.0,extra=2.0):.4f}  (analytic kappa=1: 18^-1/3={18**(-1/3):.4f}?, (32/9)^(1/3)/3={(32/9)**(1/3)/3:.4f})")

# finite-n exact optimisation with numerical Dickman rho
def dickman_table(umax=60, h=1e-3):
    # relative-accurate: u*rho(u) = int_{u-1}^{u} rho(t) dt (positive terms only)
    n = int(umax/h)+1; k = int(round(1/h))
    r = [1.0]*n; us = [i*h for i in range(n)]
    for i in range(k+1, n):
        # rho_i * u_i = I_{i-1} + h/2*(rho_{i-1}+rho_i) - h/2*(rho_{i-1-k}+rho_{i-k}) handled by direct sum window
        pass
    # running window integral via trapezoid with implicit solve
    I = sum(h*0.5*(r[j]+r[j+1]) for j in range(0, k))  # int_0^1 = 1 (approx)
    for i in range(k+1, n):
        # I_i = I_{i-1} + h/2(r_{i-1}+r_i) - h/2(r_{i-1-k}+r_{i-k});  r_i*u_i = I_i
        base = I + h*0.5*r[i-1] - h*0.5*(r[i-1-k]+r[i-k])
        r[i] = base/(us[i]-h*0.5)
        I = r[i]*us[i]
    return us, [log(max(x,1e-300)) for x in r]
H=1e-3
US, LR = dickman_table(8,H)
def _asym(u):
    L=log(u); LL=log(L)
    return -u*(L+LL-1+(LL-1)/L)
OFF = LR[-1]-_asym(US[-1])
def logrho(u):
    if u <= 1: return 0.0
    if u < US[-1]:
        i=int(u/H); f=u/H-i; return LR[i]*(1-f)+LR[i+1]*f
    return _asym(u)+OFF
def finite_opt(bits, kappa):
    n = bits*log(2); best=(1e18,None)
    scale = n**(1/3)*log(n)**(2/3)
    for d in range(1, 40):
        Sig = d+1
        for b in [x*scale for x in linspace(0.2, 1.5, 120)]:
            for e in [x*scale for x in linspace(0.3, 3.0, 150)]:
                S = (Sig-1)*e/2 + kappa*n/Sig
                # two sides: split S evenly-ish (product of rhos ~ rho of sum, take optimistic split)
                lp = 2*logrho(S/2/b)
                if e + lp >= b - log(b):  # E*rho >= pi(B) ~ B/ln B
                    c = max(e, 2*b)
                    if c < best[0]: best=(c,(d,e/scale,b/scale))
                    break
    return best[0]/scale, best[1]
print("\n== finite-n optimum (lin.alg B^2), c_eff = ln(cost)/(n^1/3 (ln n)^2/3) ==")
for bits in (256, 512, 1024, 2048, 4096, 8192):
    for kappa in (1,2):
        c,(d,e,b) = finite_opt(bits,kappa)
        print(f"{bits:6d} bits kappa={kappa}: c_eff={c:.3f} at d={d}  (logrho(10)={logrho(10):.3f}, logrho(30)={logrho(30):.2f})")
