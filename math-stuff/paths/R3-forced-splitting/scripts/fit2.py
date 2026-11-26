"""Weighted fit of ln(S/Ca) (alpha-corrected residual) and ln(S/C) vs degree n, cyclotomic+multiquadratic fields."""
import json, sys, math, os
import numpy as np
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out')
for fn in ('exp2.json', 'exp2_B20.json'):
    for T in sorted({r['T'] for r in json.load(open(os.path.join(OUT, fn)))}):
        R = [r for r in json.load(open(os.path.join(OUT, fn))) if r['T'] == T and 'subfield' not in r['family'] and r['hits'] >= 20 and r['Ca'] > 0 and r['C'] > 0]
        if len(R) < 4: continue
        n = np.array([r['deg'] for r in R]); w = np.array([r['hits'] for r in R], float)
        ya = np.array([math.log(r['S'] / r['Ca']) for r in R]); yc = np.array([math.log(r['S'] / r['C']) for r in R])
        pa = np.polyfit(n, ya, 1, w=np.sqrt(w)); pc = np.polyfit(n, yc, 1, w=np.sqrt(w))
        print(f"{fn} T={T} B=2^{int(math.log2(R[0]['B']))} fields={len(R)}: ln(S/Ca) = {pa[1]:+.3f} {pa[0]:+.4f}*n ; ln(S/C) = {pc[1]:+.3f} {pc[0]:+.4f}*n ; weighted mean ln(S/Ca)={np.average(ya, weights=w):+.3f}")
