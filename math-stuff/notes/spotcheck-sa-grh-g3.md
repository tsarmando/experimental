# Claude spot-check — sa-grh-g3 (does GRH permit α < 1/3): CORRECT; and it found a real defect in our model

Branch prove/sa-grh-g3 @ 14f2eb3. Claude prover; no independent-family check available (agy quota out).
7 GAPs self-listed.

**Answer: no. Dirichlet GRH cannot touch the barrier.** The clean reason, which I accept: GRH supplies
*equidistribution and lower bounds* for smooth-number counts, whereas the barrier needs only an *upper* bound
on a single side, and that direction is unconditional for integers.

**Steps I verified.**
- **Prop 1** (C1/C2 use (N2_r) only for singleton J): matches what I found independently in my round-1
  spot-check ("only single-side smoothness is used"). So the barrier assumes no independence across sides, and
  no cross-side correlation of any origin can affect it. ✓
- **Prop 3 (absorption lemma)** — the important addition. Weakening the axiom by an extra gain exp(G) turns
  Lemma 5's chain into e > ln π(B) + u(ln u − C₂ − 2 − G/u) − C₂. I re-derived this from
  π(B) < E·ρ(u)·e^{C₂(u+1)+G} and ln(1/ρ(u)) > u ln u − 2u: correct. With G = o(u ln u) we get G/u = o(ln u),
  the bracket stays (1−o(1))ln u, and C1/C2 survive **with the same constants**. ✓
- **Consequence:** breaking the barrier requires the smoothness probability to improve from
  exp(−(1+o(1))u ln u) to exp(−o(u ln u)) — a *structural, identity-based* change, not a distributional
  anomaly. This is the third independent route to the same condition (R2-A reached it from the sieve side, P2
  from the small-characteristic side). Convergence of three arguments on one statement is the strongest
  evidence we have for Wall II.
- Corollary 4's absorbed mechanisms (correlation; box-to-subset, O(t); bounded u-shifts, O(ln u); Murphy's α;
  special-q) all give G = o(u ln u). ✓ (Their item 4 carries a GAP: α(F) = O(ln B) is taken from standard
  heuristic accounting, unverified.)
- No GRH-conditional factoring result beats L[1/3]; Kleinjung–Wesolowski is unconditional. (Literature
  judgement, flagged GAP by the agent — treat as unverified.)

**The defect it found in OUR model (GRH-independent, and the honest headline).** M_r as specified **excludes
lattice/special-q sieving with unbounded index**. Extending it (model M_r^Q) gives Prop 5: with
κ = (ln Q_1 + ln Q_{i*})/ℓ, the barrier survives verbatim iff **κ ≤ Σ/t**. For ordinary special-q (κ = 1) the
condition is t ≤ Σ, and at the barrier's own optimum Σ*/t → ∞ (computed: 3.4 at 1024 bits, 11.7 at 65536), so
special-q is asymptotically *strictly harmful* — consistent with it being a practical memory device with no
effect on the exponent. **But for t > Σ the extended bound degenerates and admits a poly(n) artefact.** They
refute it only for t = 3, d₁ = d₂ = 1, via Minkowski's second theorem on a determinant-N lattice. So the model
needs a fourth axiom (N4_r) to exclude high-t artefacts in general. **Our barrier is incomplete until that is
closed** — this is now the main open defect, ahead of the constant gap.
