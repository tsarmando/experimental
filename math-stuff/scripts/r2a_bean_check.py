"""R2-A: check the counting form of the norm axiom on real NFS pairs.
F = F1*F2 (homogenised), Sigma = deg F.  Bean (1994): A_F * |D_F|^{1/(S(S-1))} <= 3B(1/3,1/3) ~ 15.8997.
D_F = D1*D2*Res(f1,f2)^2, and N | Res  =>  A_F <= 15.9 * N^{-2/(S(S-1))}.
Mahler: #{(a,b) in Z^2 : 0<|F(a,b)|<=X} ~ A_F X^{2/S}.  We compute A_F numerically, the Bean bound,
and a brute-force count for small examples."""
from fractions import Fraction
from math import cos, sin, pi, atan2, log, gamma
import random, sys
BEAN = 3*gamma(1/3)**2/gamma(2/3)
def det(M):
    M=[[Fraction(x) for x in r] for r in M]; n=len(M); d=Fraction(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return 0
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            for c in range(i,n): M[r][c]-=f*M[i][c]
    return d
def res(f,g):  # coeff lists high->low
    m,n=len(f)-1,len(g)-1
    S=[[0]*(m+n) for _ in range(m+n)]
    for i in range(n):
        for j,c in enumerate(f): S[i][i+j]=c
    for i in range(m):
        for j,c in enumerate(g): S[n+i][i+j]=c
    return int(det(S))
def deriv(f):
    d=len(f)-1; return [c*(d-i) for i,c in enumerate(f[:-1])]
def disc(f):
    d=len(f)-1; return (-1)**(d*(d-1)//2)*res(f,deriv(f))//f[0]
def mul(f,g):
    r=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g): r[i+j]+=a*b
    return r
def ev(F,x,y):
    d=len(F)-1; return sum(c*x**(d-i)*y**i for i,c in enumerate(F))
def area(F, K=200000):
    d=len(F)-1
    # singular angles: real roots of F(cos t, sin t) on [0,pi); find by sign changes on fine grid
    T=[pi*i/K for i in range(K+1)]
    vals=[ev(F,cos(t),sin(t)) for t in T]
    sing=[0.0]+[ (T[i]+T[i+1])/2 for i in range(K) if vals[i]==0 or vals[i]*vals[i+1]<0]+[pi]
    tot=0.0; M=4000
    for a,b in zip(sing,sing[1:]):
        if b-a<1e-15: continue
        for k in range(M):
            v=(k+0.5)/M; th=a+(b-a)*(1-cos(pi*v))/2; w=(b-a)*pi*sin(pi*v)/2/M
            val=abs(ev(F,cos(th),sin(th)))
            if val>0: tot+=val**(-2/d)*w
    return tot  # = (1/2) int_0^{2pi} = int_0^{pi}
def count(F, X, bmax):
    d=len(F)-1; c=0
    for b in range(0,bmax+1):
        # roots of F(x,1) approx: scan a around real roots
        lo=-int((X/max(1,abs(F[0])))**(1/d))-2 if b==0 else None
        if b==0:
            c+=sum(1 for a in range(1,-lo+1) if 0<abs(ev(F,a,0))<=X)*2; continue
        for a in range(-AR*b-AR, AR*b+AR+1):
            v=abs(ev(F,a,b))
            if 0<v<=X: c+=1
    return 2*c - 2*sum(1 for a in range(1,10**6) if 0<abs(ev(F,a,0))<=X)  # (a,b),( -a,-b) symmetry; b=0 counted once
random.seed(1)
def base_m(N,d):
    m=int(round(N**(1/(d+1)))); 
    while True:
        cs=[];x=N
        for _ in range(d+1): cs.append(x%m); x//=m
        if x==0: return m, cs[::-1]
        m+=1
print(f"Bean constant 3B(1/3,1/3) = {BEAN:.4f}")
for bits,d in [(40,2),(60,3),(80,3),(100,4),(200,5)]:
    N=random.getrandbits(bits)|(1<<(bits-1))|1
    m,f2=base_m(N,d); f1=[1,-m]
    assert ev(f2,m,1)==N
    F=mul(f1,f2); S=len(F)-1
    R=res(f1,f2); D=disc(F)
    A=area(F)
    print(f"GNFS base-m bits={bits} d={d} Sigma={S}: |Res|/N={abs(R)/N:.3g}  log|D|/logN={log(abs(D))/log(N):.3f}"
          f"  A_F={A:.4g}  A_F*|D|^(1/S(S-1))={A*abs(D)**(1/(S*(S-1))):.4f} <= {BEAN:.3f}?  Bean->A_F<={BEAN*N**(-2/(S*(S-1))):.4g}")
# SNFS-type: N = m^d + small
for d in (3,4,5):
    m=10**6+3; f2=[1]+[0]*(d-2)+[1,-7]; N=ev(f2,m,1); f1=[1,-m]
    F=mul(f1,f2); S=len(F)-1; D=disc(F); A=area(F)
    print(f"SNFS bits={N.bit_length()} d={d}: A_F={A:.4g}  A_F*|D|^(1/S(S-1))={A*abs(D)**(1/(S*(S-1))):.4f}  Bean->A_F<={BEAN*N**(-2/(S*(S-1))):.4g}")
# (lattice-point count vs area: uniform version is the flagged gap; not checked here)
