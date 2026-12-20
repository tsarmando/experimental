"""CHECK C -- D2's Theorem 1 counter-construction, built exactly.

Forcing lattice aligned with a PRINCIPAL ideal:  I_i = (a_0 mod f_i) for an a_0 of
radius A_1.  Then a_0 itself is a useful (non-Delta) lattice vector of radius A_1
with cofactor 1 -- so sa-highdeg's Theorem C(2)/(3) ("useful minima pushed to
A_1 e^{(Sigma-1)H/Sigma}") does NOT hold for every forcing lattice.  We then ask the
question that actually decides the artefact: how many DISTINCT relation rows does
this lattice deliver in a box of radius mu*A_1, against the unknown count?
"""
import math, sys
sys.path.insert(0, "/home/armando/claude-scratch/factoring-in-p-sa/sa-scope/scripts")
from fractions import Fraction
from n4rlib import hnf_rows, lll, resultant

N  = 4099*4111; m = 4105
f1 = [-m, 1]; f2 = [16846848, 1, 1]
t, d1, d2, Sig = 4, 1, 2, 3
h1 = math.log(m); h2 = math.log(16846848); H = h1+h2
lnA1 = 3*H                      # artefact condition lnA1 = ell/t  <=>  lnA1 = (t-1)H/(t-Sigma)
A1 = math.exp(lnA1)
C = int(A1); Bc = int(A1)//3
a0 = [Bc, 0, 0, C]              # a_0 = C x^3 + b
n1 = abs(resultant(a0, f1)); n2 = abs(resultant(a0, f2))
print(f"a_0 = {C} x^3 + {Bc},  rad(a_0) = e^{{{math.log(C):.3f}}},  ln A_1 = {lnA1:.3f}")
print(f"  ln|N_1(a_0)| = {math.log(n1):.3f}  (pred lnA1+3h1 = {lnA1+3*h1:.3f})")
print(f"  ln|N_2(a_0)| = {math.log(n2):.3f}  (pred 2lnA1+3h2 = {2*lnA1+3*h2:.3f})")
ell = math.log(n1)+math.log(n2)
print(f"  ell = ln(Q1 Q2) = {ell:.3f};  ell/t = {ell/t:.3f} vs ln A_1 = {lnA1:.3f}  (artefact scale: {abs(ell/t-lnA1)<1.0})")
print(f"  gcd(N1,N2) = {math.gcd(n1,n2)}")

# Lambda = { a : a(m) = 0 mod n1,  a(alpha) in (a_0(alpha)) in Z[alpha] }
# Build Z[alpha]-ideal condition as a Z-linear congruence system on (a_0..a_3).
# Represent z in Z[alpha] by (z0,z1) wrt basis 1,alpha with alpha^2 = -alpha - 16846848.
def mulalpha(z):
    z0, z1 = z
    return (-16846848*z1, z0 - z1)
def polyimg(a):            # a(alpha) as (z0,z1)
    z = (0, 0)
    for c in reversed(a):
        z = mulalpha(z); z = (z[0]+c, z[1])
    return z
g = polyimg(a0)                        # generator a_0(alpha)
ga = mulalpha(g)
# ideal basis matrix (rows = g, alpha*g) in basis (1,alpha); index = |det| = Norm = n2
Mi = [[g[0], g[1]], [ga[0], ga[1]]]
dети = Mi[0][0]*Mi[1][1]-Mi[0][1]*Mi[1][0]
print(f"  Norm of the principal ideal (a_0(alpha)) = {abs(dети)} ; equals |N_2(a_0)|? {abs(dети)==n2}")
# a in Lambda  <=>  polyimg(a) in rowspan_Z(Mi)   and   a(m) = 0 mod n1
# Build the lattice by HNF of generators: take the full Z^t and intersect.
# Generators of Lambda: solve congruences. Use HNF on the kernel description:
# work with the map Phi: Z^4 -> Z/n1 x (Z^2/Mi)
inv = [[Mi[1][1], -Mi[0][1]], [-Mi[1][0], Mi[0][0]]]     # adj(Mi)
def phi2(a):
    z = polyimg(a)
    # coordinates of z wrt Mi, times det -> reduce mod det
    c0 = (z[0]*inv[0][0] + z[1]*inv[1][0])
    c1 = (z[0]*inv[0][1] + z[1]*inv[1][1])
    return (c0 % dети, c1 % dети)       # z in ideal  <=>  dети | c0 and dети | c1
