#!/usr/bin/env python3
"""Exhaustive search of constant-free integer straight-line programs (start {1}, ops +,-,*).

For each length L we enumerate all reachable *sets* of computed values (absolute values,
zero discarded; this loses nothing since |a+-b|, |ab| are determined by |a|,|b| up to the
choice of +/-, and we try both). For each prime bound B we record the minimal L such that
some computed value is
  (any)    a nonzero multiple of B# (product of primes <= B)
  (clean)  a multiple of B# all of whose prime factors are <= B  (what binary-search
           factoring actually needs: no stray large primes)
  (exact)  equal to B#  (tau(B#), cf. Markstrom 2013)
  (fact)   a nonzero multiple of B!  ('ultimate complexity' of B!)
Usage: int_slp_search.py MAXLEN > out/int_slp.txt
"""
import sys, math

def primes_upto(n):
    s = [True]*(n+1); s[0]=s[1]=False
    for i in range(2,int(n**.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return [i for i in range(n+1) if s[i]]

PR = primes_upto(200)

def strip_small(v, B):
    for p in PR:
        if p > B: break
        while v % p == 0: v //= p
    return v

def main():
    L = int(sys.argv[1])
    frontier = {(1,)}
    best_any, best_clean, best_exact, best_fact = {}, {}, {}, {}
    seen_vals = {1: 0}
    for step in range(1, L+1):
        new = set()
        for st in frontier:
            n = len(st)
            for i in range(n):
                a = st[i]
                for j in range(i, n):
                    b = st[j]
                    for v in (a+b, abs(a-b), a*b):
                        if v == 0 or v in st: continue
                        new.add(tuple(sorted(st+(v,))))
                        if v not in seen_vals: seen_vals[v] = step
        frontier = new
        # score values first reached at this step
        for v, s in seen_vals.items():
            if s != step: continue
            prim, fac = 1, 1
            for B in range(2, 200):
                if B in PR_SET: prim *= B
                fac *= B
                if v % prim: break
                best_any.setdefault(B, step)
                if strip_small(v, B) == 1: best_clean.setdefault(B, step)
                if v == prim: best_exact.setdefault(B, step)
                if v % fac == 0: best_fact.setdefault(B, step)
        print(f"# L={step}: states={len(frontier)} distinct values so far={len(seen_vals)}", flush=True)
    print("B  any  clean  exact(tau(B#))  fact(mult of B!)")
    for B in PR:
        if B not in best_any: break
        print(B, best_any.get(B), best_clean.get(B, '>%d'%L), best_exact.get(B, '>%d'%L),
              best_fact.get(B, '>%d'%L))
    # witnesses for the largest B reached
    Bmax = max(best_any)
    prim = math.prod(p for p in PR if p <= Bmax)
    w = sorted((s, v) for v, s in seen_vals.items() if v % prim == 0)[:5]
    print("witnesses for B=%d (step, value):" % Bmax, w)

PR_SET = set(PR)
if __name__ == '__main__':
    main()
