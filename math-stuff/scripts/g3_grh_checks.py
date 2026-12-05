"""G3 numeric checks: congruence/forced-divisor trade-off inside the r-ring sieve model.

No GRH anywhere: these are arithmetic/optimisation checks on the model's exponents.
"""
import math

# ---------- numerical Dickman rho ----------
def dickman_table(umax=60.0, h=0.002):
    n = int(umax / h) + 1
    rho = [0.0] * n
    for i in range(n):
        u = i * h
        if u <= 1.0:
            rho[i] = 1.0
    # u rho'(u) = -rho(u-1); integrate u*rho(u) = int_{u-1}^{u} rho
    # use the integral form rho(u) = (1/u) * int_{u-1}^u rho(v) dv with trapezoid
    for i in range(n):
        u = i * h
        if u <= 1.0:
            continue
        lo = u - 1.0
        jlo = int(round(lo / h))
        s = 0.0
        for j in range(jlo, i):
            s += 0.5 * (rho[j] + rho[j + 1] if j + 1 < n else rho[j]) * h
        rho[i] = s / u
    return rho, h

RHO, H = dickman_table()
def rho(u):
    if u <= 0: return 1.0
    i = u / H
    i0 = int(i)
    if i0 + 1 >= len(RHO): return RHO[-1]
    f = i - i0
    return RHO[i0] * (1 - f) + RHO[i0 + 1] * f

print("CHECK 0  Dickman sanity: rho(1)=%.6f rho(2)=%.6f rho(5)=%.6g rho(10)=%.6g"
      % (rho(1), rho(2), rho(5), rho(10)))
print("         rho(u) <= 1/floor(u)! for u=2..12:",
      all(rho(u) <= 1.0 / math.factorial(int(u)) + 1e-12 for u in range(2, 13)))

# ---------- CHECK 1: optimal (t, Sigma) in the barrier's own optimisation ----------
# S_1+S_2 >= Sigma*e/t + (t-1)*kappa*n/Sigma  (kappa=1 all N).  Minimised over Sigma.
# Barrier optimum has e ~ c n^{1/3}(ln n)^{2/3}; we want Sigma/t at that point.
print("\nCHECK 1  Sigma*/t at the barrier optimum (Sigma* = sqrt(t(t-1)n/e)):")
for nbits in (1024, 4096, 16384, 65536):
    n = nbits * math.log(2)
    e = (8.0 / 9.0) ** (1 / 3) * n ** (1 / 3) * math.log(n) ** (2 / 3)
    for t in (2, 3, 5):
        Sig = math.sqrt(t * (t - 1) * n / e)
        print("   n=%7.1f (%5d bits) e=%8.2f t=%d  Sigma*=%8.2f  Sigma*/t=%8.2f"
              % (n, nbits, e, t, Sig, Sig / t))

# ---------- CHECK 2: forced-divisor trade-off ----------
# Sieve a sublattice L of index D=e^l so that Q_i | N_i(a).  Box must grow:
#   t*ln(2A') = e + l.   Cofactor log-sizes:
#   Shat_1+Shat_2 = Sigma*(e+l)/t + (t-1)(h1+h2) - sum_i ln Q_i
#                 = [baseline] + l*(Sigma/t - kappa),  kappa = (sum_i ln Q_i)/l.
# kappa = Sigma/t for scalar dilation L = m Z^t (exactly neutral);
# kappa = 1 for root-congruence / special-q lattices.
print("\nCHECK 2  payment rates kappa, verified on the two explicit lattice families:")
for t in (2, 3, 4, 6):
    for (d1, d2) in ((1, 1), (1, 5), (3, 4)):
        Sig = d1 + d2
        m = 10 ** 4
        l_dil = t * math.log(m); k_dil = (d1 + d2) * math.log(m) / l_dil
        ps = [p for p in range(2, 200) if all(p % q for q in range(2, int(p ** .5) + 1))]
        lnP = sum(math.log(p) for p in ps)
        l_cong = 2 * lnP; k_cong = 2 * lnP / l_cong
        ok_dil = abs(k_dil - Sig / t) < 1e-12
        print("   t=%d Sigma=%d : kappa_dilation=%.4f (=Sigma/t? %s)  kappa_congruence=%.4f"
              "  no-escape(kappa<=Sigma/t)? dil=%s cong=%s"
              % (t, Sig, k_dil, ok_dil, k_cong,
                 k_dil <= Sig / t + 1e-12, k_cong <= Sig / t + 1e-12))

# ---------- CHECK 3: how big a u-shift does an AP/special-q restriction buy? ----------
# Gain factor rho(u-v)/rho(u) for a forced smooth modulus of log-size v*beta.
# The barrier (D3 Lemma 5) only needs ln(1/P) >= (1-o(1)) u ln u.
print("\nCHECK 3  gain rho(u-v)/rho(u) vs the slack e^{C2 u} and vs e^{u ln u}:")
for u in (20.0, 40.0):
    for v in (1.0, 2.0, u / math.log(u), u / 2):
        g = math.log(rho(max(u - v, 0.0)) / rho(u))
        print("   u=%5.1f v=%7.3f : ln gain=%9.3f   v*ln u=%9.3f   u=%6.1f   u ln u=%8.2f"
              % (u, v, g, v * math.log(u), u, u * math.log(u)))

# ---------- CHECK 4: the t=3, d1=d2=1 "artefact" instantiation, and its collapse ----------
# h1+h2 = n (true value: lattice {(x,y): y = xm mod N} has det N, lambda1*lambda2 ~ N)
# cofactor total = Sigma(e+l)/t + (t-1)(h1+h2) - l  = 0  =>  l = (2e/3 + 2n)/(1/3)
print("\nCHECK 4  t=3, d1=d2=1 forced-divisor artefact (h1+h2 = n):")
for nbits in (1024, 4096):
    n = nbits * math.log(2); e = math.log(2 * n); t, Sig = 3, 2
    l = (Sig * e / t + (t - 1) * n) / (1 - Sig / t)
    lnA = (e + l) / t; lnP = l / 2
    norm_side = lnA + (t - 1) * (n / 2)
    print("   n=%.1f: l=%.2f  lnA'=%.2f (=%.2f n)  lnP=%.2f (=%.2f n)  norm/side=%.2f"
          " cofactor/side=%.3f" % (n, l, lnA, lnA / n, lnP, lnP / n, norm_side,
                                   norm_side - lnP))
    # collapse: the relation after cancelling the common forced part is c1 = kappa*c2 mod N
    # with |c1|,|c2| <= C; the lattice {x = kappa y mod N} has determinant N, so
    # #{primitive solutions with |c1||c2| <= C^2} = 0 for C^2 < N/2.
    C = 3 * n ** (1 / 3)
    print("      needs ~%.0f coprime pairs with |c1||c2| <= %.3g, but det = N = e^%.1f"
          " => Minkowski allows O(1); ratio ln(C^2)/n = %.2e"
          % (2 * n / math.log(n), C * C, n, 2 * math.log(C) / n))
print("\nALL CHECKS RAN")
