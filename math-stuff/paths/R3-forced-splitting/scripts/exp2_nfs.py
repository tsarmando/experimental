"""Exp 2: NFS-like norms a - b*theta in fields with many subfields (cyclotomic, multiquadratic)
vs generic S_n fields; size-matched and alpha-corrected controls.  Reuses exp1 machinery."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
import exp1_families as E
x, y = E.x, E.y
def form(e): return sp.Poly(E.hom(sp.expand(e), y), x, y)
F = {}
for m in (4, 5, 8, 12, 7, 9, 15, 16, 20, 24, 11, 13, 21, 28, 36, 17, 32, 40, 48, 60):
    F[f'Phi_{m} (n={sp.totient(m)})'] = [form(sp.cyclotomic_poly(m, x))]
F['Q(r2,r3) (n=4)'] = [form(x**4 - 10*x**2 + 1)]
F['Q(r2,r3,r5) (n=8)'] = [form(x**8 - 40*x**6 + 352*x**4 - 960*x**2 + 576)]
F['subfield elt a-b*r3 in Q(z12): N=(a^2-3b^2)^2'] = [form(x**2 - 3), form(x**2 - 3)]
E.FAMILIES.clear(); E.FAMILIES.update(F)
for n in range(13, 17):
    g = form(x**n + x + 1 if n % 3 != 2 else x**n - x - 1)
    assert sp.Poly(g.as_expr().subs(y, 1), x).is_irreducible
    E.GEN[n] = g
if __name__ == '__main__':
    E.run(int(sys.argv[1]), int(sys.argv[2]), tuple(int(t) for t in sys.argv[4].split(",")) if len(sys.argv) > 4 else (64, 96), sys.argv[3], signed=True)
