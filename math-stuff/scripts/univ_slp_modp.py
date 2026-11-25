#!/usr/bin/env python3
"""Exhaustive search over univariate constant-free SLPs (start {1, x}; ops +,-,*), length <= L,
scored by how well f(a) mod N splits N = pq for random a (the 'roots mod p' route):
   r_p = #{a mod p : f(a) = 0 mod p} / p
   score = mean over pairs p<q of [ r_p (1-r_q) + r_q (1-r_p) ]   (prob. gcd(f(a),N) is p or q)
over a fixed set of primes PR. Polynomials are represented by value vectors on all residues
mod each prime (dedup key). The top polynomials are printed with an expression.
Usage: univ_slp_modp.py L NPROC > out/univ_slp_modp.txt
"""
import sys, itertools
from multiprocessing import Pool

PR = [101, 103, 107, 109, 113, 127, 131, 137, 139, 149]
OFF = []
o = 0
for p in PR: OFF.append(o); o += p
TOT = o
MODS = []
for p in PR: MODS += [p]*p
ONE = tuple([1]*TOT)
X = tuple(a for p in PR for a in range(p))

def op(u, v, k):
    if k == 0: return tuple((a+b) % m for a, b, m in zip(u, v, MODS))
    if k == 1: return tuple((a-b) % m for a, b, m in zip(u, v, MODS))
    return tuple((a*b) % m for a, b, m in zip(u, v, MODS))

SYM = '+-*'

def rates(vec):
    return [vec[OFF[i]:OFF[i]+p].count(0)/p for i, p in enumerate(PR)]

def score(r):
    s = 0; n = 0
    for i in range(len(r)):
        for j in range(i+1, len(r)):
            s += r[i]*(1-r[j]) + r[j]*(1-r[i]); n += 1
    return s/n

def expand(state):
    vals, exprs = state
    out = []
    n = len(vals)
    for i in range(n):
        for j in range(i, n):
            for k in range(3):
                pairs = [(i, j)] if k != 1 else [(i, j), (j, i)]
                for a, b in pairs:
                    v = op(vals[a], vals[b], k)
                    if v in vals: continue
                    out.append((vals+(v,), exprs+(f"({exprs[a]}{SYM[k]}{exprs[b]})",)))
    return out

def last_step(state):
    best = {}
    for vals, exprs in expand(state):
        v = vals[-1]
        r = rates(v)
        sc = score(r)
        key = hash(v)
        if key not in best or len(exprs[-1]) < len(best[key][2]):
            best[key] = (sc, sum(r)/len(r), exprs[-1])
    return best

def main():
    L = int(sys.argv[1]); nproc = int(sys.argv[2])
    frontier = {frozenset([ONE, X]): ((ONE, X), ('1', 'x'))}
    for step in range(1, L):
        new = {}
        for st in frontier.values():
            for vals, exprs in expand(st):
                key = frozenset(vals)
                if key not in new: new[key] = (vals, exprs)
        frontier = new
        print(f"# depth {step}: {len(frontier)} states", flush=True)
    with Pool(nproc) as pool:
        best = {}
        for d in pool.imap_unordered(last_step, list(frontier.values()), chunksize=50):
            for k, t in d.items():
                if k not in best or len(t[2]) < len(best[k][2]): best[k] = t
    print(f"# distinct final polynomials (mod PR): {len(best)}")
    top = sorted(best.values(), key=lambda t: -t[0])[:25]
    print("score  mean_r  expression")
    for sc, mr, e in top:
        print(f"{sc:.4f} {mr:.4f} {e}")
    topr = sorted(best.values(), key=lambda t: -t[1])[:10]
    print("# top by mean root-rate r_p (ignoring separation):")
    for sc, mr, e in topr:
        print(f"{sc:.4f} {mr:.4f} {e}")

if __name__ == '__main__':
    main()
