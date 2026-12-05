"""Parameter optimisation for the GRH-simplified rigorous L_N[1/3,c] factoring bound.

Units: exponents of L_N[1/3,.] i.e. coefficients of Lam13 = (ln N)^(1/3)(lnln N)^(2/3);
L[2/3,.] quantities carry coefficients of Lam23; Upsilon = Lam23/Lam13.

Parameters
  beta   : ln B   = beta*Lam13                 (factor base)
  rho0   : r0 = rho0*Upsilon, ln Q0 = Lam23/(2 rho0)
  delta  : d = delta*Upsilon                   (degree of f_1,f_2)
  g      : ln G = g*Lam23                      (base-pair scale)
  mu     : ln M = mu*Lam23                     (leading-coefficient / Laplace box scale)
  lam    : ladder ratio, Y_j = Q0^(lam^j), child cap two rungs down
  w      : smooth-density model factor. w=2 : rigorous dyadic convolution weight
           (|d| = 2c/3 where u = c*Upsilon).  w=1 : true Dickman (NOT provable here).
  slack  : multiplicative lemma-level inefficiency on every density exponent
           (1.0 = clean model; ~1.6 reproduces the paper's own explicit constants)
"""
import math, itertools, json, sys

TWO = 2.0 ** (-1.0 / 3.0)          # 0.7937005  cofactor contraction (x1,y1 ~ sqrt(N))
INV = 1.0 / (1.0 - TWO)            # 4.847322   recursion multiplier

def densities(beta, rho0, delta, g, mu, lam, w, slack):
    """Return (D0, Dmid, Dbot, a_z, kappa) -- node cost exponents per descent level."""
    a_z = g - 1.0 / (4.0 * rho0)           # ln z = a_z * Lam23 at level 0
    if a_z <= 0:
        return None
    f = slack * w / 3.0                    # |d| = f * c  for u = c*Upsilon
    c_rat0 = a_z / beta                    # u_rat0 = c_rat0 * Upsilon
    c_alg  = delta / (2.0 * lam * lam)     # u_alg  = c_alg  * Upsilon  (every algebraic level)
    D0   = f * c_rat0 + f * c_alg          # level 0: rational + one algebraic side
    Dmid = 2.0 * f * c_alg                 # depth>=1: two algebraic sides
    # bottom of ladder (q ~ B, cap = B): ln|f| = (mu + delta*(beta/2+eta))*Lam23, eta=Dmax/2
    # Dbot = 2*f*(mu + delta*(beta/2 + Dbot/2))/beta  ->  solve
    den = 1.0 - f * delta / beta
    if den <= 0:
        return None
    Dbot = 2.0 * f * (mu + delta * beta / 2.0) / beta / den
    kappa = delta / (4.0 * rho0)           # descent cofactors have size <= N^kappa
    return D0, Dmid, Dbot, a_z, kappa

def cost(beta, rho0, delta, lam, w, slack, gauss=True):
    g = 1.0 / delta                        # minimal: G^d > N
    mu = max(g, 1.0 / delta)               # minimal: W^(d+1) > N and box contains the coset
    if rho0 < 0.75 / g:                    # AP modulus <= sqrt(target): E_q <= z^(1/2)
        return None
    r = densities(beta, rho0, delta, g, mu, lam, w, slack)
    if r is None:
        return None
    D0, Dmid, Dbot, a_z, kappa = r
    Dmax = max(D0, Dmid, Dbot)
    if kappa >= 1.0:
        return None
    A1 = beta + 2.0 * rho0                 # Mcap exponent  (relations + smooth-ratio accept)
    A2 = A1 + Dmax                         # + per-node descent retries
    R1 = A1 * INV                                     # Mcap x Factor(x1,y1), x1 ~ sqrt(N)
    R2 = A2 / (1.0 - kappa ** (1.0 / 3.0))            # Mcap x retries x Factor(<= N^kappa)
    R3 = (3.0 if gauss else 2.0) * beta               # linear algebra
    C = max(R1, R2, R3)
    return dict(C=C, R1=R1, R2=R2, R3=R3, beta=beta, rho0=rho0, delta=delta, lam=lam,
               g=g, mu=mu, a_z=a_z, kappa=kappa, D0=D0, Dmid=Dmid, Dbot=Dbot,
               Dmax=Dmax, eta=Dmax / 2.0, A1=A1, A2=A2)

