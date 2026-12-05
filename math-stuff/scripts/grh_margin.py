"""Sensitivity of the route-A constant to a box margin m0 (survivors per node = L[1/3,m0],
i.e. 2*eta = Dmax + m0 instead of 2*eta = Dmax).  Needed because Lemma 4.3's slope-bin /
second-moment conditions require MANY survivors at level 0, not one; the paper takes
2*eta = 4 against D_0 = 0.40 (so m0 ~ 3.6, its |R_q0| >= L[1/3,3.80])."""
import math, json
TWO = 2.0 ** (-1.0/3.0); INV = 1.0/(1.0-TWO)

def model(beta, rho0, delta, w, slack, sW, m0, lam=0.75):
    g = 1.0/delta; mu = 1.0/delta + sW
    if rho0 < 1.25/g: return None
    a_z = g - 1.0/(4.0*rho0)
    if a_z <= 0: return None
    f = slack*w/3.0
    c_alg = delta/(2.0*lam*lam)
    D0 = f*(a_z/beta) + f*c_alg
    Dmid = 2.0*f*c_alg
    # eta = (Dmax + m0)/2 ; Dbot = 2f(mu + delta*(beta/2 + eta))/beta ; assume Dbot = Dmax
    den = 1.0 - f*delta/beta
    if den <= 0: return None
    Dbot = (2.0*f*(mu + delta*beta/2.0 + delta*m0/2.0)/beta)/den
    Dmax = max(D0, Dmid, Dbot)
    if Dmax > Dbot + 1e-12:              # D0 or Dmid is the max: recompute eta from it
        eta = (Dmax + m0)/2.0
        Dbot = 2.0*f*(mu + delta*(beta/2.0 + eta))/beta
        Dmax = max(D0, Dmid, Dbot)
    kappa = delta/(4.0*rho0)
    if kappa >= 1.0: return None
    A1 = beta + 2.0*rho0; A2 = A1 + Dmax
    R1 = A1*INV; R2 = A2/(1.0-kappa**(1.0/3.0)); R3 = 3.0*beta
    return dict(C=max(R1,R2,R3), R1=R1, R2=R2, R3=R3, beta=beta, rho0=rho0, delta=delta,
                mu=mu, kappa=kappa, Dmax=Dmax, eta=(Dmax+m0)/2.0, m0=m0)

def search(w, slack, sW, m0):
    best=None; b=(0.02,30.0); r=(0.01,10.0); d=(0.02,5.0)
    for _ in range(11):
        n=28
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    res=model(b[0]+(b[1]-b[0])*i/(n-1), r[0]+(r[1]-r[0])*j/(n-1),
                              d[0]+(d[1]-d[0])*k/(n-1), w, slack, sW, m0)
                    if res and (best is None or res['C']<best['C']): best=res
        if best is None: return None
        sb=(b[1]-b[0])/7; sr=(r[1]-r[0])/7; sd=(d[1]-d[0])/7
        b=(max(1e-4,best['beta']-sb), best['beta']+sb)
        r=(max(1e-4,best['rho0']-sr), best['rho0']+sr)
        d=(max(1e-4,best['delta']-sd), best['delta']+sd)
    return best

print("route A, w=2, slack=1.6, sW=4.9 (the claimed row):  box margin sensitivity")
for m0 in (0.0, 0.2, 0.5, 1.0, 2.0, 4.0, 8.0):
    bb = search(2.0, 1.6, 4.9, m0)
    print(f"  m0={m0:4.1f}: C={bb['C']:7.3f}  beta={bb['beta']:6.4f} rho0={bb['rho0']:6.4f} "
          f"delta={bb['delta']:6.4f} Dmax={bb['Dmax']:7.4f} eta={bb['eta']:7.4f} "
          f"kappa={bb['kappa']:6.4f}")
print()
print("route A, w=2, slack=1.0, sW=0.0 (optimised-constants row):")
for m0 in (0.0, 0.5, 1.0, 2.0, 4.0):
    bb = search(2.0, 1.0, 0.0, m0)
    print(f"  m0={m0:4.1f}: C={bb['C']:7.3f}  beta={bb['beta']:6.4f} rho0={bb['rho0']:6.4f} "
          f"delta={bb['delta']:6.4f} Dmax={bb['Dmax']:7.4f}")
print()
print("absolute floor row, w=1, slack=1.0, sW=0.0:")
for m0 in (0.0, 1.0, 4.0):
    bb = search(1.0, 1.0, 0.0, m0)
    print(f"  m0={m0:4.1f}: C={bb['C']:7.3f}  beta={bb['beta']:6.4f} delta={bb['delta']:6.4f}")
