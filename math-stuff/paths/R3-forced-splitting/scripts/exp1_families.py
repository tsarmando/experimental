"""Exp 1: smoothness of values with forced algebraic factorisation vs size-matched baselines.
For each family F(a,b) = prod_i F_i(a,b) we record, over coprime (a,b) with |F| ~ 2^T:
  S  = P(F B-smooth)                       (structured)
  C  = P(random int of size |F| smooth)    (size-matched control, total)
  Cp = P(independent random ints of sizes |F_i| all smooth)  (size-matched control, per piece)
  G  = P(generic irreducible form of same degree, same (a,b), smooth)
  rho(u_total) and prod rho(u_i) averaged over samples.
"""
import sys, math, random, json
from multiprocessing import Pool
from math import gcd
import sympy as sp
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import rho, is_smooth, control, logu, alpha_form

x, y = sp.symbols('x y')
def hom(e, y_):
    q = sp.Poly(e, x); n = q.degree()
    return sp.expand(sum(c * x**m[0] * y_**(n - m[0]) for m, c in q.terms()))
def cyc_pieces(k, sign):
    # a^k - b^k = prod_{d|k} Phi_d(a,b);  a^k + b^k = prod_{d|2k, d∤k} Phi_d
    ds = [d for d in sp.divisors(k)] if sign < 0 else [d for d in sp.divisors(2*k) if k % d]
    return [sp.Poly(hom(sp.cyclotomic_poly(d, x), y) if d > 1 else x - y, x, y) for d in ds]
def P(e): return sp.Poly(sp.expand(e), x, y)
FAMILIES = {}
for k in (2, 3, 4, 6, 8, 12):
    FAMILIES[f'a^{k}-b^{k}'] = cyc_pieces(k, -1)
FAMILIES['Phi12(a,b) (irred)'] = [P(x**4 - x**2*y**2 + y**4)]
FAMILIES['a^6+27b^6 (Aurif)'] = [P(x**2+3*y**2), P(x**2+3*x*y+3*y**2), P(x**2-3*x*y+3*y**2)]
FAMILIES['a^4+4b^4 (Aurif)'] = [P(x**2+2*x*y+2*y**2), P(x**2-2*x*y+2*y**2)]
# generic irreducible controls (Galois group S_n expected): x^n + x y^{n-1} + y^n type
GEN = {}
for n in range(2, 13):
    g = sp.Poly(hom(x**n + x + 1 if n % 3 != 2 else x**n - x - 1, y), x, y)
    assert sp.Poly(g.as_expr().subs(y, 1), x).is_irreducible, n
    GEN[n] = g

def ev(pol, a, b):
    return int(sum(c * a**i * b**j for (i, j), c in pol.terms()))

def coeffs_of(pol):
    n = pol.total_degree(); d = dict(pol.terms())
    return [int(d.get((n - j, j), 0)) for j in range(n + 1)]   # f(x)=F(x,1), high->low
ALPHA = {}
def _alpha(args):
    key, cf, B = args; return key, alpha_form(cf, min(B, 2**14))

def work(args):
    name, T, B, pairs, seed, AL = args
    ALPHA.update(AL)
    rng = random.Random(seed)
    pieces = FAMILIES[name]; deg = sum(p.total_degree() for p in pieces); gen = GEN[deg]
    cnt = dict(n=0, S=0, C=0, Cp=0, G=0, CG=0, Ca=0, Cpa=0, CGa=0, rhoT=0.0, rhoP=0.0, rhoG=0.0, bits=0.0)
    for a, b in pairs:
        vals = [ev(p, a, b) for p in pieces]
        if any(v == 0 for v in vals): continue
        V = 1
        for v in vals: V *= v
        cnt['n'] += 1; cnt['bits'] += math.log2(abs(V))
        cnt['S'] += is_smooth(V, B)
        cnt['C'] += is_smooth(control(V, rng), B)
        cnt['Cp'] += all(is_smooth(control(v, rng), B) for v in vals)
        al = [ALPHA[(name, i)] for i in range(len(vals))]
        cnt['Ca'] += is_smooth(control(int(abs(V) * math.exp(sum(al))), rng), B)
        cnt['Cpa'] += all(is_smooth(control(int(abs(v) * math.exp(q)), rng), B) for v, q in zip(vals, al))
        g = ev(gen, a, b); cnt['CGa'] += is_smooth(control(int(abs(g) * math.exp(ALPHA[('gen', deg)])), rng), B)
        cnt['G'] += is_smooth(g, B); cnt['CG'] += is_smooth(control(g, rng), B)
        cnt['rhoT'] += rho(logu(V, B)); cnt['rhoG'] += rho(logu(g, B))
        pr = 1.0
        for v in vals: pr *= rho(logu(v, B))
        cnt['rhoP'] += pr
    return cnt

