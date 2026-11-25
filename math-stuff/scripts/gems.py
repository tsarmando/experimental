#!/usr/bin/env python3
"""Search for 'gems' of a restricted composition shape: integer polynomials with 2^k distinct
integer roots computed with k multiplication gates (affine combinations with integer constants
free), cf. Borchert-McKenzie-Reinhardt ('Few product gates but many zeroes').
Shape:  y = x^2;  z = y (y - s);  w = z (z - t);  v = w (w - u);  f = (last + c)(last + c')
All roots are +-r with r^2 = a, the a's split into pairs with equal sum s (a + b = s), the
products a*b split into pairs with equal sum, etc. (each level: values pair up with equal sums).
k=3: 4 squares with equal pair sums (two representations of s as sum of two squares).
k=4: 4 representations of s whose products P=u^2 v^2 split into 2 pairs with equal sum.
k=5 (degree 32; open in BMR's general model): 8 representations, P's split into 4 pairs with
equal sum t, the 4 pair-products split into 2 pairs with equal sum.
Usage: gems.py SMAX > out/gems.txt
"""
import sys, math, itertools
from collections import defaultdict

def reps_table(S):
    T = defaultdict(list)
    u = 1
    while 2*u*u < S:
        v = u+1
        while u*u+v*v <= S:
            T[u*u+v*v].append((u, v)); v += 1
        u += 1
    return T

def pairings_equal_sum(vals):
    """all ways to partition list vals (even length) into pairs with a common sum."""
    vals = sorted(vals); n = len(vals)
    out = []
    # common sum must be vals[0] + partner
    for j in range(1, n):
        t = vals[0] + vals[j]
        rest = sorted(vals[1:j] + vals[j+1:])
        ok = True; pairs = [(vals[0], vals[j])]
        while rest:
            a = rest.pop(0)
            if t - a in rest: rest.remove(t - a); pairs.append((a, t - a))
            else: ok = False; break
        if ok: out.append((t, pairs))
    return out

def main():
    S = int(sys.argv[1])
    T = reps_table(S)
    k3 = sum(1 for s, r in T.items() if len(r) >= 2)
    print(f"# s <= {S}: {k3} values with >=2 reps (each gives a 3-gem, degree 8)")
    ex3 = min(s for s, r in T.items() if len(r) >= 2)
    print("# smallest 3-gem: s=%d reps=%s" % (ex3, T[ex3][:2]))
    found4 = []; found5 = []
    many = [(s, r) for s, r in T.items() if len(r) >= 4]
    print(f"# values with >=4 reps: {len(many)}; with >=8 reps: {sum(1 for s,r in many if len(r)>=8)}")
    def two_pairs_equal_sum(vals):
        seen = {}
        for i in range(len(vals)):
            for j in range(i+1, len(vals)):
                t = vals[i]+vals[j]
                if t in seen:
                    k, l = seen[t]
                    if len({i, j, k, l}) == 4: return (i, j, k, l)
                else: seen[t] = (i, j)
        return None
    for s, r in sorted(many):
        P = [(u*v)**2 for u, v in r]
        hit = two_pairs_equal_sum(P)
        if hit: found4.append((s, [r[i] for i in hit]))
        if len(r) >= 8:
            sums = defaultdict(list)
            for i in range(len(P)):
                for j in range(i+1, len(P)): sums[P[i]+P[j]].append((i, j))
            for t, prs in sums.items():
                if len(prs) < 4: continue
                Q = [P[i]*P[j] for i, j in prs]
                hit = two_pairs_equal_sum(Q)
                if hit:
                    found5.append((s, [r[x] for k in hit for x in prs[k]])); break
    print(f"# 4-gems of this shape (degree 16): {len(found4)}")
    for s, q in found4[:5]:
        print("  s=%d roots=+-%s" % (s, sorted(set(x for p in q for x in p))))
    print(f"# 5-gems of this shape (degree 32): {len(found5)}")
    for s, q in found5[:5]:
        print("  s=%d roots=+-%s" % (s, sorted(set(x for p in q for x in p))))

if __name__ == '__main__':
    main()
