"""E1: Is the t>Sigma forced-divisor artefact self-consistent in size, for all t and all (d1,d2)?

Model M_r^Q:  L <= Z^t of index D = e^ell, Q_i | N_i(a) for all a in L,
cofactors gamma_i(a) = N_i(a)/Q_i must be B_i-smooth.
Adversary wants Q_i as large as possible = the Minkowski-minimum norm on L:
    q_i := ln Q_i = d_i*(ell/t) + (t-1)*h_i        (*)
(root-congruence lattices are squarefree/one-condition-per-prime, so ell = q_1 + q_2, kappa = 1).
Solving (*) with ell = q_1+q_2 gives ell = t(t-1)H/(t-Sigma), H = h_1+h_2. Positive iff t > Sigma.
Then points of L in a box of radius mu*D^{1/t} number ~ mu^t = E, and their cofactors are ~ mu^{d_i}.
"""
import math

def report(nbits, t, d1, d2, e_nats=None, beta=None):
    n = nbits*math.log(2); S = d1+d2
    H = max(0.0, n/S - math.log(S))          # Lemma 2 minimum (best for the adversary)
    h1 = H*d1/S; h2 = H - h1
    if t <= S: return dict(t=t,d=(d1,d2),feasible=False,reason="t<=Sigma: ell would be <=0 (Prop 5 covers it)")
    ell = t*(t-1)*H/(t-S)
    q1 = d1*ell/t + (t-1)*h1; q2 = d2*ell/t + (t-1)*h2
    # poly-cost choice: E = n^3, B = n^3
    e = e_nats if e_nats is not None else 3*math.log(nbits*math.log(2))
    beta = beta if beta is not None else e
    lnA = (e+ell)/t
    mu = e/t                                  # ln mu
    lng1, lng2 = d1*mu, d2*mu                 # ln cofactors
    u1, u2 = lng1/beta, lng2/beta
    etaA = math.sqrt(lnA)                     # Prop 1's slack in (N1_r)
    thm1_residual = S*(e/t - etaA - math.log(t))   # Theorem 1 lower bound on Shat_1+Shat_2
    return dict(t=t,d=(d1,d2),feasible=True,n=n,H=H,ell=ell,kappa_check=(q1+q2)/ell,
                q1=q1,q2=q2,lnA=lnA,lnA_over_n=lnA/n,e=e,beta=beta,
                ln_cof=(lng1,lng2),u=(u1,u2),rho_free=(u1<=1 and u2<=1),
                etaA=etaA, thm1_residual=thm1_residual,
                barrier_needs_u=(e/beta))

print("E1  artefact parameter consistency (N = 1024 bits unless stated)\n")
hdr = f"{'t':>3} {'(d1,d2)':>8} {'ell/n':>8} {'q1/n':>7} {'q2/n':>7} {'lnA/n':>7} {'ln g1':>7} {'ln g2':>7} {'u1':>6} {'u2':>6} {'free?':>6} {'Thm1 resid':>11}"
for nb in (1024, 4096, 65536):
    print(f"--- N = {nb} bits ---"); print(hdr)
    for t in (3,4,5,6,8,12):
        for (d1,d2) in ((1,1),(1,2),(2,2),(1,5),(3,4)):
            r = report(nb,t,d1,d2)
            if not r['feasible']:
                print(f"{t:>3} {str((d1,d2)):>8}   -- {r['reason']}"); continue
            n=r['n']
            print(f"{t:>3} {str((d1,d2)):>8} {r['ell']/n:8.3f} {r['q1']/n:7.3f} {r['q2']/n:7.3f} "
                  f"{r['lnA_over_n']:7.3f} {r['ln_cof'][0]:7.2f} {r['ln_cof'][1]:7.2f} "
                  f"{r['u'][0]:6.3f} {r['u'][1]:6.3f} {str(r['rho_free']):>6} {r['thm1_residual']:11.1f}")
    print()

print("""Reading:
 * kappa_check == 1 for every row (consistency of ell = q1+q2).
 * ln A / n is O(1): the sieved coefficients are N^{O(1)} -- no size obstruction.
 * u_i = ln(cofactor)/beta <= 1 in every row => rho(u_i) = 1: the cofactors are smooth for FREE,
   so (N2_r) imposes nothing and Lemma 5's chain gives only e > ln pi(B).  Cost stays poly(n).
 * "Thm1 resid" = Sigma*(e/t - eta_A - ln t), the unconditional lower bound on Shat_1+Shat_{i*}
   from Theorem 1 (Minkowski I on L).  It is NEGATIVE everywhere, i.e. Theorem 1 forbids an
   *unbounded* gain but does not forbid THIS artefact: the residual is below the model's own
   (N1_r) slack eta_A = sqrt(ln A).
""")
