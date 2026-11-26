import json, sys, math
R = json.load(open(sys.argv[1]))
print(f"{'family':20s} T  bits   n      hits  S/Ca(tot)  S/Cpa(pieces) S/Cp  ln(rhoP/rhoT) G/CGa")
for r in R:
    f = lambda a, b: (r[a] / r[b]) if r[b] > 0 else float('nan')
    print(f"{r['family']:20s} {r['T']} {r['mean_bits']:5.1f} {r['n']:7d} {r['hits']:6d} {f('S','Ca'):9.2f} {f('S','Cpa'):9.3f} {f('S','Cp'):9.3f} {math.log(r['rhoP']/r['rhoT']):9.2f} {f('G','CGa'):6.2f}")
