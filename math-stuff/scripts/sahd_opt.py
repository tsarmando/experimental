"""sa-highdeg: numeric check of the two constants in the honest model M_r^{Q+}.

Honest charge (N5_r):  ln Cost >= (1-o(1)) * sum_i u_i^Q ln u_i^Q,  u_i^Q = q_i/beta_i,
justified because any relation-yielding a has Q_i | N_i(a) != 0 with N_i(a) B_i-smooth,
so the setup hands the algorithm a B_i-smooth value of size >= Q_i for free.

Theorem A (r = 2, all t, all kappa):   with L := n^{1/3}(ln n)^{2/3}, e = y L,
  P := q_1+q_{i*} >= (sqrt2 - 2 alpha) sqrt(e n),  alpha <= (3/4) y^{3/2}  [Lemma 5(2)]
  charge = (P/e) ln(P/e) / L  ->  w/(3 sqrt y),  w = sqrt2 - 1.5 y^{3/2}
  ln Cost / L >= min_y max(y, w(y)/(3 sqrt y)).

Theorem B (t > Sigma, any r):  P >= (t-1)H - o(n) >= n(1-o(1)) and beta_i <= (1+o(1)) ln Cost,
  X := ln Cost satisfies X >= (n/X) ln(n/X);  with X = k sqrt(n ln n), k >= 1/sqrt2.
Also verified: finite-n numeric minimisation, and that real special-q (q_i ~ beta_i) pays nothing.
"""
import math

print("--- Theorem A: r = 2, uniform in t, kappa, degree vector ---")
def A_obj(y):
    w = math.sqrt(2) - 1.5 * y**1.5
    if w <= 0: return y
    return max(y, w / (3 * math.sqrt(y)))
lo, hi = 1e-4, 1.5
best = min(((A_obj(lo + (hi-lo)*i/200000), lo + (hi-lo)*i/200000) for i in range(200001)))
print(f"  min_y max(y, w/(3 sqrt y)) = {best[0]:.6f} at y = {best[1]:.6f}")
print(f"  closed form 2*3^(-4/3)    = {2*3**(-4/3):.6f}")
print(f"  C1 constant (8/9)^(1/3)   = {(8/9)**(1/3):.6f}   (recovered at y where w=0: "
      f"y={(2/3*math.sqrt(2)/ (3**0) )**0 * ((math.sqrt(2)/1.5)**(2/3)):.6f})")
print(f"  sanity: w(y*)=0 at y=(sqrt2/1.5)^(2/3)={(math.sqrt(2)/1.5)**(2/3):.6f} = (8/9)^(1/3)")

print()
print("--- Theorem B: t > Sigma (so (t-1)H >= n - t ln t), any r ---")
# X >= max(e, (P/X) ln(P/X)) with P = n.  Solve X^2 = n ln(n/X).
for nbits in (1024, 4096, 16384, 65536, 2**20):
    n = nbits * math.log(2)
    X = math.sqrt(n * math.log(n))        # start
    for _ in range(300):
        X = math.sqrt(max(1.0, n * math.log(max(1.001, n / X))))
    L = n**(1/3) * math.log(n)**(2/3)
    print(f"  n={n:12.1f} ({nbits:7d} bits):  X_min={X:12.2f} = {X/math.sqrt(n*math.log(n)):.4f}*sqrt(n ln n)"
          f" = {X/L:8.2f} * L   (C1 needs only 0.9615 L = {0.9615*L:.2f})")
print(f"  asymptotic constant 1/sqrt2 = {1/math.sqrt(2):.6f}")

print()
print("--- consistency: the charge is invisible to real algorithms ---")
print("  real special-q lattice sieving: ln Q = beta (one prime of size B) => u^Q = 1,")
print("  rho(1) = 1, charge = exp(u ln u) = exp(0) = 1.  No cost added.")
print("  Coppersmith MNFS (t = 2 <= Sigma, no forced divisor): q_i = 0 => u^Q = 0, charge 1.")
for kap in (1.0, 2.0, 5.0, 20.0, 100.0):
    u = kap
    ch = u*math.log(u) if u >= 2 else 0.0
    print(f"  ln Q / beta = {kap:6.1f} -> charge exp({ch:8.2f})")

print()
print("--- what the artefact needs, in units of beta ---")
# artefact: q_i = d_i ell/t + (t-1)h_i, beta_i = d_i e/t
for (d1, d2) in ((1,2),(2,2),(1,3),(1,5),(3,4)):
    S = d1 + d2
    for t in range(S+1, S+5):
        for nbits in (1024, 65536):
            n = nbits*math.log(2)
            H = n / max(d1, d2)            # minimal admissible by D3 Lemma 1
            ell = t*(t-1)*H/(t-S)
            h1 = 0.0 if d1 < d2 else H     # extremal split
            h2 = H - h1
            q1 = d1*ell/t + (t-1)*h1; q2 = d2*ell/t + (t-1)*h2
            e = 1.0*math.log(n)            # the artefact's claim: poly cost, e = O(log n)
            b1, b2 = d1*e/t, d2*e/t
            uQ = q1/b1 + q2/b2
            print(f"  d=({d1},{d2}) t={t} n={n:8.1f}: (q1+q2)/n={(q1+q2)/n:7.2f} e={e:6.2f} "
                  f"u^Q={uQ:12.1f}  ln(charge)={uQ*math.log(uQ):14.1f}  vs claimed ln Cost={e:.2f}")
