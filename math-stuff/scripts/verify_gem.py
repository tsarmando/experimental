#!/usr/bin/env python3
"""Verify the 4-gem with roots +-{106,126,141,178,189,218,227,237}: build it with 4 mults."""
R=[106,126,141,178,189,218,227,237]
sq=sorted(r*r for r in R); s=sq[0]+sq[-1]
assert all(sq[i]+sq[7-i]==s for i in range(4))
Pv=sorted(sq[i]*sq[7-i] for i in range(4)); t=Pv[0]+Pv[3]; assert Pv[1]+Pv[2]==t
c1, c2 = Pv[0]*Pv[3], Pv[1]*Pv[2]
def f(x):
    y=x*x            # mult 1
    z=y*(y-s)        # mult 2  (z = -a*b on each pair)
    w=z*(z+t)        # mult 3  (w = -P_i*P_j ... pairs)
    return (w-(-c1))*(w-(-c2)) if False else (w+c1)*(w+c2)  # mult 4
roots=[x for x in range(-300,301) if f(x)==0]
print("s=%d t=%d distinct integer roots found: %d -> %s"%(s,t,len(roots),roots))
