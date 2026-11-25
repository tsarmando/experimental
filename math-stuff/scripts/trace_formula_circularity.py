"""(1) Kronecker-Hurwitz:  sum_{t in Z, t^2<=4N} H(4N-t^2) = 2 sigma(N) - sum_{d|N} min(d,N/d)
(2) Eichler-Selberg for S_12(SL2Z):  tau(N) = -1/2 sum_t P_12(t,N) H(4N-t^2) - 1/2 sum_{dd'=N} min(d,d')^11
Verify at small N, and record the cost/circularity: ~4 sqrt(N) class numbers of discriminants ~N,
each of which (via ambiguous forms) is itself as hard as factoring 4N-t^2.
H(n) computed by brute-force counting reduced forms (weights 1/2,1/3 for x^2+y^2, x^2+xy+y^2 classes)."""
import math, sys
from fractions import Fraction as F

def H(n):
    # Hurwitz class number of discriminant -n (n>0, n = 0,3 mod 4); H(0) = -1/12
    if n == 0: return F(-1, 12)
    if n % 4 in (1, 2): return F(0)
    tot = F(0)
    b = n % 2
    while b*b <= n//3:
        m = (b*b + n)//4
        a = max(b, 1)
        while a*a <= m:
            if m % a == 0:
                c = m//a
                if c >= a:
                    # forms (a, ±b, c) reduced
                    if a == b == c: w = F(1, 3)
                    elif a == c and b == 0: w = F(1, 2)
                    else: w = F(1)
                    if b == 0 or a == b or a == c: tot += w
                    else: tot += 2*w
            a += 1
        b += 2
    return tot

def sigma(n, k=1): return sum(d**k for d in range(1, n+1) if n % d == 0)

def P(k, t, n):
    # P_k(t,n) = coefficient of x^{k-2} in 1/(1 - t x + n x^2)
    a0, a1 = 1, t
    for _ in range(k-3): a0, a1 = a1, t*a1 - n*a0
    return a1

def tau_list(L):
    e3 = {}; k = 0
    while k*(k+1)//2 < L: e3[k*(k+1)//2] = (-1)**k*(2*k+1); k += 1
    s = [0]*L; s[0] = 1
    for _ in range(8):
        t = [0]*L
        for i, c in enumerate(s):
            if c:
                for j, d in e3.items():
                    if i+j < L: t[i+j] += c*d
        s = t
    return [0] + s[:L-1]

def main(out):
    tau = tau_list(200)
    bad = 0
    for N in range(1, 151):
        ts = [t for t in range(-2*math.isqrt(N)-1, 2*math.isqrt(N)+2) if t*t <= 4*N]
        lhs = sum(H(4*N - t*t) for t in ts)
        rhs = 2*sigma(N) - sum(min(d, N//d) for d in range(1, N+1) if N % d == 0)
        if lhs != rhs: bad += 1; out.write(f"KH mismatch N={N}: {lhs} vs {rhs}\n")
        if N < 200:
            es = -F(1, 2)*sum(P(12, t, N)*H(4*N - t*t) for t in ts) \
                 - F(1, 2)*sum(min(d, N//d)**11 for d in range(1, N+1) if N % d == 0)
            if es != tau[N]: bad += 1; out.write(f"ES mismatch N={N}: {es} vs {tau[N]}\n")
    out.write(f"Kronecker-Hurwitz and Eichler-Selberg (S_12) verified for N<=150; mismatches={bad}\n")
    out.write("Cost: the t-sum has 4*isqrt(N)+O(1) terms, each a class number of a discriminant ~ -4N.\n")
    # circularity: the boundary term sum_{d|N} min(d,N/d)^{k-1} itself encodes the divisors.
    # Show: knowing the class-number sum alone (without the divisor term) still needs sigma.
    # Partial sums over |t|<=T carry no information: compare semiprimes with equal N mod small numbers? Just record sizes.
    for N in (77, 91, 143):
        ts = [t for t in range(-2*math.isqrt(N)-1, 2*math.isqrt(N)+2) if t*t <= 4*N]
        out.write(f"N={N}: terms={len(ts)}, discriminants 4N-t^2 = {[4*N-t*t for t in ts if t>=0][:6]}...\n")

if __name__ == "__main__":
    with open(sys.argv[1], "w") as f: main(f)
