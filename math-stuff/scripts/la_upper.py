"""SUPERSEDED by la_upper2.py: this 5-variable search stalls on the knife edge where the
stage-2-cost and relation constraints bind simultaneously, overstating c_UB by ~1e-3 for
omega <= 5/3. Kept for the record; la_upper2.py eliminates g in closed form and converges."""
"""Upper bound: the round-2 (D2) construction with linear algebra charged as U^omega.

Exponents in units of L = n^{1/3}(ln n)^{2/3};  t=2, s=1.
 c0 = ln|B*|/L (ln A = c0 L/2),  delta: d ~ delta (n/ln n)^{1/3},
 b0 = ln B_1/L (linear side),  b1 = ln B_i/L (V algebraic sides),  g = ln V/L >= 0.
 P1 = 1/(3 delta b0);  mu = delta c0/2 + 1/delta;  P2 = mu/(3 b1)
 cost exp = max(c0, g+c0-P1, omega*U),  U = max(b0, g+b1),
 relations exp R = g+c0-P1-P2,  success iff R > U.

Normalise b0=c*B0, b1=c*B1, c0=c*C0, g=c*G, delta=D/sqrt(c), tau=c^{-3/2}.
Then  P1/c = tau/(3 D B0),  P2/c = tau (D C0/2 + 1/D)/(3 B1), and with
 Q = 1/(3 D B0) + (D C0/2 + 1/D)/(3 B1):
   R>=b0  <=> tau*Q <= G+C0-B0      R>=g+b1 <=> tau*Q <= C0-B1
   stage2 <= c <=> tau >= 3 D B0 (G+C0-1)
   C0<=1,  B0<=1/omega,  G+B1<=1/omega,  G>=0.
Minimising c == maximising tau.  tau_max = min(G+C0-B0, C0-B1)/Q.
"""
import math, random

def tau_of(p, omega):
    C0, B0, B1, G, D = p
    if not (1e-9 < C0 <= 1.0): return -1.0
    if not (1e-9 < B0 <= 1.0/omega + 1e-15): return -1.0
    if B1 <= 1e-9 or D <= 1e-9 or G < 0: return -1.0
    if G + B1 > 1.0/omega + 1e-15: return -1.0
    Q = 1.0/(3*D*B0) + (D*C0/2.0 + 1.0/D)/(3*B1)
    num = min(G + C0 - B0, C0 - B1)
    if num <= 0: return -1.0
    tau = num/Q
    if tau < 3*D*B0*(G + C0 - 1.0) - 1e-15: return -1.0   # stage-2 cost constraint
    return tau

def optimise(omega, seed=11, restarts=600):
    rng = random.Random(seed)
    best = (-1.0, None)
    for _ in range(restarts):
        p = [rng.uniform(.4,1.0), rng.uniform(.05,1.0/omega), rng.uniform(.05,1.0/omega),
             rng.uniform(0,.4/omega), rng.uniform(.3,4.0)]
        step = [.25,.25,.25,.25,1.0]
        cur = tau_of(p, omega)
        for _it in range(4000):
            improved = False
            for i in range(5):
                for sg in (1,-1):
                    q = list(p); q[i] += sg*step[i]
                    v = tau_of(q, omega)
                    if v > cur: cur, p, improved = v, q, True
            if not improved:
                step = [s*0.5 for s in step]
                if max(step) < 1e-13: break
        if cur > best[0]: best = (cur, list(p))
    return best

c_star = (3125/486.0)**(1/3.0)
c_copp = ((92+26*math.sqrt(13))/27.0)**(1/3.0)
print(f"ref  c_* = (3125/486)^(1/3)        = {c_star:.9f}   (round-2 D2, omega-free)")
print(f"ref  c_C = ((92+26sqrt13)/27)^(1/3)= {c_copp:.9f}\n")
print(" omega   c_UB(omega)    c0/c     delta*sqrt(c)  b0/c     b1/c     g/c     active")
res=[]
for omega in [1.0,1.2,1.4,1.5,1.6,5/3.,1.7,1.75,1.8,1.85,1.9,1.95,2.0]:
    tau,p = optimise(omega)
    c = tau**(-2/3.)
    C0,B0,B1,G,D = p
    Q = 1.0/(3*D*B0) + (D*C0/2.0+1.0/D)/(3*B1)
    act=[]
    if C0>1-1e-6: act.append("c0=c")
    if abs(tau - 3*D*B0*(G+C0-1))<1e-7: act.append("stage2=c")
    if B0>1/omega-1e-6: act.append("b0=c/w")
    if G+B1>1/omega-1e-6: act.append("g+b1=c/w")
    if abs(tau*Q-(G+C0-B0))<1e-7: act.append("R=b0")
    if abs(tau*Q-(C0-B1))<1e-7: act.append("R=g+b1")
    print(f"{omega:6.4f}  {c:.9f}  {C0:.6f}  {D:.6f}      {B0:.6f} {B1:.6f} {G:.6f}  {','.join(act)}")
    res.append((omega,c))
print(f"\nc_UB(1.0) - c_*    = {res[0][1]-c_star:+.3e}")
print(f"c_UB(2.0) - c_Copp = {res[-1][1]-c_copp:+.3e}")

# candidate closed form on the LA-binding branch:
# b0=c/w, g+b1=c/w, R=g+b1, delta optimal  =>  c^3=(2/9)(w*psi+1)/(psi^2(1-psi)^2),
# psi=b1/c root of 3*w*psi^2+(4-w)*psi-2=0; feasible only if g=(1/w-psi)c <= P1.
def branch(w):
    a,b,cc = 3*w, 4-w, -2.0
    psi = (-b+math.sqrt(b*b-4*a*cc))/(2*a)
    c = ((2/9.0)*(w*psi+1)/(psi**2*(1-psi)**2))**(1/3.)
    delta = math.sqrt(2*(w*psi+1)/c); P1 = w/(3*delta*c); g = (1.0/w-psi)*c
    return c,psi,g,P1
print("\nLA-binding branch (ignoring the stage-2-cost constraint g<=P1):")
print(" omega    c_branch      psi        g         P1      g<=P1?")
for w in [1.0,1.5,5/3.,1.75,1.8,1.9,1.95,2.0]:
    c,psi,g,P1 = branch(w)
    print(f"{w:6.4f}  {c:.9f}  {psi:.6f}  {g:.6f}  {P1:.6f}   {g<=P1}")
psi2=(math.sqrt(13)-1)/6
print(f"\nomega=2: psi=(sqrt13-1)/6 = {psi2:.9f}; theta=1/2-psi = {0.5-psi2:.9f}; (4-sqrt13)/6 = {(4-math.sqrt(13))/6:.9f}")
print(f"omega=2: (2/9)(2psi+1)/(psi^2(1-psi)^2) = {(2/9.0)*(2*psi2+1)/(psi2**2*(1-psi2)**2):.12f}")
print(f"         (92+26sqrt13)/27               = {(92+26*math.sqrt(13))/27:.12f}")
print("\nomega=1 exact D2 optimum: c0=c, b0=3c/5, b1=12c/25, g=3c/25, z=2c/5, delta=sqrt(10/(3c))")
print(f"  b0/c=0.6, (g+b1)/c={(3/25+12/25):.4f} -> both = 3/5, so b0<=c/w and g+b1<=c/w hold iff w<=5/3={5/3.:.6f}")
