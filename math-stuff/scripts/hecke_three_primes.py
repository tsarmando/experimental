"""N=pqr, weight 2 (elliptic curve y^2=x^3+x+1), oracle values a_N, a_{N^2}, a_{N^3} (simulated).
w_i = p_i/a_{p_i}^2;  a_{p^2}/a_p^2 = 1-w,  a_{p^3}/a_p^3 = 1-2w.  So
  e3 = N/a_N^2,  R2 = a_{N^2}/a_N^2 = 1-e1+e2-e3,  R3 = a_{N^3}/a_N^3 = 1-2e1+4e2-8e3  (linear in e1,e2).
Then the w_i are the roots of x^3-e1x^2+e2x-e3; we find them by rational-root search on the cleared
cubic is overkill -- instead check that gcd(N, numerator data) splits N via: the cubic's integer-scaled
coefficients, testing candidate p | N from the cubic's resultant is circular, so we just verify the
cubic determines {w_i} (and hence p_i = numerator of w_i when p_i does not divide a_{p_i})."""
import sys, random
from fractions import Fraction as F
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from hecke_semiprime import ec_ap, ec_apk, primes_upto

def roots_real(e1, e2, e3):
    # numeric roots via numpy-free Newton/Durand-Kerner
    import cmath
    a, b, c = float(e1), float(e2), float(e3)
    z = [complex(0.4, 0.9)**k for k in range(3)]
    for _ in range(500):
        z = [zi - (zi**3 - a*zi**2 + b*zi - c)/((zi-z[(i+1)%3])*(zi-z[(i+2)%3]) or 1e-30) for i, zi in enumerate(z)]
    return z

def main(out):
    random.seed(2)
    ps = [p for p in primes_upto(800) if p > 100 and p != 31]
    ok = 0; trials = 30
    for _ in range(trials):
        trip = random.sample(ps, 3)
        ap = {p: ec_ap(p) for p in trip}
        N = trip[0]*trip[1]*trip[2]
        aN = ap[trip[0]]*ap[trip[1]]*ap[trip[2]]
        aN2 = 1; aN3 = 1
        for p in trip: aN2 *= ec_apk(ap[p], p, 2); aN3 *= ec_apk(ap[p], p, 3)
        if aN == 0: continue
        e3 = F(N, aN*aN); R2 = F(aN2, aN*aN); R3 = F(aN3, aN**3)
        # R2 = 1-e1+e2-e3 ; R3 = 1-2e1+4e2-8e3
        # -> e1 - e2 = 1 - e3 - R2 ;  2e1 - 4e2 = 1 - 8e3 - R3
        A = 1 - e3 - R2; B = 1 - 8*e3 - R3
        e2 = (2*A - B)/2; e1 = A + e2
        found = set()
        for z in roots_real(e1, e2, e3):
            w = F(z.real).limit_denominator(10**8)
            for p in trip:
                if w.numerator % p == 0 and N % w.numerator == 0: found.add(p)
        ok += found == set(trip)
    out.write(f"3-prime case, k=2, oracle a_N,a_N^2,a_N^3: all three primes recovered in {ok}/{trials} trials\n")

if __name__ == "__main__":
    with open(sys.argv[1], "w") as f: main(f)
