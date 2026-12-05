"""g1 section 3.3 GNFS-shape optimisation, solved numerically (bisection + grid min over delta)."""
import math
cb = lambda x: x**(1/3)
def bracket(bb):
    lo, hi = 1e-6, 1e6
    for _ in range(300):
        gs = [lo*(hi/lo)**(j/40) for j in range(41)]; vs = [2/d + d*bb for d in gs]
        i = min(range(41), key=lambda j: vs[j]); lo, hi = gs[max(i-1,0)], gs[min(i+1,40)]
    return 2/lo + lo*bb, lo
for w in (1,2):
    b = (8.0*w*w/9.0)**(1/3)
    lo, hi = 1e-4, 100.0
    for _ in range(200):
        mid = (lo+hi)/2
        br, _d = bracket(mid)
        if mid*mid >= (w/3.0)*br: hi = mid
        else: lo = mid
    br, ds = bracket(hi)
    print(" w=%d hand beta=%.6f numeric beta=%.6f | delta*: hand %.6f numeric %.6f | bracket: hand %.6f numeric %.6f"
          % (w, b, hi, math.sqrt(2/b), ds, 2*math.sqrt(2*b), br))
    print("      c=2beta: hand %.5f numeric %.5f ; (64w^2/9)^(1/3) = %.5f" % (2*b, 2*hi, cb(64.0*w*w/9.0)))
print(" barrier/achievable = (1/2)^(2/3) = %.5f at every w" % (0.5**(2/3)))
