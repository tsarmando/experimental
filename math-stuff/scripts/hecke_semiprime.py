"""Lemma check: an oracle for Hecke eigenvalues a_n(f) at n=N and n=N^2 factors N=pq.
For a weight-k normalized eigenform f, good at p,q:  a_{p^2} = a_p^2 - p^{k-1}.
Let A=a_p^2, B=a_q^2, u=A q^{k-1}, v=B p^{k-1}.  Then
   u+v = a_N^2 + N^{k-1} - a_{N^2},   u*v = a_N^2 * N^{k-1}
so u,v are roots of an integer quadratic; gcd(u,N) = q unless p | a_p.
We test with f = Delta (k=12, tau computed from the q-expansion directly) and
f = newform of an elliptic curve (k=2, a_p by point counting, a_n multiplicatively
-- the multiplicative evaluation only SIMULATES the oracle)."""
import math, random, sys

def isqrt(n): return math.isqrt(n)

def tau_series(L):
    # E^3 = sum (-1)^k (2k+1) q^{k(k+1)/2}  (Jacobi);  Delta = q * (E^3)^8
    e3 = {}
    k = 0
    while k*(k+1)//2 < L:
        e3[k*(k+1)//2] = (-1)**k*(2*k+1); k += 1
    s = [0]*L; s[0] = 1
    for _ in range(8):
        t = [0]*L
        for i, c in enumerate(s):
            if c:
                for j, d in e3.items():
                    if i+j < L: t[i+j] += c*d
        s = t
    return [0] + s[:L-1]   # tau[n] for n < L

def primes_upto(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2, isqrt(n)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]

def recover(aN, aN2, N, k):
    S = aN*aN + N**(k-1) - aN2
    P = aN*aN * N**(k-1)
    D = S*S - 4*P
    if D < 0: return None
    r = isqrt(D)
    if r*r != D: return None
    for u in ((S+r)//2, (S-r)//2):
        g = math.gcd(u, N)
        if 1 < g < N: return g
    return None

def ec_ap(p, a=1, b=1):
    # a_p = p+1-#E(F_p) for y^2=x^3+ax+b, via Euler criterion
    cnt = 1
    for x in range(p):
        r = (x*x*x + a*x + b) % p
        if r == 0: cnt += 1
        elif pow(r, (p-1)//2, p) == 1: cnt += 2
    return p + 1 - cnt

def ec_apk(ap, p, e):  # a_{p^e}, weight 2
    a0, a1 = 1, ap
    for _ in range(e-1): a0, a1 = a1, ap*a1 - p*a0
    return a1 if e >= 1 else 1

def main(out):
    L = 20000
    tau = tau_series(L)
    assert tau[1]==1 and tau[2]==-24 and tau[3]==252 and tau[5]==4830
    ps = primes_upto(isqrt(L-1))
    ok = fail = 0; fails = []
    for i, p in enumerate(ps):
        for q in ps[i+1:]:
            N = p*q
            if N*N >= L: break
            g = recover(tau[N], tau[N*N], N, 12)
            if g in (p, q): ok += 1
            else: fail += 1; fails.append((p, q))
    out.write(f"Delta (k=12, tau from q-expansion, N^2<{L}): recovered {ok}, failed {fail} {fails}\n")
    # elliptic curve y^2=x^3+x+1 (disc -16*31), larger primes, simulated oracle
    random.seed(1)
    big = [p for p in primes_upto(3000) if p > 500 and p != 31]
    ok = fail = 0; fails = []
    cache = {}
    for _ in range(60):
        p, q = random.sample(big, 2)
        for r in (p, q):
            if r not in cache: cache[r] = ec_ap(r)
        aN = cache[p]*cache[q]
        aN2 = ec_apk(cache[p], p, 2)*ec_apk(cache[q], q, 2)
        g = recover(aN, aN2, p*q, 2)
        if g in (p, q): ok += 1
        else: fail += 1; fails.append((p, q, cache[p], cache[q]))
    out.write(f"E: y^2=x^3+x+1 (k=2, simulated oracle, p,q in (500,3000)): recovered {ok}, failed {fail} {fails}\n")
    out.write("Failures expected only when p|a_p or q|a_q (supersingular primes for k=2, a_p=0).\n")

if __name__ == "__main__":
    with open(sys.argv[1], "w") as f: main(f)
