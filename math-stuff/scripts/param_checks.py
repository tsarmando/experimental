#!/usr/bin/env python3
"""Numerical sanity checks of parameter inequalities in the two audited papers.

All quantities are computed in the log domain as functions of Lg = ln N
(so N itself is never formed).  Output: out/param_checks.txt
"""
import math, sys

def lam13(Lg):  # Lambda_{1/3} = (ln N)^{1/3} (ln ln N)^{2/3}
    return Lg ** (1/3) * math.log(Lg) ** (2/3)

def lam23(Lg):
    return Lg ** (2/3) * math.log(Lg) ** (1/3)

def ups(Lg):
    return (Lg / math.log(Lg)) ** (1/3)

out = []
def p(*a):
    out.append(" ".join(str(x) for x in a))

# ---------------------------------------------------------------- L[1/3] paper
p("=== L[1/3] paper ===")
# (D) recursion: T(N) <= Mcap * 2 * T(sqrt(N)/2); exponent ratio < 2^{-1/3}
c_m = 21.15
fix = c_m / (1 - 2 ** (-1/3))
p(f"recursion fixed point c* = 21.15/(1-2^-1/3) = {fix:.3f}  (claimed 104 used, 105 stated)")
p(f"21.15 + 104*2^(-1/3) = {21.15 + 104 * 2 ** (-1/3):.3f} < 104 ? {21.15 + 104 * 2 ** (-1/3) < 104}")
for Lg in [1e3, 1e5, 1e8, 1e12, 1e20]:
    r = lam13(Lg / 2 - math.log(2)) / lam13(Lg)
    p(f"  lnN={Lg:.0e}: Lambda(sqrt(N)/2)/Lambda(N) = {r:.5f} (< 0.7938? {r < 0.7938})")

# (D') acceptance prob of x1,y1 both products of r0 primes from (Q0/2,Q0]
# density of such products at size X ~ Q0^{r0}: approx Z^{r0-1}/r0! * (1/ln2-range) with Z = sum 1/p ~ ln2/lnQ0
p("acceptance exponent (both cofactors), units of Lambda_{1/3}; Mcap budget allows 3.1:")
for Lg in [1e4, 1e6, 1e9, 1e15, 1e30, 1e60]:
    U = ups(Lg); r0 = math.ceil(1.5 * U)
    lnQ0 = Lg / (2 * r0)  # Q0^{2 r0} ~ N
    Z = math.log(2) / lnQ0
    ln_nu = (r0 - 1) * math.log(Z) - math.lgamma(r0 + 1)
    p(f"  lnN={Lg:.0e}: -2 ln(nu)/Lambda = {-2 * ln_nu / lam13(Lg):.3f}")

# Parameter validity thresholds: d = 2 floor(Ups/4)+1 >= 9, d > J+4, G^{d-J-4} > N
def J_of(Lg):
    lnQ0 = Lg / (2 * math.ceil(1.5 * ups(Lg)))
    lnB = 18 * lam13(Lg)
    if lnQ0 <= lnB: return None
    return math.ceil(math.log((lnB + 1) / lnQ0) / math.log(3 / 4))

def valid(Lg):
    U = ups(Lg); d = 2 * math.floor(U / 4) + 1
    J = J_of(Lg)
    if J is None: return False, d, J
    lnG = 3 * lam23(Lg)
    return (J >= 4 and d >= 9 and d > J + 4 and lnG * (d - J - 4) > Lg), d, J

lo, hi = 1e2, 1e30
for _ in range(200):
    mid = math.sqrt(lo * hi)
    if valid(mid)[0]: hi = mid
    else: lo = mid
ok, d, J = valid(hi)
p(f"ParamsValid first holds near ln N ~ {hi:.3e} (d={d}, J={J}); i.e. N has ~{hi/math.log(10):.2e} digits")

# (C) Chebotarev range: need ln x_ch = K_ch ln 2 >= 10*(2d)*(ln|disc L|)^2 with ln|disc L| <= (lnN)^2
# Stark: c_St*(2d)!*ln|disc L| << ln x_ch/20 ; Landau-Page: ln x_ch > 20 (lnN)^2 / c_LP
def cheb_ok(Lg, cLP=0.1, cSt=4.0):
    U = ups(Lg); d = 2 * math.floor(U / 4) + 1
    lnK = (8 / 15) * lam13(Lg)
    ln_lnx = lnK + math.log(math.log(2))
    lo_LO = math.log(10 * 2 * d) + 2 * math.log(Lg ** 2)
    lo_St = math.log(20 * cSt) + math.lgamma(2 * d + 1) + math.log(Lg ** 2)
    lo_LP = math.log(20 / cLP) + 2 * math.log(Lg)
    return ln_lnx, lo_LO, lo_St, lo_LP
