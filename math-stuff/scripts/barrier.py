import math
from math import log, lgamma, floor

def lchoose(n,k):
    if k<0 or k>n: return -1e18
    return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)

def pi_approx(x):
    # Rosser-Schoenfeld-ish: x/log x (1+1/log x); only used for a heuristic count
    if x<2: return 0.0
    L=log(x); return x/L*(1+1/L+2/L**2)

def model_exponent(logX, A, cy=0.6):
    """log|T|/logX for T = squarefree y-smooth integers in (X,2X],
    lower bound C(R-2,k-2)/k^2 with R = #primes in (y/2,y], k = floor(logX/log y)."""
    y = cy*logX**A
    if y < 10: return None
    R = pi_approx(y)-pi_approx(y/2)
    k = floor(logX/log(y))
    if k < 4 or R < k: return None
    val = lchoose(R-2,k-2)-2*log(k)
    return val/logX, y, R, k

print("A   logX      exp(|T|)  1-1/A   tiling? (exp>0.5)")
for A in [1.5,1.8,2.0,2.2,2.5,3.0,4.0]:
    for logX in [1e2,1e3,1e4,1e6,1e9,1e12,1e18]:
        r = model_exponent(logX,A)
        if r is None:
            print(f"{A:<4}{logX:<10.0e}  n/a"); continue
        e,y,R,k = r
        print(f"{A:<4}{logX:<10.0e}  {e:8.4f}  {1-1/A:6.3f}   {'YES' if e>0.5 else 'no':3}   (y={y:.3g}, R={R:.3g}, k={k})")
    print()

# threshold logX where exponent exceeds 1/2
print("smallest logX (grid) with model exponent > 1/2:")
for A in [2.05,2.1,2.2,2.5,3.0,4.0]:
    found=None
    lx=1e2
    while lx<1e40:
        r=model_exponent(lx,A)
        if r and r[0]>0.5: found=lx; break
        lx*=1.5
    print(f"  A={A}: logX ~ {found:.3g}" if found else f"  A={A}: not on grid")

# covering arithmetic: |T|*6*sqrt(X) vs X
print("\ncovering: log(|T|*6 sqrt X / X)/logX = exp(|T|) - 1/2 (positive => windows over-tile)")
for A in [1.5,2.0,2.5,3.0]:
    r=model_exponent(1e12,A)
    if r: print(f"  A={A}: {r[0]-0.5:+.4f}")

# exponent comparison: new c(A)=1/max(A,1)-1/2 vs ledger (2-Atil)/(5Atil)
print("\nc(A): 1/max(A,1)-1/2  vs ledger (2-Atil)/(5Atil), Atil=max(A,5/4)")
for A in [0.5,1.0,1.25,1.5,1.75,1.9,1.99]:
    new=1/max(A,1)-0.5
    At=max(A,1.25); old=(2-At)/(5*At)
    print(f"  A={A:<5} new={new:.4f}  old={old:.4f}  ratio={new/old if old>0 else float('inf'):.2f}")
