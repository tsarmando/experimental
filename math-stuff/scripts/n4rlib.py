"""Minimal exact-integer toolkit: resultants, HNF, LLL.  No external deps."""
from fractions import Fraction

def bareiss_det(M):
    M = [row[:] for row in M]; n = len(M); sign = 1; prev = 1
    for k in range(n-1):
        if M[k][k] == 0:
            for i in range(k+1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]; sign = -sign; break
            else:
                return 0
        for i in range(k+1, n):
            for j in range(k+1, n):
                M[i][j] = (M[i][j]*M[k][k] - M[i][k]*M[k][j])//prev
        prev = M[k][k]
    return sign*M[n-1][n-1]

def resultant(a, f):
    """Res_x(a,f) for integer coeff lists (index = degree).  Sylvester determinant."""
    a = a[:]; f = f[:]
    while len(a) > 1 and a[-1] == 0: a.pop()
    while len(f) > 1 and f[-1] == 0: f.pop()
    p, q = len(a)-1, len(f)-1
    if p == 0: return a[0]**q
    if q == 0: return f[0]**p
    n = p+q; S = [[0]*n for _ in range(n)]
    for i in range(q):
        for j, c in enumerate(reversed(a)): S[i][i+j] = c
    for i in range(p):
        for j, c in enumerate(reversed(f)): S[q+i][i+j] = c
    return bareiss_det(S)

def hnf_rows(rows, dim):
    """Row-style HNF of the lattice spanned by `rows` in Z^dim; returns list of basis rows."""
    mat = [r[:] for r in rows]; basis = []; col = 0; r0 = 0
    while col < dim and r0 < len(mat):
        piv = None
        for i in range(r0, len(mat)):
            if mat[i][col] != 0: piv = i; break
        if piv is None: col += 1; continue
        mat[r0], mat[piv] = mat[piv], mat[r0]
        changed = True
        while changed:
            changed = False
            for i in range(r0+1, len(mat)):
                if mat[i][col] != 0:
                    qd = mat[i][col]//mat[r0][col]
                    mat[i] = [x - qd*y for x, y in zip(mat[i], mat[r0])]
                    if mat[i][col] != 0:
                        mat[r0], mat[i] = mat[i], mat[r0]; changed = True
        if mat[r0][col] < 0: mat[r0] = [-x for x in mat[r0]]
        r0 += 1; col += 1
    return [r for r in mat[:r0] if any(r)]

def sublattice_det(rows, dim):
    B = hnf_rows(rows, dim)
    if len(B) < dim: return None          # not full rank
    return abs(bareiss_det([r[:dim] for r in B]))

def lll(B, delta=Fraction(99, 100)):
    """LLL on a list of integer row vectors (independent).  Exact rational Gram-Schmidt."""
    B = [list(map(Fraction, b)) for b in B]; n = len(B)
    def gso(B):
        Bs = []; mu = [[Fraction(0)]*n for _ in range(n)]
        for i in range(n):
            v = B[i][:]
            for j in range(i):
                d = sum(x*y for x, y in zip(Bs[j], Bs[j]))
                mu[i][j] = Fraction(0) if d == 0 else sum(x*y for x, y in zip(B[i], Bs[j]))/d
                v = [a - mu[i][j]*b for a, b in zip(v, Bs[j])]
            Bs.append(v)
        return Bs, mu
    Bs, mu = gso(B); k = 1
    while k < n:
        for j in range(k-1, -1, -1):
            if abs(mu[k][j]) > Fraction(1, 2):
                r = int(mu[k][j] + Fraction(1, 2)) if mu[k][j] > 0 else -int(-mu[k][j] + Fraction(1, 2))
                B[k] = [a - r*b for a, b in zip(B[k], B[j])]
                Bs, mu = gso(B)
        nk = sum(x*x for x in Bs[k]); nk1 = sum(x*x for x in Bs[k-1])
        if nk >= (delta - mu[k][k-1]**2)*nk1: k += 1
        else:
            B[k], B[k-1] = B[k-1], B[k]; Bs, mu = gso(B); k = max(k-1, 1)
    return [[int(x) for x in b] for b in B]
