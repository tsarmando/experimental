"""Identify the three active-set regimes of c_UB(omega) and the two breakpoints."""
import math

# --- Regime A (omega <= 5/3): the omega-free D2 optimum, unchanged.
cA = (3125/486.0)**(1/3.)

# --- Regime C (omega >= omega_1): LA caps both b0=c/omega and g+b1=c/omega;
#     stage-2 cost slack; delta optimal.  c^3 = (2/9)(w*psi+1)/(psi^2(1-psi)^2),
#     psi = b1/c the positive root of 3*w*psi^2 + (4-w)*psi - 2 = 0.
def regC(w):
    a,b,cc = 3*w, 4-w, -2.0
    psi = (-b+math.sqrt(b*b-4*a*cc))/(2*a)
    c = ((2/9.)*(w*psi+1)/(psi**2*(1-psi)**2))**(1/3.)
    delta = math.sqrt(2*(w*psi+1)/c)
    P1 = w/(3*delta*c); g = (1.0/w - psi)*c
    return c, psi, g, P1, g - P1          # feasible iff g-P1 <= 0

# --- Regime B (5/3 <= omega <= omega_1): b0 = c/omega, g+b1 = c/omega,
#     stage-2 cost tight (g = P1), relations = unknowns; optimise delta.
#     normalised: tau = (k/w)/(1 + k*w/(3D)),  k = 3(1-1/w)/(D/2+1/D)
def regB(w):
    best=(-1,None)
    lo,hi=0.2,8.0
    for _ in range(200):
        D1=lo+(hi-lo)/3; D2=hi-(hi-lo)/3
        def t(D):
            k=3*(1-1.0/w)/(D/2.0+1.0/D)
            return (k/w)/(1+k*w/(3*D))
        if t(D1)<t(D2): lo=D1
        else: hi=D2
    D=(lo+hi)/2
    k=3*(1-1.0/w)/(D/2.0+1.0/D); tau=(k/w)/(1+k*w/(3*D))
    c=tau**(-2/3.); G=tau*w/(3*D); B1=1.0/w-G
    return c, D, G, B1, tau

print(f"Regime A value  (3125/486)^(1/3) = {cA:.9f}   valid for omega <= 5/3 = {5/3.:.6f}")
print("  (A's optimum has b0 = g+b1 = 3c/5, so b0 <= c/omega  <=>  omega <= 5/3)\n")
print(" omega    regB c        regC c      regC g-P1   -> c_UB(omega) = max/active")
for w in [5/3.,1.68,1.70,1.72,1.74,1.76,1.775,1.78,1.785,1.79,1.80,1.85,1.90,1.95,2.00]:
    cB = regB(w)[0]; cC,psi,g,P1,slack = regC(w)
    pick = "C (stage-2 slack)" if slack<=0 else "B (stage-2 tight)"
    val = cC if slack<=0 else cB
    print(f"{w:6.4f}  {cB:.9f}  {cC:.9f}  {slack:+.6f}   {val:.9f}  {pick}")

# breakpoint omega_1 where regime C becomes feasible (g = P1)
lo,hi=1.70,1.85
for _ in range(200):
    mid=(lo+hi)/2
    if regC(mid)[4] > 0: lo=mid
    else: hi=mid
w1=(lo+hi)/2
print(f"\nbreakpoint omega_1 (regC's g = P1): omega_1 = {w1:.9f}")
print(f"  c_UB(omega_1) = {regC(w1)[0]:.9f} ; regB there = {regB(w1)[0]:.9f}  (diff {regC(w1)[0]-regB(w1)[0]:+.2e})")
print(f"\nc_UB continuity at 5/3: regA={cA:.9f}  regB(5/3)={regB(5/3.)[0]:.9f}  diff={regB(5/3.)[0]-cA:+.2e}")
print(f"\nc_UB(2) = {regC(2.0)[0]:.12f}   ((92+26sqrt13)/27)^(1/3) = {((92+26*math.sqrt(13))/27)**(1/3.):.12f}")
print(f"omega=2 exact params: psi=b1/c=(sqrt13-1)/6={(math.sqrt(13)-1)/6:.9f}, g/c=(4-sqrt13)/6={(4-math.sqrt(13))/6:.9f}, b0/c=1/2")
print(f"\nmonotone increasing on [5/3,2]? ", end="")
vals=[]
for i in range(201):
    w=5/3.+(2-5/3.)*i/200
    cB=regB(w)[0]; cC,_,_,_,s=regC(w)
    vals.append(cB if s>0 else cC)
print(all(vals[i+1] >= vals[i]-1e-12 for i in range(len(vals)-1)), " range:", f"{vals[0]:.9f} -> {vals[-1]:.9f}")
