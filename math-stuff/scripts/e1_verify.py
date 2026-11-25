"""Verify depth-4 example s=67405 by building f_4 explicitly and counting integer roots."""
s = 67405
pairs = [(18,259),(29,258),(83,246),(106,237),(126,227),(141,218),(147,214),(178,189)]
w = {p: p[0]**2*p[1]**2 for p in pairs}
from collections import defaultdict
sums = defaultdict(list)
import itertools
for a,b in itertools.combinations(pairs,2): sums[w[a]+w[b]].append((a,b))
sig, prs = next((k,v) for k,v in sums.items() if len(v)>=2)
roots = sorted({t for pr in prs[:2] for p in pr for x in p for t in (x,-x)})
# tower: f1=x^2; f2=(f1 - s/2)^2 -> use g2 = f1*(s-f1) = w ; f3 = (2 g2 - sig)^2 ; f4 = (f3-A)(f3-B)
def f3(x):
    y = x*x; g2 = y*(s-y); return (2*g2 - sig)**2
A = f3(prs[0][0][0]); B = f3(prs[1][0][0])
F = lambda x: (f3(x)-A)*(f3(x)-B)
print("sigma", sig, "blocks", prs[:2])
print("candidate roots", roots, len(roots))
print("all f4(r)=0:", all(F(r) == 0 for r in roots))
# count integer roots of f4 in a window (degree 16 => at most 16)
print("integer roots of f4 in [-400,400]:", [x for x in range(-400,401) if F(x)==0])
print("SLP: y=x*x; g=y*(s-y) [2 ops]; h=2g-sig [2]; f3=h*h [1]; f4=(f3-A)*(f3-B) [3]  => ~9 ops, degree 16")