def calibrate_A(pieces, T, rng):
    import statistics
    lo, hi = 1.0, 2.0 ** T
    for _ in range(40):
        mid = (lo * hi) ** 0.5; Am = max(2, int(mid)); bits = []
        for _ in range(300):
            a, b = rng.randrange(-Am, Am + 1), rng.randrange(1, Am + 1)
            V = 1
            for p in pieces: V *= ev(p, a, b)
            if V: bits.append(math.log2(abs(V)))
        if statistics.median(bits) < T: lo = mid
        else: hi = mid
    return max(2, int(lo))

def sample_pairs(deg, T, nmax, rng, signed=False, pieces=None):
    A = calibrate_A(pieces, T, rng) if signed else int(2 ** (T / deg))
    if signed:
        out = []
        tot = (2 * A + 1) * A
        if tot <= 3 * nmax:
            return [(a, b) for a in range(-A, A + 1) for b in range(1, A + 1) if gcd(a, b) == 1]
        while len(out) < nmax:
            a, b = rng.randrange(-A, A + 1), rng.randrange(1, A + 1)
            if gcd(a, b) == 1: out.append((a, b))
        return out
    tot = A * A
    if tot <= 3 * nmax:  # enumerate
        out = [(a, b) for a in range(1, A + 1) for b in range(1, A + 1) if gcd(a, b) == 1]
    else:
        out = []
        while len(out) < nmax:
            a, b = rng.randrange(1, A + 1), rng.randrange(1, A + 1)
            if gcd(a, b) == 1: out.append((a, b))
    return out

def run(B, NMAX, Ts, outname, signed=False):
    rng = random.Random(1)
    res = []
    with Pool(20) as pool:
        jobs = [((nm, i), coeffs_of(p), B) for nm, ps in FAMILIES.items() for i, p in enumerate(ps)]
        jobs += [(('gen', n), coeffs_of(g), B) for n, g in GEN.items()]
        AL = dict(pool.map(_alpha, jobs))
        print(json.dumps({str(k): round(v, 3) for k, v in AL.items()}), flush=True)
        for T in Ts:
            for name, pieces in FAMILIES.items():
                deg = sum(p.total_degree() for p in pieces)
                pairs = sample_pairs(deg, T, NMAX, rng, signed, pieces)
                # keep only a>b for a^k-b^k families (avoid sign duplicates / zeros)
                if not signed and name.startswith('a^') and '-' in name: pairs = [(a, b) for a, b in pairs if a > b]
                chunks = [(name, T, B, pairs[i::40], 1000 * T + i, AL) for i in range(40)]
                tot = {}
                for c in pool.map(work, chunks):
                    for kk, vv in c.items(): tot[kk] = tot.get(kk, 0) + vv
                n = tot['n']
                r = dict(family=name, A=max(max(abs(a) for a, b in pairs), max(b for a, b in pairs)), T=T, B=B, deg=deg, npieces=len(pieces), n=n,
                         mean_bits=tot['bits'] / n, alphas=[AL[(name, i)] for i in range(len(pieces))], alpha_gen=AL[('gen', deg)],
                         **{k: tot[k] / n for k in ('S', 'C', 'Cp', 'G', 'CG', 'Ca', 'Cpa', 'CGa', 'rhoT', 'rhoP', 'rhoG')},
                         hits=tot['S'], hitsC=tot['C'], hitsCp=tot['Cp'])
                res.append(r)
                print(json.dumps(r), flush=True)
    import os; json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', outname), 'w'), indent=1)

if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]), (64, 80, 96), sys.argv[3] if len(sys.argv) > 3 else 'exp1.json')
