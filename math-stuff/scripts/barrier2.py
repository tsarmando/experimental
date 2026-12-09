# Safe-arithmetic version: lower bound |T| for squarefree y-smooth integers in (X,2X]
# via binom(R-2,k-2)/k^2 >= ((R-2)/(k-2))^(k-2)/k^2, with pi(x)>x/log x, pi(x)<1.26x/log x.
from math import log, floor
def pi_lo(x): return x/log(x)
def pi_up(x): return 1.26*x/log(x)
def expo(logX,A,cy=0.6):
    y=cy*logX**A
    R=pi_lo(y)-pi_up(y/2); k=floor(logX/log(y))
    if k<4 or R<2*k: return None
    return ((k-2)*log((R-2)/(k-2))-2*log(k))/logX, y, R, k
if __name__=="__main__":
    print("A    logX       exp(|T|) lower bd   1-1/A")
    for A in [1.5,2.0,2.2,2.5,3.0,4.0]:
        for lx in [1e3,1e4,1e6,1e9,1e12,1e18,1e30]:
            r=expo(lx,A)
            print(f"{A:<5}{lx:<11.0e}{r[0]:9.4f}  {'YES' if r[0]>0.5 else 'no':4}  {1-1/A:.3f}" if r else f"{A:<5}{lx:<11.0e}  n/a")
        print()
    print("threshold logX for exp>1/2:")
    for A in [2.01,2.05,2.1,2.2,2.5,3.0]:
        lx=1e2; f=None
        while lx<1e60:
            r=expo(lx,A)
            if r and r[0]>0.5: f=lx;break
            lx*=1.3
        print(f"  A={A}: logX ~ {f:.3g}" if f else f"  A={A}: none up to 1e60")
