import json, sys, math
R = json.load(open(sys.argv[1]))
print(f"{'field':46s} T  n   A     bits  samples hits  S/C    S/Ca   pred=Ca/C alpha | G/CG  G/CGa alpha_gen")
for r in R:
    f = lambda a, b: (r[a] / r[b]) if r[b] > 0 else float('nan')
    al = sum(r['alphas'])
    print(f"{r['family'][:46]:46s} {r['T']} {r['deg']:2d} {r['A']:6d} {r['mean_bits']:5.1f} {r['n']:7d} {r['hits']:5d} {f('S','C'):6.2f} {f('S','Ca'):6.2f} {f("Ca","C"):6.2f} {al:6.2f} | {f('G','CG'):5.2f} {f('G','CGa'):5.2f} {r['alpha_gen']:5.2f}")
