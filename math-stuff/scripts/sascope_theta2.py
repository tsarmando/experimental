"""CHECK A1' / A2' -- leading-order forms (the constants are asymptotic, so the
lower-order terms -2u and -ln(beta) must be dropped to read off the constant)."""
import math

def c_star_leading(theta, n):
    """smallest c with: exists beta>0 s.t.  c*L >= beta + u*ln u,  u = S/beta,
       S = sqrt(theta*c*L*n/2).  (Leading-order version of D3 Lemma 5(2).)"""
    L = n**(1/3)*math.log(n)**(2/3)
    lo, hi = 1e-9, 20.0
    for _ in range(300):
        c = 0.5*(lo+hi); e = c*L
        S = math.sqrt(theta*e*n/2.0)
        best = min((b*e/20000 + (S/(b*e/20000))*math.log(S/(b*e/20000)))
                   for b in range(1, 20001))
        if e >= best: hi = c
        else: lo = c
    return hi

print("CHECK A1' -- leading-order c_*(theta) vs closed form (8*theta/9)^(1/3)")
print(f"{'theta':>7} {'closed':>10} " + " ".join(f"{b:>11}b" for b in (65536, 2**20, 2**26, 2**32)))
for theta in (1.0, 0.75, 0.5, 0.25, 0.125):
    cf = (8*theta/9)**(1/3)
    row = [c_star_leading(theta, bits*math.log(2)) for bits in (65536, 2**20, 2**26, 2**32)]
    print(f"{theta:7.3f} {cf:10.6f} " + " ".join(f"{v:12.6f}" for v in row))

print()
print("CHECK A2' -- D1 Prop 3 leading order.  Its own construction fixes")
print("  ln Q = (c/2)L  (from k ~ 9Q^2/(8 ln Q), E = k*E_0 = e^{cL}, ln E_0 = O(lnln n))")
print("  ln A_j = (1/2)ln Q + O(lnln n)   [reduced basis v2 has sup-norm <= 5 sqrt(2Q)]")
print("  => x_j = t ln(3A_j) = 2 ln A_j + O(1) = ln Q + O(lnln n) = (c/2)L + O(lnln n)")
print("  => theta = x_j/e -> 1/2.  Correction term, in units of L:")
for bits in (1024, 65536, 2**20, 2**26, 2**32, 2**40):
    n = bits*math.log(2); L = n**(1/3)*math.log(n)**(2/3)
    corr = (2*math.log(math.log(n)) + math.log(10*math.sqrt(2)))*2/L
    print(f"   {bits:12d} bits: theta = 1/2 + {corr/( (4/9)**(1/3) ):.5f}   -> 1/2")
