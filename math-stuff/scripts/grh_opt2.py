"""GRH-simplified rigorous L_N[1/3,c] factoring: parameter optimisation, v2.

Validation 1 (heuristic GNFS):  min 2*beta s.t. 2*beta = beta + (w/3)(2/delta+delta*beta)/beta
                                gives beta^3 = 8w^2/9, c = (64 w^2/9)^(1/3).
                                w=1 -> 1.92300 = (64/9)^(1/3)   [textbook GNFS]
                                w=2 -> 3.05    = (256/9)^(1/3)  [rigorous dyadic weight]
Validation 2 (the paper): plugging its own parameters into the cost skeleton gives 101.8
                                vs its proved 105.  (see grh_opt.py)
"""
import math, json

TWO = 2.0 ** (-1.0 / 3.0)
INV = 1.0 / (1.0 - TWO)      # 4.8473 : recursion multiplier for sqrt(N) cofactors

# ---------- validation 1 : GNFS ----------
def gnfs(w):
    beta = (8.0 * w * w / 9.0) ** (1.0 / 3.0)
    return 2.0 * beta, beta

# ---------- the architecture ----------
def model(beta, rho0, delta, w, slack, sW, lam=0.75, route='recursion'):
    g  = 1.0 / delta                 # ln G = g*Lam23 ; minimal for G^d > N
    mu = 1.0 / delta + sW            # ln M = mu*Lam23 ; floor 1/delta (NFS norm floor)
    if rho0 < 1.25 / g:      # AP modulus m <= X^(1/4) (safe GRH range, see report)
        return None
    a_z = g - 1.0 / (4.0 * rho0)     # ln z = a_z*Lam23
    if a_z <= 0:
        return None
    f = slack * w / 3.0              # |density exponent| = f*c  where u = c*Upsilon
    c_alg = delta / (2.0 * lam * lam)
    D0   = f * (a_z / beta) + f * c_alg
    Dmid = 2.0 * f * c_alg
    den  = 1.0 - f * delta / beta    # bottom rung: eta = Dmax/2 feeds back into |f|
    if den <= 0:
        return None
    Dbot = 2.0 * f * (mu + delta * beta / 2.0) / beta / den
    Dmax = max(D0, Dmid, Dbot)
    kappa = delta / (4.0 * rho0)     # descent cofactors <= N^kappa
    if kappa >= 1.0:
        return None
    A1 = beta + 2.0 * rho0           # ln Mcap : Rtot=L[1/3,beta] x accept^-1=L[1/3,2*rho0]
    A2 = A1 + Dmax                   # + per-node retries
    R3 = 3.0 * beta                  # dense Gaussian elimination on Rtot x Rtot
    if route == 'recursion':
        R1 = A1 * INV
        R2 = A2 / (1.0 - kappa ** (1.0 / 3.0))
    else:                            # 'hst' : rigorous smoothness test, no recursion
        # L_y[1/2,sqrt(2)] with ln y = Y*Lam23  ->  L_N[1/3, 2*sqrt(Y/3)]
        sQ0 = 2.0 * math.sqrt(1.0 / (6.0 * rho0))            # y = Q0  (factor x1,y1)
        sY2 = 2.0 * math.sqrt(lam * lam / (6.0 * rho0))      # y = Y_2 (descent tests)
        R1 = A1 + sQ0
        R2 = A2 + sY2
    C = max(R1, R2, R3)
    return dict(C=C, R1=R1, R2=R2, R3=R3, beta=beta, rho0=rho0, delta=delta, g=g, mu=mu,
                a_z=a_z, kappa=kappa, D0=D0, Dmid=Dmid, Dbot=Dbot, Dmax=Dmax,
                eta=Dmax/2.0, A1=A1, A2=A2, w=w, slack=slack, sW=sW, route=route)

def search(w, slack, sW, route='recursion', lam=0.75):
    best = None
    b_lo, b_hi, r_lo, r_hi, d_lo, d_hi = 0.02, 30.0, 0.01, 10.0, 0.02, 5.0
    for _ in range(11):
        n = 28
        for i in range(n):
            beta = b_lo + (b_hi-b_lo)*i/(n-1)
            for j in range(n):
                rho0 = r_lo + (r_hi-r_lo)*j/(n-1)
                for k in range(n):
                    delta = d_lo + (d_hi-d_lo)*k/(n-1)
                    res = model(beta, rho0, delta, w, slack, sW, lam, route)
                    if res and (best is None or res['C'] < best['C']):
                        best = res
        if best is None: return None
        sb, sr, sd = (b_hi-b_lo)/7, (r_hi-r_lo)/7, (d_hi-d_lo)/7
        b_lo, b_hi = max(1e-4, best['beta']-sb), best['beta']+sb
        r_lo, r_hi = max(1e-4, best['rho0']-sr), best['rho0']+sr
        d_lo, d_hi = max(1e-4, best['delta']-sd), best['delta']+sd
    return best

if __name__ == '__main__':
    print("== validation 1: GNFS-shape optimum (no recursion, no special-q descent) ==")
    for w in (1.0, 2.0):
        c, b = gnfs(w)
        print(f"   w={w:.0f}:  c = 2*beta = {c:.5f}   beta = {b:.5f}"
              f"   [(64w^2/9)^(1/3) = {(64*w*w/9)**(1/3):.5f}]")
    print()
    print("== route A: paper architecture (recursive cofactor factoring) ==")
    print("   sW = ln(M/G)/Lam23 slack of the random-polynomial ensemble (paper: 4.9)")
    for route in ('recursion', 'hst'):
        print(f"\n   -- route {'A (recursion)' if route=='recursion' else 'B (rigorous smoothness test)'} --")
        for w in (2.0, 1.0):
            for slack in (1.0, 1.6):
                for sW in (0.0, 1.0, 2.0, 4.9):
                    b = search(w, slack, sW, route)
                    if b is None:
                        print(f"     w={w:.0f} slack={slack:.1f} sW={sW:.1f}: infeasible"); continue
                    print(f"     w={w:.0f} slack={slack:.1f} sW={sW:.1f}: C={b['C']:8.3f}  "
                          f"beta={b['beta']:7.4f} rho0={b['rho0']:6.4f} delta={b['delta']:6.4f} "
                          f"mu={b['mu']:6.3f} kappa={b['kappa']:6.4f} Dmax={b['Dmax']:7.4f} "
                          f"| R1={b['R1']:7.3f} R2={b['R2']:7.3f} R3={b['R3']:6.3f}")
    print("\n== headline cases, full detail ==")
    for tag, args in (("A/conservative (w=2, slack=1.6, sW=4.9)", (2.0,1.6,4.9,'recursion')),
                      ("A/clean      (w=2, slack=1.0, sW=0)",    (2.0,1.0,0.0,'recursion')),
                      ("B/clean      (w=2, slack=1.0, sW=0)",    (2.0,1.0,0.0,'hst'))):
        b = search(*args)
        print(f"\n--- {tag} ---")
        print(json.dumps(b, indent=2, sort_keys=True))
