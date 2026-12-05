"""Upper bound, robust version: eliminate g=ln V/L in closed form, search (C0,B0,B1,D).

Normalisation (see la_upper.py): c0=c*C0, b0=c*B0, b1=c*B1, g=c*G, delta=D/sqrt(c),
tau=c^{-3/2}, mu' = D*C0/2 + 1/D, Q = 1/(3*D*B0) + mu'/(3*B1).
Constraints, all linear in tau:
 (a) tau <= (G+C0-B0)/Q      relations >= pi(B_1)            (R >= b0)
 (b) tau <= (C0-B1)/Q        relations >= V*pi(B_i)          (R >= g+b1)
 (c) tau >= 3*D*B0*(G+C0-1)  stage-2 testing cost <= cost
 (d) B0 <= 1/omega  (e) G+B1 <= 1/omega  (f) G >= 0  (g) C0 <= 1    [LA charge U^omega]
Maximise tau; c = tau^{-2/3}.
"""
import math, random

TOL = 1e-11

def check(tau, G, p, omega):
    C0,B0,B1,D = p
    mu = D*C0/2.0 + 1.0/D
    Q  = 1.0/(3*D*B0) + mu/(3*B1)
    ok = (tau > 0 and G >= -TOL and G + B1 <= 1.0/omega + TOL
          and B0 <= 1.0/omega + TOL and C0 <= 1.0 + TOL
          and tau <= (G+C0-B0)/Q + TOL and tau <= (C0-B1)/Q + TOL
          and tau >= 3*D*B0*(G+C0-1.0) - TOL)
    return ok

def tau_of(p, omega):
    """max tau over G, in closed form, as the best of three candidate active sets."""
    C0,B0,B1,D = p
    if not (1e-9 < C0 <= 1.0) or B0 <= 1e-9 or B1 <= 1e-9 or D <= 1e-9: return -1.0
    if B0 > 1.0/omega + 1e-15 or B1 > 1.0/omega + 1e-15: return -1.0
    mu = D*C0/2.0 + 1.0/D
    Q  = 1.0/(3*D*B0) + mu/(3*B1)
    best = -1.0
    # cand 1: (b) binds; pick any admissible G
    t1 = (C0-B1)/Q
    if t1 > 0:
        glo = max(0.0, B0-B1)
        ghi = min(1.0/omega - B1, 1.0-C0 + t1/(3*D*B0))
        if glo <= ghi + TOL and check(t1, min(max(glo,0.0),max(ghi,0.0)), p, omega):
            best = max(best, t1)
    # cand 2: (a) binds with G at the LA cap
    G2 = 1.0/omega - B1
    if G2 >= 0:
        t2 = (G2+C0-B0)/Q
        if t2 > 0 and check(t2, G2, p, omega): best = max(best, t2)
    # cand 3: (a) and (c) bind together -> tau = 3*B1*(1-B0)/mu
    t3 = 3*B1*(1.0-B0)/mu
    if t3 > 0:
        G3 = 1.0-C0 + t3/(3*D*B0)
        if check(t3, G3, p, omega): best = max(best, t3)
    return best

def optimise(omega, seeds=(), restarts=400, seed=3):
    rng = random.Random(seed)
    starts = [list(s) for s in seeds]
    for _ in range(restarts):
        starts.append([rng.uniform(.5,1.0), rng.uniform(.05,1.0/omega),
                       rng.uniform(.05,min(1.0,1.0/omega)), rng.uniform(.5,4.0)])
    best = (-1.0, None)
    for p in starts:
        step=[.2,.2,.2,.8]; cur=tau_of(p,omega)
        for _it in range(6000):
            moved=False
            for i in range(4):
                for sg in (1,-1):
                    q=list(p); q[i]+=sg*step[i]
                    v=tau_of(q,omega)
                    if v>cur: cur,p,moved=v,q,True
            if not moved:
                step=[s*0.5 for s in step]
                if max(step)<1e-14: break
        if cur>best[0]: best=(cur,list(p))
    return best

c_star=(3125/486.0)**(1/3.); c_copp=((92+26*math.sqrt(13))/27.0)**(1/3.)
print(f"ref  c_* = (3125/486)^(1/3)         = {c_star:.9f}")
print(f"ref  c_C = ((92+26*sqrt13)/27)^(1/3)= {c_copp:.9f}\n")
# exact D2 omega-free optimum, in normalised coords
seed_d2 = (1.0, 0.6, 0.48, math.sqrt(10/3.))
print("sanity: exact round-2 D2 point (C0,B0,B1,D)=(1, 3/5, 12/25, sqrt(10/3)):")
print(f"  tau={tau_of(list(seed_d2),1.0):.12f} -> c={tau_of(list(seed_d2),1.0)**(-2/3.):.9f}")

def branch_seed(w):
    a,b,cc=3*w,4-w,-2.0
    psi=(-b+math.sqrt(b*b-4*a*cc))/(2*a)
    c=((2/9.)*(w*psi+1)/(psi**2*(1-psi)**2))**(1/3.)
    return (1.0, 1.0/w, psi, math.sqrt(2*(w*psi+1)/c)*math.sqrt(c))

print("\n omega   c_UB(omega)    C0      B0=b0/c   B1=b1/c   G=g/c    D")
res=[]
for omega in [1.0,1.1,1.2,1.3,1.4,1.5,1.6,5/3.,1.7,1.72,1.75,1.78,1.8,1.85,1.9,1.95,2.0]:
    tau,p = optimise(omega, seeds=[seed_d2, branch_seed(omega)])
    c = tau**(-2/3.)
    C0,B0,B1,D = p
    mu=D*C0/2+1/D; Q=1/(3*D*B0)+mu/(3*B1)
    G = max(0.0, min(1.0/omega-B1, 1.0-C0+tau/(3*D*B0)))
    if (C0-B1)/Q > tau + 1e-9: G = 1.0/omega - B1
    print(f"{omega:6.4f}  {c:.9f}  {C0:.5f}  {B0:.6f}  {B1:.6f}  {G:.6f}  {D:.5f}")
    res.append((omega,c))
print(f"\nc_UB(1.0) - c_*    = {res[0][1]-c_star:+.3e}")
print(f"c_UB(2.0) - c_Copp = {res[-1][1]-c_copp:+.3e}")
print("c_UB constant on [1,5/3]? max dev =",
      max(abs(c-c_star) for w,c in res if w<=5/3.+1e-12))
