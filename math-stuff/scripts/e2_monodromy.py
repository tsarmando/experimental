"""E2: why the F_q descent step succeeds with probability 1/poly(q), and why Z has no analogue.
(a) Over K=F_{p^k}: fraction of B in K* for which X^{p+1} + B X + B splits completely into distinct
    linear factors over K (Bluher / BGJT: ~ p^{k-3}/p^k = p^{-3}, governed by |PGL2(F_p)|),
    vs. the probability ~1/(p+1)! that a random degree-(p+1) polynomial splits.
(b) Over Q: number of integers 1<=B<=H such that X^3 + B X + B (degree p+1 with p=2) splits
    completely over Q.  Hilbert irreducibility: density -> 0 (thin set); there is no 'constant
    field' to specialise over, so no 1/|G| law.
"""
import sys, math, random, itertools

def irreducible(p, k):
    # find monic irreducible of degree k over F_p by brute force (k<=4): no roots and (k=4) no quad factor
    for coeffs in itertools.product(range(p), repeat=k):
        f = list(coeffs) + [1]  # low->high
        if all(sum(c * pow(x, i, p) for i, c in enumerate(f)) % p for x in range(p)):
            if k <= 3: return f
            # check no monic quadratic factor
            ok = True
            for a, b in itertools.product(range(p), repeat=2):
                g = [b, a, 1]
                r = f[:]
                for d in range(len(r) - 1, 1, -1):
                    c = r[d]
                    if c:
                        for j in range(3): r[d - 2 + j] = (r[d - 2 + j] - c * g[j]) % p
                if not any(r[:2]): ok = False; break
            if ok: return f
def field(p, k):
    f = irreducible(p, k)
    elems = list(itertools.product(range(p), repeat=k))
    idx = {e: i for i, e in enumerate(elems)}
    def mul(a, b):
        r = [0] * (2 * k - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b): r[i + j] += x * y
        for d in range(2 * k - 2, k - 1, -1):
            c = r[d] % p
            if c:
                for j in range(k + 1): r[d - k + j] -= c * f[j]
        return tuple(v % p for v in r[:k])
    def add(a, b): return tuple((x + y) % p for x, y in zip(a, b))
    def pw(a, e):
        r = tuple([1] + [0] * (k - 1)); 
        while e:
            if e & 1: r = mul(r, a)
            a = mul(a, a); e >>= 1
        return r
    return elems, mul, add, pw

out = []
for p, k in [(3, 4), (5, 4), (3, 5), (7, 4)]:
    elems, mul, add, pw = field(p, k)
    zero = tuple([0] * k)
    xp1 = {x: pw(x, p + 1) for x in elems}
    cnt = 0; nB = 0
    for B in elems:
        if B == zero: continue
        nB += 1
        roots = sum(1 for x in elems if add(xp1[x], mul(B, add(x, tuple([1] + [0]*(k-1))))) == zero)
        if roots == p + 1: cnt += 1
    frac = cnt / nB
    out.append(f"F_{p}^{k}: #B splitting X^{p+1}+BX+B = {cnt}/{nB}  frac={frac:.3e}  "
               f"p^-3={p**-3:.3e}  1/(p+1)!={1/math.factorial(p+1):.3e}  ratio frac*(p+1)!={frac*math.factorial(p+1):.1f}")
    print(out[-1], flush=True)

H = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
def splits_cubic(B):
    # integer roots r of X^3+BX+B divide B
    for r in range(-int(abs(B) ** (1/3)) - 2, int(abs(B) ** (1/3)) + 3):
        if r != 0 and r**3 + B*r + B == 0:
            # quotient X^2 + rX + (r^2+B)
            D = r*r - 4*(r*r + B)
            if D >= 0 and math.isqrt(D)**2 == D: return True
    return False
# a rational root r satisfies B = -r^3/(r+1), so only B with r+1 | r^3 i.e. r+1 | 1 (r=0,-2): finite!
c = sum(1 for B in range(1, H + 1) if splits_cubic(B)) if H <= 10**5 else None
# exact: X^3+BX+B has a rational (=integer) root r iff B(r+1) = -r^3 => (r+1) | 1 => r in {0,-2} -> B in {0, 8}
print(f"Q: B in [1,{min(H,10**5)}] with X^3+BX+B split over Q: {c} ; B=8 gives X^3+8X+8 = (X+2)(X^2-2X+4) (not split)")
