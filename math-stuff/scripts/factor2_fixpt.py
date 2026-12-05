"""Independent numeric fixed point for Lemma 5(2)-w: NO closed form used.
Scaled vars: e=c*L, beta=b*L, L=n^{1/3}(ln n)^{2/3}, Ln=ln n.
u = (a*sqrt(c)/b)*n^{1/3}Ln^{-1/3};  ln u = Ln/3 - lnLn/3 + ln(a sqrt c / b).
Solve c = min_b [ b + (density term)/L ].  Model A: w*u ln u.  Model B: u ln u + (w-1) u ln beta."""
import math
closed = lambda w, a: (16.0*w*w*a*a/9.0)**(1/3)
def fixpt(w, a, Ln, modelB=False):
    lnLn = math.log(Ln); lnL = Ln/3.0 + 2*lnLn/3.0
    c = closed(w, a)                       # starting guess only
    for _ in range(500):
        def g(b):
            k = a*math.sqrt(c)/b
            lnu = Ln/3.0 - lnLn/3.0 + math.log(k)
            if modelB:
                return b + k*(lnu + (w-1)*(math.log(b)+lnL))/Ln
            return b + w*k*lnu/Ln
        lo, hi = 1e-8, 1e4
        for _p in range(200):
            gs = [lo*(hi/lo)**(j/40) for j in range(41)]; vs = [g(x) for x in gs]
            i = min(range(41), key=lambda j: vs[j]); lo, hi = gs[max(i-1,0)], gs[min(i+1,40)]
        cn = g(lo)
        if abs(cn-c) < 1e-14*c: return cn
        c = 0.3*c + 0.7*cn
    return c
print("%-20s %-10s %-12s %-12s %-12s" % ("case","closed","fp Ln=1e4","fp Ln=1e8","fp(B) Ln=1e8"))
cases = [("C1 w=1 a=1/sqrt2",1,1/math.sqrt(2)),("C1 w=2 a=1/sqrt2",2,1/math.sqrt(2)),
         ("C2 w=1 a=1",1,1.0),("C2 w=2 a=1",2,1.0),("ctrl w=3 a=1",3,1.0)]
for nm,w,a in cases:
    print("%-20s %-10.5f %-12.5f %-12.5f %-12.5f"
          % (nm, closed(w,a), fixpt(w,a,1e4), fixpt(w,a,1e8), fixpt(w,a,1e8,True)))
r = fixpt(2,1/math.sqrt(2),1e8)/fixpt(1,1/math.sqrt(2),1e8)
print("\nratio fp(w=2)/fp(w=1), Ln=1e8 : %.6f   2^(2/3) = %.6f" % (r, 2**(2/3)))
