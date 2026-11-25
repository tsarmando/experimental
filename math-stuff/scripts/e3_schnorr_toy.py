"""E3: toy replication of Schnorr's prime-number-lattice CVP relation search (cf. Ducas 2021 experiments).
Lattice rows: b_i = (0..f(i)..0, round(W*ln p_i)), f = random permutation of ceil(i/2), W = N^c.
Target t = (0..0, round(W*ln N)). CVP solution e gives u=prod_{e_i>0} p_i^e_i, v=prod_{e_i<0} p_i^-e_i,
u ~ v N; relation ('sm-pair') if u - vN is nonzero and p_n-smooth.
We count distinct sm-pairs found over T randomized trials vs. n+1 needed for a factoring matrix.
"""
import sys, random, math
from fpylll import IntegerMatrix, LLL, BKZ, CVP
from sympy import prime, nextprime

def smooth(m, P):
    m = abs(m)
    if m == 0: return False
    for p in P:
        while m % p == 0: m //= p
    return m == 1

def run(nbits, n, c, T, seed=1):
    rnd = random.Random(seed)
    p = nextprime(rnd.getrandbits(nbits//2) | 1 << (nbits//2-1))
    q = nextprime(rnd.getrandbits(nbits//2) | 1 << (nbits//2-1))
    N = p*q
    P = [prime(i) for i in range(1, n+1)]
    W = N**c
    rels = set(); cvp_hits = 0; tried = 0; sizes = []; hits = 0
    for trial in range(T):
        f = [math.ceil(i/2) for i in range(1, n+1)]; rnd.shuffle(f)
        B = IntegerMatrix(n, n+1)
        for i in range(n):
            B[i, i] = f[i]
            B[i, n] = round(W*math.log(P[i]))
        B = BKZ.reduction(B, BKZ.Param(block_size=min(20, n)))
        t = [0]*n + [round(W*math.log(N))]
        v_ = CVP.closest_vector(B, t)
        # recover e: first n coords are f(i)*e_i
        # (coords are permuted by reduction only as combos; closest_vector returns lattice vector)
        e = [v_[i] // f[i] for i in range(n)]
        u = 1; v = 1
        for pi, ei in zip(P, e):
            if ei > 0: u *= pi**ei
            elif ei < 0: v *= pi**(-ei)
        tried += 1
        r = u - v*N
        if r: sizes.append(abs(r).bit_length())
        if smooth(r, P) and math.gcd(u*v, N) == 1:
            rels.add((u, v)); hits += 1
    # baseline: empirical smoothness prob of random ints with same bit-lengths
    base = 0.0
    for b in sizes:
        cnt = sum(smooth(rnd.getrandbits(b) | 1 << (b-1), P) for _ in range(200))
        base += cnt/200
    mean = sum(sizes)/max(1,len(sizes))
    return N, len(rels), tried, hits, base, mean

if __name__ == '__main__':
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    print("nbits n c trials hits distinct_sm_pairs expected_if_random(same |u-vN| sizes) mean_log2|u-vN| needed(n+1)")
    for nbits in [32, 40, 48, 56, 64]:
        for n in [20, 30]:
            for c in [0.5, 1.0, 1.5]:
                N, k, tr, h, base, mean = run(nbits, n, c, T)
                print(f"{nbits} {n} {c} {tr} {h} {k} {base:.1f} {mean:.1f} {n+1}", flush=True)
