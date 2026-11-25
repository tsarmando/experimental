#!/usr/bin/env python3
"""R2-B: exhaustive univariate SLPs (start {1, x}; ops +,-,*), length <= L.
For each distinct final polynomial f (up to sign) compute:
  r(f)  = # distinct Q-irreducible nonconstant factors
  Z(f)  = # distinct integer roots
  dens  = mean over primes p in PR of n_f(p)/p   (n_f(p) = # roots in F_p; p if f == 0 mod p)
  avgn  = mean over primes of n_f(p)  (Chebotarev/Burnside limit would be r(f) for large p)
Report maxima per length and the polynomials achieving them.
Usage: r2b_slp_factors.py L PLO PHI NPRIMES"""
import sys, flint
from flint import fmpz_poly, nmod_poly

def primes_in(lo, hi):
    out = []
    for n in range(lo, hi):
        if n > 1 and all(n % d for d in range(2, int(n**.5)+1)): out.append(n)
    return out

def nroots(coeffs, p):
    f = nmod_poly([c % p for c in coeffs], p)
    if f.is_zero(): return p
    if f.degree() == 0: return 0
    x = nmod_poly([0, 1], p)
    g = pow(x, p, f) - x  # x^p - x mod f
    return f.gcd(g).degree() if not g.is_zero() else f.degree()

def nroots_distinct(coeffs, p):
    # number of distinct roots in F_p = deg gcd(f, x^p - x)
    return nroots(coeffs, p)

def main():
    L = int(sys.argv[1]); plo, phi, npr = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    PR = primes_in(plo, phi)[:npr]
    one = fmpz_poly([1]); x = fmpz_poly([0, 1])
    frontier = {frozenset([one.coeffs().__repr__(), x.coeffs().__repr__()]): ((one, x), ('1', 'x'))}
    finals = {}  # key -> (len, expr, poly)
    def key(p):
        c = p.coeffs()
        if c and c[-1] < 0: c = [-a for a in c]
        return tuple(int(a) for a in c)
    for step in range(1, L+1):
        new = {}
        for vals, exprs in frontier.values():
            n = len(vals)
            seen = set(key(v) for v in vals)
            for i in range(n):
                for j in range(i, n):
                    for k in range(3):
                        pairs = [(i, j)] if k != 1 else [(i, j), (j, i)]
                        for a, b in pairs:
                            v = vals[a] + vals[b] if k == 0 else (vals[a] - vals[b] if k == 1 else vals[a] * vals[b])
                            kv = key(v)
                            if kv in seen or not kv: continue
                            e = f"({exprs[a]}{'+-*'[k]}{exprs[b]})"
                            if kv not in finals: finals[kv] = (step, e, v)
                            if step < L:
                                sk = frozenset(seen | {kv})
                                if sk not in new: new[sk] = (vals + (v,), exprs + (e,))
        frontier = new
        print(f"# length {step}: states {len(frontier)}, distinct polys so far {len(finals)}", flush=True)
    rows = []
    for kv, (ln, e, v) in finals.items():
        if v.degree() <= 0:
            r = 0; Z = 0
        else:
            c, fac = v.factor()
            r = len(fac)
            Z = sum(1 for g, m in fac if g.degree() == 1 and abs(int(g.coeffs()[1])) == 1)
        coeffs = [int(a) for a in v.coeffs()]
        ns = [nroots(coeffs, p) for p in PR]
        dens = sum(n/p for n, p in zip(ns, PR))/len(PR)
        avgn = sum(ns)/len(ns)
        rows.append((ln, r, Z, dens, avgn, v.degree(), e))
    print(f"# primes: {len(PR)} in [{PR[0]},{PR[-1]}]")
    for ln in range(1, L+1):
        R = [t for t in rows if t[0] == ln]
        if not R: continue
        mr = max(t[1] for t in R); mz = max(t[2] for t in R)
        nc = [t for t in R if t[5] > 0]
        md = max(t[3] for t in nc); ma = max(t[4] for t in nc)
        print(f"\n## exact length {ln}: {len(R)} polys; max r={mr}, max Z={mz}, max nonconst dens={md:.4f}, max nonconst avg#roots={ma:.2f}")
        for lab, idx in (("r", 1), ("Z", 2), ("dens(nonconst)", 3), ("avgroots(nonconst)", 4)):
            pool = nc if idx >= 3 else R
            top = sorted(pool, key=lambda t: (-t[idx], t[5]))[:5]
            for t in top:
                print(f"  top-{lab}: r={t[1]} Z={t[2]} dens={t[3]:.4f} avgn={t[4]:.2f} deg={t[5]} f={t[6]}")
        cs = [t for t in R if t[5] <= 0]
        if cs:
            t = max(cs, key=lambda t: t[3])
            print(f"  best constant: dens={t[3]:.4f} f={t[6]}")
    # correlation of r with avg #roots
    import statistics
    nc = [t for t in rows if t[5] > 0]
    print("\n# mean avg#roots by r (nonconstant, all lengths); Burnside limit predicts avg#roots -> r")
    byr = {}
    for t in nc: byr.setdefault(t[1], []).append(t[4])
    for r in sorted(byr): print(f"  r={r}: n={len(byr[r])} mean avgn={statistics.mean(byr[r]):.3f}")

main()
