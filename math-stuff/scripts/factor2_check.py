"""verify-factor2: arithmetic + closed forms + the alpha<->w collision table."""
import math
from fractions import Fraction as F
cb = lambda x: x**(1/3)
closed = lambda w, a: cb(16.0*w*w*a*a/9.0)   # Lemma 5(2)-w coefficient

print("=== 1. exact arithmetic ===")
for nm, v in [("8/9",F(8,9)),("16/9",F(16,9)),("32/9",F(32,9)),("64/9",F(64,9)),("256/9",F(256,9))]:
    print("  (%6s)^(1/3) = %.6f" % (nm, cb(float(v))))
print("  8/9*4 == 32/9 :", F(8,9)*4 == F(32,9), " | 16/9*4 == 64/9 :", F(16,9)*4 == F(64,9))
print("  2^(2/3) = %.6f ; 2^(2/3)*(64/9)^(1/3) = %.6f vs (256/9)^(1/3) = %.6f"
      % (2**(2/3), 2**(2/3)*cb(64/9), cb(256/9)))

print("\n=== 2. closed form c(w,alpha) = (16 w^2 alpha^2/9)^(1/3) ===")
for nm, w, a in [("C1 w=1 a=1/sqrt2",1,1/math.sqrt(2)),("C1 w=2 a=1/sqrt2",2,1/math.sqrt(2)),
                 ("C2 w=1 a=1",1,1.0),("C2 w=2 a=1",2,1.0),("ctrl w=3 a=1",3,1.0)]:
    print("  %-18s c = %.5f" % (nm, closed(w, a)))
print("  ratio w=2/w=1 = %.6f = 2^(2/3)" % (closed(2,1)/closed(1,1)))

print("\n=== 3. g1 GNFS-shape: beta^3 = 8w^2/9, c = 2beta = (64w^2/9)^(1/3) ===")
for w in (1,2):
    b = (8.0*w*w/9.0)**(1/3)
    print("  w=%d beta=%.6f (= c_barrier(w,1/sqrt2)=%.6f)  c=2beta=%.5f  (64w^2/9)^(1/3)=%.5f"
          % (w, b, closed(w,1/math.sqrt(2)), 2*b, cb(64.0*w*w/9.0)))
print("  barrier/achievable = (1/2)^(2/3) = %.5f  at every w" % (0.5**(2/3)))

print("\n=== 4. alpha<->w non-identifiability: c depends only on the product alpha*w ===")
for a, w in [(1.0,2),(2.0,1),(math.sqrt(2),math.sqrt(2)),(0.5,4),(1/math.sqrt(2),1),(math.sqrt(2),1)]:
    print("  alpha=%.4f w=%.4f  alpha*w=%.4f  c=%.5f" % (a, w, a*w, closed(w,a)))
print("  Lemma 5(2) admits only alpha in (0,1]; R2-A Thm A/B sit at alpha=sqrt(2) (kappa~=1), w=1;")
print("  conjC C1/C2 sit at alpha=1/sqrt2 and 1 (kappa~=1/4), w=1. Factor 4 in c^3 either way.")
