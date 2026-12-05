"""Final summary table: lower bound (Thm LA-1) vs construction (Thm LA-2b) per omega.
This is the corrected version that produced out/la_table.log (an earlier draft omitted
regime C's feasibility test g <= P1 and so understated c_UB on [5/3, omega_1])."""
import math
def regC(w):
    a,b,cc=3*w,4-w,-2.0
    psi=(-b+math.sqrt(b*b-4*a*cc))/(2*a)
    c=((2/9.)*(w*psi+1)/(psi**2*(1-psi)**2))**(1/3.)
    delta=math.sqrt(2*(w*psi+1)/c); P1=w/(3*delta*c); g=(1.0/w-psi)*c
    return c, g-P1                       # regime C valid iff g-P1 <= 0
def regB(w):
    lo,hi=0.2,8.0
    t=lambda D:(lambda k:(k/w)/(1+k*w/(3*D)))(3*(1-1.0/w)/(D/2.0+1.0/D))
    for _ in range(300):
        D1=lo+(hi-lo)/3; D2=hi-(hi-lo)/3
        if t(D1)<t(D2): lo=D1
        else: hi=D2
    return t((lo+hi)/2)**(-2/3.)
def cUB(w):
    if w<=5/3.+1e-15: return (3125/486.)**(1/3.)
    cC,slack=regC(w)
    return cC if slack<=0 else regB(w)
def cLB(w,a):
    return (16*a**2/9.)**(1/3.) if w<=2 else (a**2*w**4/(9*(w-1)**2))**(1/3.)
print("omega  |  LB all N  | LB non-exc |  UB construction  | UB - 1.9018836 | regime")
for w in [1.0,1.25,1.5,5/3.,1.70,1.75,1.780776406,1.8,1.9,1.99,2.0,2.1,2.5,3.0]:
    u=cUB(w)
    reg = "A" if w<=5/3.+1e-15 else ("C" if regC(w)[1]<=0 else "B")
    print(f"{w:7.4f} | {cLB(w,1/math.sqrt(2)):.6f}   | {cLB(w,1.0):.6f}   |  {u:.9f}    | {u-1.901883612:+.7f}    | {reg}")
print("\nstrictly below Coppersmith for every omega<2?",
      all(cUB(1.0+k*0.001) < 1.901883612-1e-9 for k in range(1000)))
