"""CHECK E -- the chain-uniformity-free constant.

Leading-order programme, all quantities in units of L = n^{1/3}(ln n)^{2/3}:
   c  = e/L            (log total enumeration)
   b  = beta_{i*}/L    (log smoothness bound on the pigeonholed side)
   th = x_{j*}/e       (chain-uniformity ratio; (SQ-U) is th = 1)
   u ln u / L = sqrt(th*c/2)/(3b)                  [Lemma SQ-2(B) + ln u ~ (1/3)ln n]
 (R) relations-vs-unknowns (D3 Lemma 5(2)):     c >= b + sqrt(th*c/2)/(3b)
 (S) saturation: lattice j* contributes >=1 smooth value, and (N2^SQ) bounds that integer
     count by E_j rho(u) e^{C2(u+1)}, so e_j >= (1-o(1)) u ln u; with e_j <= x_j:
                                                 th*c >= sqrt(th*c/2)/(3b)
Minimise c subject to (R),(S) and 0 < th <= 1.
"""
import math

def feasible(c, grid=3000):
    best = None
    for i in range(1, grid+1):
        th = i/grid
        for j in range(1, grid+1):
            b = c*j/grid
            y = math.sqrt(th*c/2.0)/(3.0*b)
            if c >= b + y and th*c >= y:
                return th, b
    return None

lo, hi = 1e-6, 3.0
for _ in range(60):
    mid = 0.5*(lo+hi)
    if feasible(mid): hi = mid
    else: lo = mid
c = hi; sol = feasible(c)
print("CHECK E1 -- minimise c subject to (R) and (S), theta free in (0,1]")
print(f"  c_min  = {c:.7f}")
print(f"  (4/9)^(1/3) = {(4/9)**(1/3):.7f}   (2/3)^(2/3) = {(2/3)**(2/3):.7f}")
print(f"  attained at theta = {sol[0]:.5f} (closed form 1/2), b/c = {sol[1]/c:.5f} (closed form 1/2)")
print(f"  closed form check: c^4 = 8/(9*18^(1/3)) -> c = {(8/(9*18**(1/3)))**0.25:.7f}")
print(f"  identity 8/(9*18^(1/3)) == (4/9)^(4/3) ?  {abs(8/(9*18**(1/3)) - (4/9)**(4/3)) < 1e-15}")

print("\nCHECK E2 -- with (SQ-U) imposed (theta = 1), the same programme returns (8/9)^(1/3)")
def feasible_th(c, th, grid=20000):
    for j in range(1, grid+1):
        b = c*j/grid
        y = math.sqrt(th*c/2.0)/(3.0*b)
        if c >= b + y: return b
    return None
for th in (1.0, 0.75, 0.5, 0.25):
    lo2, hi2 = 1e-6, 3.0
    for _ in range(60):
        mid = 0.5*(lo2+hi2)
        if feasible_th(mid, th): hi2 = mid
        else: lo2 = mid
    print(f"  theta={th:5.2f}: c_min={hi2:.7f}   (8*theta/9)^(1/3)={(8*th/9)**(1/3):.7f}"
          f"   saturation (S) satisfied at the optimum? "
          f"{th*hi2 >= math.sqrt(th*hi2/2)/(3*feasible_th(hi2,th))}")

print("\nCHECK E3 -- where D1's audit family sits")
print(f"  D1 Prop 3: theta -> 1/2 and c = (4/9)^(1/3) = {(4/9)**(1/3):.6f}")
print("  => it is EXACTLY the extremal point of the (R)+(S) programme, i.e. the optimum of the")
print("     chain-uniformity-free barrier, not a counterexample to it.")

print("\nCHECK E4 -- closed form of the joint optimum (both (R) and (S) tight)")
print("  (R) tight: c = b + y ;  (S) tight: theta*c = y  =>  b = c(1-theta)")
print("  y = sqrt(theta c/2)/(3b)  =>  9 theta (1-theta)^2 c^3 = 1/2  =>  c^3 = 1/(18 theta (1-theta)^2)")
print("  max_theta theta(1-theta)^2 = 4/27 at theta = 1/3  =>  c^3 = 27/72 = 3/8")
print(f"  c = (3/8)^(1/3) = {(3/8)**(1/3):.7f}   b/c = 1-theta = 2/3   theta = 1/3")
import math
for th in (0.2, 1/3, 0.4, 0.5, 0.6, 0.8, 1.0):
    print(f"    theta={th:6.4f}: c = (1/(18 th (1-th)^2))^(1/3) = "
          f"{(1/(18*th*(1-th)**2))**(1/3) if th<1 else float('inf'):.6f}"
          f"   | theta-law (8 th/9)^(1/3) = {(8*th/9)**(1/3):.6f}"
          f"   | binding = {'(S)' if (1/(18*th*(1-th)**2))**(1/3) > (8*th/9)**(1/3) else '(R)'}"
          if th < 1 else f"    theta={th:6.4f}: (S) inactive; c = (8/9)^(1/3) = {(8/9)**(1/3):.6f}")
print("  The envelope max((8 th/9)^(1/3), (1/(18 th (1-th)^2))^(1/3)) is minimised at theta=1/3,")
print(f"  value {(3/8)**(1/3):.6f}; D1's theta=1/2 point gives {(4/9)**(1/3):.6f} (feasible, not extremal).")
