# Independent verification of kzoacn/math's ECDLP L_q[1/2] Lean claim (2026-12-16)

I predicted the formal statement would be weakened or vacuous. **It is not.** Everything below I ran myself.

## What I did
Downloaded `ec-dlog-lean-source.zip` (release `ec-dlog-lean-v1`) into an isolated directory, inspected before
building, installed Lean v4.30.0-rc2 and the pinned Mathlib rev `5450b53e`, and built.

## Results
1. **Builds clean.** `lake build ECSolve` → "Build completed successfully (3706 jobs)."
2. **Zero `sorry`** across 527 Lean files; no custom `axiom` declarations. (My one grep hit was the English
   word "admit" in a doc comment.)
3. **Axioms.** Both headline constants report exactly Lean's three standard axioms:
   `ECSolve.elliptic_discrete_logarithm` and `ECSolve.single_tape` →
   `[propext, Classical.choice, Quot.sound]`.
4. **Statement audit — the part that matters.** I re-typed the claim BY HAND from the abstract (not copied
   from their proof files), in my own namespace, and linked it:
   `theorem link_single : Independent.single := ECSolve.single_tape` →
   `depends on axioms: [propext, Classical.choice, Quot.sound]`.
   So their proof constant inhabits a statement I wrote independently. (My first attempt failed on unresolved
   namespaces — `Primary`, `TM0.Machine`, `halts` — which made my Prop elaborate to garbage; fixing the opens
   resolved it. Worth noting: that failure mode looks exactly like a real mismatch and is not one.)
5. **Modelling layer checked by hand:**
   - encoding is **binary**: `number n = digits n.bits`;
   - input = (p, modulus coefficients), the six Weierstrass coefficients, and P, Q. Nothing else. Their comment:
     *"No input promise about the relation between the two points."* No order, no factorisation, no answer;
   - `CurveInput` = any `Presentation` (prime p, degree, monic irreducible modulus — i.e. **every** explicit
     finite field, `q = p^degree`) + any affine Weierstrass curve + a nonsingularity proof + two points.
     Unrestricted;
   - `halts` counts TM0 transitions "including any preprocessing, construction of auxiliary data and final tape
     cleanup";
   - the rate is genuinely subpolynomial: `∀ ε > 0, t q / q^ε → 0`, so the unquantified `c` does not weaken it.

## What this establishes, and what it does not
**Establishes:** Lean's kernel accepts a proof of exactly that statement, and the statement is the faithful
one. On the specific worry I raised — Lean attached to a weak "∃ c > 0" variant — I was wrong: the
subpolynomial clause carries the weight regardless of c.

**Does NOT establish:** that the *definitions* faithfully model the real problem. I read `CurveInput`,
`Presentation`, `input`, `output`, `halts` and `number` and found them honest, but they are the authors'
definitions and I have not audited every auxiliary notion (e.g. `Rabin.Modulus`, the `Affine`/`Point`
machinery, `BinaryCircle`). A modelling error there would be invisible to the kernel. That is now the only
place a problem could hide, and it is where an expert should look.

**Unchanged caution:** the authors state no part has been both checked and understood by a human, and the same
repo made three extraordinary claims in four days. Machine-checked ≠ true-about-the-world; it means the
informal reading of the formal statement is the remaining risk.

## Bearing on this project
Narrow. Fast ECDLP does not give factoring (ECM needs a *smooth group order*, not a discrete log), and Wall I
is a concrete count over actual group orders, not a generic-group argument. The relevance is methodological
and directional: their "uses point coordinates, so the generic bound does not apply" is a concrete instance of
the escape route our own barriers predict a breakthrough must take.
