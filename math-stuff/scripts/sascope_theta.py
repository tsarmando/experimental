"""CHECK A: the theta-law for Theorem SQ-1, and D1 Prop 3's arithmetic.

theta := min_j x_j / e  (x_j = log-area of lattice j's sieving region, e = ln E).
Claim to test: the barrier constant delivered by Lemma SQ-1 + Lemma SQ-2(B) + D3 Lemma 5(2)
is c_*(theta) = (8*theta/9)^(1/3), by direct numerical optimisation of the model's own
inequality system, independent of the analytic AM-GM derivation.
"""
import math

def c_star_numeric(theta, n, grid=4000):
    """Smallest c = e/L satisfying the system
         e >= beta - ln beta           (pi(B) < E,  Rosser-Schoenfeld)
         e >= beta + u ln u - 2u       (Dickman, Lemma 5(1) + ln pi(B) > beta - ln beta)
       with u = S/beta, S = (1/sqrt2) sqrt(theta*e*n)   [Lemma SQ-2(B) + SQ-U(theta)].
       Returns c = e/L for the smallest feasible e."""
    L = n**(1.0/3.0) * math.log(n)**(2.0/3.0)
    lo, hi = 1e-6, 10.0
    for _ in range(200):
        c = 0.5*(lo+hi)
        e = c*L
        S = math.sqrt(theta*e*n)/math.sqrt(2.0)
        # feasible iff exists beta>0 with  e >= beta + u ln u - 2u  and e >= beta - ln beta
        ok = False
        for i in range(1, grid+1):
            beta = e*i/grid
            u = S/beta
            if u < 2:          # Lemma 5(1) needs u>=2; u<2 means beta huge -> beta<=e fails anyway
                rhs = beta
            else:
                rhs = beta + u*math.log(u) - 2.0*u
            if e >= rhs and e >= beta - math.log(max(beta, 1.0000001)):
                ok = True
                break
        if ok: hi = c
        else:  lo = c
    return hi

print("CHECK A1 -- theta-law  c_*(theta) =? (8*theta/9)^(1/3)")
print(f"{'theta':>7} {'closed form':>12} " + " ".join(f"{b:>9}b" for b in (1024, 4096, 65536, 2**20)))
for theta in (1.0, 0.75, 0.5, 0.25, 0.125):
    cf = (8.0*theta/9.0)**(1.0/3.0)
    row = []
    for bits in (1024, 4096, 65536, 2**20):
        n = bits*math.log(2)
        row.append(c_star_numeric(theta, n))
    print(f"{theta:7.3f} {cf:12.6f} " + " ".join(f"{v:10.4f}" for v in row))
print("  (finite-n values approach the closed form slowly from below/above as n -> inf;")
print("   the ORDERING and the ratio c(theta)/c(1) = theta^(1/3) are the checkable content.)")
print()
print(f"{'theta':>7} {'theta^(1/3)':>12} {'c(theta)/c(1) at 2^20 bits':>28}")
n = (2**20)*math.log(2)
c1 = c_star_numeric(1.0, n)
for theta in (0.75, 0.5, 0.25, 0.125):
    print(f"{theta:7.3f} {theta**(1/3):12.6f} {c_star_numeric(theta,n)/c1:28.6f}")

print()
print("CHECK A2 -- D1 Prop 3's own parameters: what is theta there?")
# D1 Prop 3: ln Q = (c/2) L ; E_j = (2L0+1)^2 with L0=ceil((ln n)^2); ln A_j = (1/2)ln Q + 2 lnln n + O(1)
# x_j = t*ln(3A_j) = 2 ln A_j + O(1) ; e = c L.
for bits in (1024, 4096, 65536):
    n = bits*math.log(2); L = n**(1/3)*math.log(n)**(2/3)
    c = (4.0/9.0)**(1.0/3.0)
    lnQ = c/2*L
    L0 = math.ceil(math.log(n)**2)
    lnAj = 0.5*lnQ + 2*math.log(math.log(n)) + math.log(10*math.sqrt(2))
    xj = 2*lnAj
    e = c*L
    print(f"  {bits:6d} bits: e/L={e/L:.5f}  x_j/L={xj/L:.5f}  theta=x_j/e={xj/e:.5f}"
          f"   (8*theta/9)^(1/3)={(8*xj/e/9)**(1/3):.5f}")
print("  => D1's family sits at theta = 1/2 + o(1): it VIOLATES (SQ-U) [x_j >= (1-o(1))e] by exactly 2,")
print("     and (8*(1/2)/9)^(1/3) = (4/9)^(1/3) = %.6f is precisely its claimed constant." % ((4/9)**(1/3)))

print()
print("CHECK A3 -- D1 Prop 3 and model axiom (D) [disjointness: E counts DISTINCT elements]")
for bits in (1024, 4096, 65536):
    n = bits*math.log(2); L = n**(1/3)*math.log(n)**(2/3)
    c = (4.0/9.0)**(1.0/3.0)
    lnQ = c/2*L
    lnAj = 0.5*lnQ + 2*math.log(math.log(n)) + math.log(10*math.sqrt(2))
    ln_ambient = 2*math.log(2) + 2*lnAj          # ln |Z^2 cap box of radius A_j|
    e_multiset = c*L
    print(f"  {bits:6d} bits: ln E(multiset)={e_multiset/L:.5f} L, ln|ambient box|={ln_ambient/L:.5f} L"
          f"  -> duplication factor e^{{{(e_multiset-ln_ambient)/L:.5f} L}}")
print("  => after de-duplication E_distinct <= e^{(c/2+o(1))L} ~ 0.382 L, far below both")
print("     0.96150 L and its own pi(B) ~ e^{(c/2)L}: the de-duplicated family fails (N3^SQ).")

print()
print("CHECK A4 -- sqrt(n ln n) vs L = n^(1/3)(ln n)^(2/3):  is the t>Sigma fallback WEAKER than C1?")
print(f"{'bits':>8} {'L':>12} {'(1/sqrt2)sqrt(n ln n)':>22} {'ratio to 0.96150 L':>20}")
for bits in (1024, 4096, 16384, 65536, 2**20):
    n = bits*math.log(2); L = n**(1/3)*math.log(n)**(2/3)
    f = math.sqrt(n*math.log(n))/math.sqrt(2)
    print(f"{bits:8d} {L:12.3f} {f:22.3f} {f/(0.9615*L):20.3f}")
print("  => sqrt(n ln n)/L = n^(1/6)(ln n)^(-1/6) -> infinity: the t>Sigma fallback is STRONGER,")
print("     not 'far below', the L[1/3] barrier.  STATUS/review note has this backwards.")
