"""Lower bound in M_r^omega: minimise max(x, omega*b) s.t. x >= b + alpha*sqrt(x)/(3b).

x = e/L (log sieve size), b = beta/L (log smoothness bound), L = n^{1/3}(ln n)^{2/3}.
Cost exponent C/L >= max(x, omega*b).  alpha from S_{i*} >= alpha*sqrt(e n).
Claim: value V(omega,alpha) = (16 alpha^2/9)^{1/3}            for 1<=omega<=2
                            = (alpha^2 omega^4/(9(omega-1)^2))^{1/3} for omega>=2
"""
import math

def bminus(x, alpha):
    # smallest b>0 with b + alpha*sqrt(x)/(3b) <= x ; needs x^2 >= 4K, K=alpha*sqrt(x)/3
    K = alpha*math.sqrt(x)/3.0
    disc = x*x - 4*K
    if disc < 0: return None
    return (x - math.sqrt(disc))/2.0

def numeric(omega, alpha):
    VA = (16*alpha**2/9.0)**(1.0/3.0)
    best = (float('inf'), None, None)
    # scan x >= VA
    lo, hi = VA, VA*6
    N = 4000000
    for i in range(N+1):
        x = lo + (hi-lo)*i/N
        b = bminus(x, alpha)
        if b is None or b <= 0: continue
        v = max(x, omega*b)
        if v < best[0]: best = (v, x, b)
    return best

def closed(omega, alpha):
    if omega <= 2: return (16*alpha**2/9.0)**(1.0/3.0)
    return (alpha**2*omega**4/(9*(omega-1)**2))**(1.0/3.0)

print("alpha        omega   numeric        closed-form    x*         b*      ratio")
for alpha in [1/math.sqrt(2), 1.0]:
    for omega in [1.0,1.25,1.5,1.75,1.9,2.0,2.1,2.25,2.5,3.0,3.5]:
        v,x,b = numeric(omega, alpha)
        c = closed(omega, alpha)
        print(f"{alpha:.6f}  {omega:5.2f}  {v:.9f}  {c:.9f}  {x:.6f} {b:.6f}  {v/c:.7f}")
    print()

print("exact values:")
print("  (8/9)^(1/3)  =", (8/9)**(1/3))
print("  (16/9)^(1/3) =", (16/9)**(1/3))
print("  omega=3, alpha=1/sqrt2 -> (9/8)^(1/3) =", (9/8)**(1/3))
print("  omega=3, alpha=1       -> (9/4)^(1/3) =", (9/4)**(1/3))
# verify the ratio V_B/V_A = (omega^2/(4(omega-1)))^{2/3} >= 1 with equality iff omega=2
print("check V_B>=V_A for all omega>1:",
      all((om**2/(4*(om-1))) >= 1-1e-12 for om in [1+0.001*k for k in range(1,3000)]))