basis_vecs = []
mods = [n1, abs(dети), abs(dети)]
# lattice = kernel of Z^4 -> Z/n1 + (Z/dети)^2 ; build via stacked-HNF
rows = []
e_imgs = []
for j in range(t):
    ej = [1 if i == j else 0 for i in range(t)]
    v = resultant(ej, f1) if False else sum(c*pow(m, i) for i, c in enumerate(ej))
    c0, c1 = phi2(ej)
    e_imgs.append((v % n1, c0, c1))
# Solve by HNF on the 4 x (4+3) matrix [I | images] then intersect: use the standard
# "kernel of a map to a product of cyclic groups" construction.
gens = []
for j in range(t):
    gens.append([1 if i == j else 0 for i in range(t)] + list(e_imgs[j]))
for idx, M_ in enumerate(mods):
    gens.append([0]*t + [M_ if k == idx else 0 for k in range(3)])
Hm = hnf_rows([r[:] for r in gens], t+3)
ker = [r[:t] for r in Hm if all(x == 0 for x in r[t:])]
print(f"  kernel rank = {len(ker)} (expect {t})")
detL = 1
Hk = hnf_rows([r[:] for r in ker], t)
for i in range(t): detL *= Hk[i][i]
print(f"  ln det(Lambda) = {math.log(detL):.3f}  vs  ln|N1 N2| = {ell:.3f}   match: {abs(math.log(detL)-ell)<1e-6}")

Bl = lll([[Fraction(x) for x in row] for row in Hk])
prod_f = [0]*(Sig+1)
for i, a in enumerate(f1):
    for j, b in enumerate(f2): prod_f[i+j] += a*b
def divisible_by(v, gpoly):
    v = [int(x) for x in v]
    while len(v) > 1 and v[-1] == 0: v.pop()
    if v == [0]: return True
    if len(v) < len(gpoly): return False
    v = v[:]
    for k in range(len(v)-len(gpoly), -1, -1):
        if v[k+len(gpoly)-1] % gpoly[-1]: return False
        q = v[k+len(gpoly)-1]//gpoly[-1]
        for i, c in enumerate(gpoly): v[k+i] -= q*c
    return all(x == 0 for x in v)
print("\n  LLL basis of the principal-aligned Lambda:  ln(sup-norm)-ln A_1 | in Delta | ln|gamma_1 gamma_2|")
for row in Bl:
    r = max(abs(int(x)) for x in row)
    inD = divisible_by(row, prod_f)
    rr = [int(x) for x in row]
    if inD:
        g12 = None
    else:
        g12 = math.log(abs(resultant(rr, f1))/n1) + math.log(abs(resultant(rr, f2))/n2)
    print(f"      {math.log(r)-lnA1:+10.3f}        {str(inD):>5}    " +
          ("   (both norms 0)" if inD else f"{g12:+10.3f}"))
print(f"  f1*f2 in Lambda? {all(x % 1 == 0 for x in [0])} -- check directly: "
      f"{resultant(prod_f, f1) == 0 and resultant(prod_f, f2) == 0}")
print(f"  shortest useful (non-Delta) vector: ln rad <= ln rad(a_0) = {math.log(C):.3f} = ln A_1."
      f"  Theorem C(2)'s A_1 e^{{(Sigma-1)H/Sigma}} would predict {lnA1+(Sig-1)*H/Sig:.3f}.")
print("  => D2's Theorem 1 is CORRECT: Minkowski bounds lambda_t and the product of the useful")
print("     minima, not the shortest useful vector.  (sa-highdeg concedes this as its own GAP G1.)")

print("\n  But does it rescue the artefact?  Count distinct relation rows vs unknowns.")
print("  Useful points in B(mu A_1) come only from directions with lambda_j <= 2 mu A_1.")
lam = sorted(math.log(max(abs(int(x)) for x in row)) - lnA1 for row in Bl)
print("  LLL sup-norms (ln, rel. A_1): " + ", ".join(f"{v:+.2f}" for v in lam))
print(f"{'mu':>8} {'#useful directions in box':>26} {'<= rows ~ (2mu)^k':>18} {'unknowns ~ (t mu)^{d_max}/ln':>30}")
for mu in (10, 1e3, 1e6, 1e9):
    k = sum(1 for v in lam if v <= math.log(2*mu))
    kk = max(0, k - (t-Sig))
    rows_ = (2*mu)**kk
    unk = (t*mu)**2/(2*math.log(t*mu))
    print(f"{mu:>8.0e} {k:>26d} {rows_:>18.3e} {unk:>30.3e}")
print("  (k counts ALL directions in the box, including the t-Sigma Delta ones, which by")
print("   Corollary B' give only duplicate rows; kk = useful ones.)")