p("Lemma 5.1 ranges (log of ln x_ch vs required lower bounds):")
for Lg in [1e4, 1e6, 1e8, 1e10, 1e15, 1e20]:
    a, b, c, e = cheb_ok(Lg)
    p(f"  lnN={Lg:.0e}: ln(ln x)={a:9.1f}  need LO>{b:7.1f} [{a>b}]  Stark>{c:9.1f} [{a>c}]  LP>{e:6.1f} [{a>e}]")
# asymptotic margin of Stark: ln (2d)! / Lambda -> 1/3 vs 8/15
for Lg in [1e6, 1e12, 1e30, 1e100]:
    U = ups(Lg); d = 2 * math.floor(U / 4) + 1
    p(f"  lnN={Lg:.0e}: ln((2d)!)/Lambda = {math.lgamma(2*d+1)/lam13(Lg):.3f} (must stay < 8/15=0.533)")

# (A) Lemma 3.5 admissibility window for u0 and arithmetic of X2 bound
p("Lemma 3.5: admissible u0 window [Ups/30, u_max] where (8 u0 ln y1)^u0 <= L(1/3,0.25):")
for Lg in [1e6, 1e12, 1e30]:
    U = ups(Lg); L = lam13(Lg)
    for lny in [17.8 * L, (1/3) * lam23(Lg)]:
        lo_u, hi_u = 1.0, 10 * U
        for _ in range(200):
            mid = (lo_u + hi_u) / 2
            if mid * math.log(8 * mid * lny) <= 0.25 * L: lo_u = mid
            else: hi_u = mid
        umax = lo_u
        p(f"  lnN={Lg:.0e} ln y1={lny:.3e}: Ups/30={U/30:.1f}  u_max={umax:.1f} (= {umax/U:.3f} Ups)  (window nonempty: {umax >= U/30})")
p(f"X2 relative-error exponent: -3/5 + 1/5 + 0.25 + 0.01 = {-0.6+0.2+0.25+0.01:.2f} (claimed -0.14)")
p(f"F_bad exponent: theta^-2 * (adm) = 1.20 + 0.25 = 1.45 (+o(1)) vs claimed 1.46")
p(f"theta^(-1/u0) at u0 = Ups/30: exp(0.6*30 lnlnN) = (ln N)^18 (claimed <= (ln N)^18): tight equality")

# Node smoothness density per side, -ln(nu)/Lambda, ln X = Lam23*(9+lam/4), ln y = max(9 lam/16, 18) Lam13
p("descent-node density nu1*nu2 exponent (heuristic leading order, claimed nu >= L(1/3,-0.97) each):")
for lamq in [18, 24, 32, 64, 256, 1e3]:
    lnX_over = 9 + lamq / 4
    lny_over = max(9 * lamq / 16, 18)
    expo = (2 / 3) * lnX_over / lny_over
    p(f"  ln q = {lamq}*Lambda: -ln nu/Lambda ~ {expo:.3f}")

# ---------------------------------------------------------------- L[3/4] paper
p("")
p("=== L[3/4] paper ===")
p(f"4 ln 2 = {4*math.log(2):.4f} < 3 : enumeration of U^4 perturbations dominates")
# relation-count feasibility: A * P(both values smooth) >= #ideals
for Lg in [1e10, 1e20, 1e30, 1e40, 1e50, 1e80]:
    lnA = 0.69 * Lg ** 0.44
    u = Lg ** 0.39
    ln_prob = -2 * u * math.log(u)
    ln_need = 0.69 * Lg ** 0.36 + 0.3 * math.log(Lg)
    p(f"  lnN={Lg:.0e}: ln(A*rho^2)={lnA+ln_prob:.3e}  ln(#ideals)={ln_need:.3e}  enough={lnA+ln_prob>ln_need}")
# modulus vs prime range in Sec. 9: ln q_max = 3 L^0.70, ln B = 0.69 L^0.36
for Lg in [1e10, 1e30, 1e80]:
    lnq = 3 * Lg ** 0.70; lnB = 0.69 * Lg ** 0.36
    p(f"  lnN={Lg:.0e}: ln(Qmax)/ln(B) = {lnq/lnB:.3e};  log_{{lnB}}(lnQmax) = {math.log(lnq)/math.log(lnB):.3f}")

open(sys.argv[1] if len(sys.argv) > 1 else "out/param_checks.txt", "w").write("\n".join(out) + "\n")
print("wrote", len(out), "lines")