def search(w, slack, lam, gauss=True, verbose=False):
    best = None
    # coarse then successively refined local grid search
    ranges = [(0.05, 20.0, 60), (0.02, 6.0, 60), (0.2, 3.0, 40)]  # beta, rho0, delta
    b_lo, b_hi = 0.05, 20.0
    r_lo, r_hi = 0.02, 8.0
    d_lo, d_hi = 0.05, 4.0
    for it in range(9):
        nb = nr = nd = 26
        for i in range(nb):
            beta = b_lo + (b_hi - b_lo) * i / (nb - 1)
            for j in range(nr):
                rho0 = r_lo + (r_hi - r_lo) * j / (nr - 1)
                for k in range(nd):
                    delta = d_lo + (d_hi - d_lo) * k / (nd - 1)
                    res = cost(beta, rho0, delta, lam, w, slack, gauss)
                    if res and (best is None or res['C'] < best['C']):
                        best = res
        if best is None:
            return None
        sb = (b_hi - b_lo) / 6.0; sr = (r_hi - r_lo) / 6.0; sd = (d_hi - d_lo) / 6.0
        b_lo, b_hi = max(1e-3, best['beta'] - sb), best['beta'] + sb
        r_lo, r_hi = max(1e-3, best['rho0'] - sr), best['rho0'] + sr
        d_lo, d_hi = max(1e-3, best['delta'] - sd), best['delta'] + sd
    return best

if __name__ == '__main__':
    print("=== calibration: paper's own parameters in this model ===")
    pap = cost(18.0, 1.5, 0.5, 0.75, 2.0, 1.0)
    # paper fixes g=3, mu=8 explicitly; recompute with those
    r = densities(18.0, 1.5, 0.5, 3.0, 8.0, 0.75, 2.0, 1.0)
    D0, Dmid, Dbot, a_z, kap = r
    Dmax = max(D0, Dmid, Dbot)
    A1 = 18 + 3.0; A2 = A1 + Dmax
    print(f"  paper params (beta=18,rho0=1.5,delta=.5,g=3,mu=8,lam=3/4):")
    print(f"    a_z={a_z:.4f} D0={D0:.4f} Dmid={Dmid:.4f} Dbot={Dbot:.4f} kappa={kap:.4f}")
    print(f"    R1={A1*INV:.2f}  R2={A2/(1-kap**(1/3)):.2f}  R3={3*18:.2f}")
    print(f"    => C={max(A1*INV, A2/(1-kap**(1/3)), 54.0):.2f}   (paper proves 105)")
    print()
    for lam in (0.75, 0.9, 0.97, 0.995):
        for w, tag in ((2.0, 'rigorous dyadic weight'), (1.0, 'full Dickman (not provable)')):
            for slack, stag in ((1.0, 'clean'), (1.6, 'paper-level slack')):
                b = search(w, slack, lam)
                if b is None:
                    print(f"lam={lam} w={w} slack={slack}: infeasible"); continue
                print(f"lam={lam:5.3f} w={w:.0f} ({tag:28s}) slack={slack:.1f} ({stag:17s}): "
                      f"C={b['C']:7.3f}  beta={b['beta']:.4f} rho0={b['rho0']:.4f} "
                      f"delta={b['delta']:.4f} kappa={b['kappa']:.4f} Dmax={b['Dmax']:.4f} "
                      f"R1={b['R1']:.3f} R2={b['R2']:.3f} R3={b['R3']:.3f}")
    print()
    print("=== detail at lam->1, w=2, clean ===")
    b = search(2.0, 1.0, 0.995)
    print(json.dumps(b, indent=2, sort_keys=True))
