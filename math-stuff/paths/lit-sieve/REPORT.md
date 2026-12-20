# lit-sieve — Literature orientation for Wall II (the NFS smoothness-sieve barrier)

**Purpose.** This is a *literature orientation* check, not a novelty defence. The repo publishes Wall II as an
honest knowledge dump with no novelty claims. The job here is to let a future reader see what is already
known and how these notes sit against it. **Several of the project's results turn out to be already in the
literature. That is recorded below as a success, with citations.**

Scope checked: STATUS.md (Wall II scope statement), `notes/review-R2-A.md`, `notes/spotcheck-conjC-r1.md`,
`notes/spotcheck-sa-conjC-la.md`, `notes/spotcheck-sa-scope.md`, `paths/R2-A-nfs-barrier/REPORT.md` §1–§2.

Method: WebSearch + direct retrieval of primary PDFs (curl + pdftotext) where possible. **No citation below
was written from memory.** Every reference marked KNOWN was either read directly or confirmed from
publisher/Crossref metadata; anything I could not read is flagged explicitly.

---

## 1. Summary table

| # | Claim | Status | Primary citation |
|---|-------|--------|------------------|
| 1a | A lower bound for NFS-type smoothness sieves, constant `(32/9)^{1/3}` | **KNOWN (abstract read; full text not obtained)** | Zhu, Lv & Liu, *On the complexity formulae of the number field sieve and its variants*, Designs Codes Cryptogr. **94**(3) (2026; online 2025), DOI 10.1007/s10623-025-01788-5 |
| 1b | "L[1/3] is optimal for NFS-like algorithms" as an unconditional theorem | **NOT FOUND** | — (search terms that failed listed in §2.1) |
| 1c | Unconditional lower bound in *a* model of index calculus | **KNOWN, but a different model and a different exponent (L[1/2], DL not factoring)** | Corrigan-Gibbs, Henzinger & Wu, *The Structured Generic-Group Model*, IACR ePrint 2026/384 (EUROCRYPT), Cor. 5.3 / Cor. 5.5 |
| 1d | Croot–Granville–Pemantle–Tetali reference exists | **KNOWN — reference verified exactly; but it proves something narrower than the notes imply** | Croot, Granville, Pemantle & Tetali, *On sharp transitions in making squares*, Ann. of Math. **175** (2012), no. 3, 1507–1550, DOI 10.4007/annals.2012.175.3.10 |
| 2 | Resultant/height obstruction `d_2 h_1 + d_1 h_2 >= log N` | **KNOWN — standard, and written down (not folklore-only). Not in Murphy.** | Coxon, arXiv:1109.6398 §2.1.2 ineq. (2.1) + Lemma 2.2; Coxon, arXiv:1412.6011 Lemma 3.1 |
| 3 | `((92+26*sqrt 13)/27)^{1/3} = 1.9018836` is Coppersmith's MNFS constant | **KNOWN — closed form *and* attribution in print since 1993. Project's UNVERIFIED flag can be cleared.** | Buhler, H. W. Lenstra & Pomerance, in LNM 1554 (1993), p. 52; A. K. Lenstra, H. W. Lenstra, Manasse & Pollard, same vol., p. 41 |
| 4a | Murphy's alpha | **KNOWN** | Murphy, PhD thesis, ANU 1999, §3.2.3, pp. 48–50 |
| 4b | alpha made rigorous (small alpha ⇒ more smooth values) | **KNOWN** | Barbulescu & Lachand, Math. Comp. **86** (2017), 397–418, DOI 10.1090/mcom/3112, Thm 4.2 |
| 4c | "root properties shift effective norm size by `O(log B)`" | **PARTIALLY KNOWN — the shift is standard; the `O(log B)` *bound* is nowhere stated** | (project's own Mertens corollary; cite as such) |
| 5a | Pollard's lattice sieve; special-q does not change the exponent | **KNOWN, and the log-factor-only claim is explicit in print** | Pollard, *The lattice sieve*, LNM 1554 (1993), pp. 43–49; Bernstein & A. K. Lenstra, same vol., pp. 103–126, §6.5 |
| 5b | Franke–Kleinjung, *Continued fractions and lattice sieving* | **PARTIALLY KNOWN — exists, widely cited, no retrievable copy found** | Franke & Kleinjung, Workshop record of SHARCS 2005 (canonical URL dead; no Archive snapshot) |

---

## 2. Claim-by-claim

### 2.1 A lower bound for NFS-type smoothness sieves

**(a) There is already a published lower bound for NFS *and all its variants*, at the same constant as
R2-A's Theorem A.**

> Yuqing Zhu, Chang Lv, Jiqiang Liu, *On the complexity formulae of the number field sieve and its
> variants*, **Designs, Codes and Cryptography 94(3)** (print 2026, online 2025), DOI
> `10.1007/s10623-025-01788-5`.

Its abstract states (rendered consistently across two independent search retrievals; the paper itself is
paywalled and Springer blocks automated retrieval, so **I read the abstract and summary snippets, not the
proof**):

> "By utilizing the formulae, we establish the lower bounds of the complexities of NFS and all its variants,
> which are proved to be not lower than L(1/3, ∛(32/9))."

and, per the same snippets, the argument rests on the size of the sieving space being at least the number of
required relations, with the same reasoning extended to the function field sieve.

**This is the single most important item in this report.** `(32/9)^{1/3}` is *exactly* the constant of
`paths/R2-A-nfs-barrier/REPORT.md` Theorem A, and "sieving space >= relations needed" is exactly the repo's
(N3). A future reader must be pointed at this paper before reading Wall II. What I could **not** check:
whether their model is comparable to M_r (number of rings, skew, adaptivity, per-side bounds), whether their
bound is conditional on a Dickman-type heuristic as the repo's is, and whether their derivation has the
repo's (N1)/(N2) structure. **Action for the repo: obtain the full text and compare models before any
public write-up.** Until then the honest statement is "a published lower bound of the same shape and the
same constant exists; we have not compared the models."

**(b) "L[1/3] is optimal for NFS-like algorithms" as a theorem: NOT FOUND.** Terms tried that returned
nothing relevant: `"lower bound" "number field sieve" optimality of L[1/3]`; `model of factoring algorithms
lower bound`; `"index calculus" lower bound smoothness model proof`; `"no better than" OR "cannot be
improved" subexponential factoring algorithm lower bound sieve model`; `is L(1/3) optimal factoring barrier
why exponent 1/3 heuristic lower bound`. The recurring finding across surveys is the opposite framing: the
L[1/3] exponent is a *heuristic upper bound* that has never been proved, let alone shown optimal, and
commentary in the area explicitly says there is no reason to think a fundamental barrier has been reached.
The repo's own hedging ("a clean statement of *why* 1/3, not a new hardness result", review-R2-A) is
consistent with the literature.

**(c) The nearest thing to an unconditional index-calculus lower bound is in a different model, at a
different exponent, for a different problem.**

> Henry Corrigan-Gibbs, Alexandra Henzinger, David J. Wu, *The Structured Generic-Group Model*, IACR
> Cryptology ePrint Archive **2026/384** (acknowledges EUROCRYPT reviewers; PDF dated Feb 2026).

They extend Shoup's generic-group model to algorithms that may exploit the structure of at most a delta
fraction of group elements, prove `Omega(min{sqrt q, 1/delta})`, and then instantiate delta with smooth-integer
density to get, in their words, "a tight subexponential-time lower bound against discrete-log algorithms
that exploit the multiplicative structure of smooth integers, but that are otherwise generic. This lower
bound applies to a broad class of index-calculus algorithms." Concretely Corollary 5.3 gives
`T >= exp(sqrt(log p))`, with a matching upper bound (their Thm 4.2); Corollary 5.5 does the polynomial/
small-characteristic analogue. They state they prove "a certain index-calculus algorithm for discrete log is
optimal among algorithms that are generic, but for the ability to lift group elements to the integers, and
factor them."

**How it differs from Wall II**, and this is the orientation point: (i) discrete log, not factoring;
(ii) the bound is `L[1/2]`-shaped — it matches *Adleman/Pomerance* index calculus, not NFS; (iii) the model
grants lifting-and-factoring but **not** the thing that produces 1/3, namely two (or r) number fields with a
common root mod N and norms of small-height polynomials evaluated over a skewed box. So the SGGM is a
lower-bound model for the *L[1/2]* layer; Wall II's model is an attempt at the *L[1/3]* layer. They are
complementary, not competing, and a reader should be told so.

**(d) Croot–Granville–Pemantle–Tetali: the reference is real, and it proves less than "L[1/2] optimality".**
Verified exactly: *On sharp transitions in making squares*, Ann. of Math. **175** (2012), no. 3, 1507–1550,
DOI `10.4007/annals.2012.175.3.10`. The companion expository version (read in full) is Croot, Granville,
Pemantle & Tetali, *Running time predictions for factoring algorithms*, ANTS-VIII, LNCS **5011** (2008),
1–36.

What it actually proves, in their own words: for Pomerance's problem (pick `a_1, a_2, ... <= x` uniformly at
random, stop when some subsequence has square product; `T` = stopping time, `J_0(x) := pi(y_0)x/Psi(x,y_0)`),

> "with probability 1 − o(1), the first square product appears in time
> `[(pi/4)(e^{-gamma} − o(1))J_0(x), (e^{-gamma} + o(1))J_0(x)]`"

improving Schroeppel (1985, upper) and Pomerance (1994, `T > J_0^{1-o(1)}`), and they *conjecture* a sharp
threshold at `e^{-gamma} J_0(x)`. That conjecture was later **proved**: Balister, Bollobás & Morris, *The
sharp threshold for making squares*, Ann. of Math. **188** (2018), no. 1, 49–143.

Orientation caveat the repo should state: this is a bound on **how many random integers must be drawn**, in a
model where the `a_i` are uniform on `[1,x]`. It is not a bound on the **cost** of an algorithm, and the
model contains no polynomials, no norms, no sieve geometry and no smoothness-testing budget. So it is the
nearest *rigorous probabilistic* result in the area, but it is not an "L[1/2] lower bound for factoring
algorithms", and Wall II should not lean on it as a precedent for a cost lower bound.

**Also relevant, and worth citing next to any constant.** Lee & Venkatesan, *Rigorous analysis of a
randomised number field sieve*, J. Number Theory **187** (2018), 92–159 (arXiv:1805.08873): randomised NFS
*and Coppersmith's multiple polynomial sieve* analysed rigorously, unconditional `c = 2.77`, and `c =
(64/9)^{1/3}` under GRH — i.e. the literature's own position is that the heuristic constant is reachable
only under GRH, which is where the repo's (N1)/(N2) exposure actually lives. And Le Gluher, Spaenlehauer &
Thomé, *Refined analysis of the asymptotic complexity of the number field sieve* (arXiv:2007.02730, ePrint
2020/829, Mathematical Cryptology): the `o(1)` in `L[1/3,c]` is `xi(N) ~ 4 log log log N/(3 log log N)` and
"has a very slow rate of convergence". Every constant in STATUS.md carries that `o(1)`; at RSA sizes it is
not small, and the bracket `[1.2114, 1.9019]` should be presented with that caveat attached.

### 2.2 The resultant / height obstruction — KNOWN, and written down

The unconditional core of Wall II (Lemma 1 of `paths/R2-A-nfs-barrier/REPORT.md`) is standard. It is **not**
in Murphy's thesis — I searched the full extracted text of the thesis for "resultant" and got **zero**
hits — so the project's guess about where to look was wrong. Where it *is* written down:

> Nicholas Coxon, *On nonlinear polynomial selection for the number field sieve*, arXiv:1109.6398v2 (2013),
> §2.1.2 "The resultant bound":
>
> "For nonzero coprime polynomials `f_1, f_2 ∈ Z[x]` with a common root modulo `N`, the resultant bound
> provides a lower bound on the 2-norms of `f_1` and `f_2`:  (2.1) `||f_1||_2^{deg f_2} · ||f_2||_2^{deg f_1} >= N`."
>
> and Lemma 2.2, the **skew-invariant** generalisation, proved via Fischer's inequality on the Sylvester
> matrix: `|Res(f,g)| <= |sin theta_s|^{min{m,n}} · ||f||_{2,s}^n ||g||_{2,s}^m` for all `s > 0`.

> Nicholas Coxon, *Montgomery's method of polynomial selection for the number field sieve*, arXiv:1412.6011
> (2014), **Lemma 3.1** — both sides in one statement:
>
> "Suppose that `f_1, f_2 ∈ Z[x]` are non-constant, coprime and have a common root modulo `N`. Then
> `N <= |Res(f_1,f_2)| <= |sin theta_s(f_1,f_2)|^{min{deg f_1, deg f_2}} ||f_1||_{2,s}^{deg f_2} ||f_2||_{2,s}^{deg f_1}` for all `s > 0`."
>
> followed by the standard terminology: "a pair of number field sieve polynomials is considered to have
> optimal resultant if it is equal to `N`, and optimal coefficient size if
> `||f_1||_{2,s}^{deg f_2} ||f_2||_{2,s}^{deg f_1}` is `O(N)`."

Also: Coxon, *On the number field sieve: polynomial selection and smooth elements in number fields*, PhD
thesis, Univ. of Queensland, 2014, DOI `10.14264/uql.2014.506`. For the companion "aim for resultant `N` or
a small multiple" framing: Prest & Zimmermann, *Non-linear polynomial selection for the number field sieve*,
J. Symbolic Comput. **47** (2012), 401–409, DOI `10.1016/j.jsc.2011.09.004`. Kleinjung's selection papers
(*On polynomial selection for the general number field sieve*, Math. Comp. **75** (2006), 2037–2047) are
about constructing good pairs, not about stating the obstruction. Bai, Bouvier, Kruppa & Zimmermann, *Better
polynomials for GNFS*, Math. Comp. **85** (2016), 861–873, is likewise constructive (I could not retrieve
its full text; metadata confirmed via Crossref `10.1090/mcom3048`).

**One real difference, in the repo's favour and worth stating plainly.** The literature writes the
obstruction with the **2-norm**, derived from Hadamard/Fischer on the Sylvester matrix. The repo writes it
with the **Mahler measure**, via `|Res| <= 2^{d_1 d_2} M_1^{d_2} M_2^{d_1}`. Since `M(f) <= ||f||_2`, the
Mahler form is formally the sharper of the two, and I found **no** paper that states the polynomial-selection
obstruction in Mahler-measure form. So: the *content* is standard and should be cited as such; the *Mahler
packaging* (and the `- d_1 d_2 log 2` correction term) appears not to be, and that is the honest way to
describe it — a repackaging, not a new fact.

### 2.3 Coppersmith's MNFS constant — attribution VERIFIED; the UNVERIFIED flag can be cleared

`notes/spotcheck-sa-conjC-la.md` flags "an unverified attribution of the closed form to Coppersmith 1993 —
worth confirming against the paper before any write-up claims the match as a rediscovery." Confirmed, from
two chapters of the 1993 NFS volume, read directly:

> J. P. Buhler, H. W. Lenstra, Jr., Carl Pomerance, *Factoring integers with the number field sieve*, in
> A. K. Lenstra & H. W. Lenstra, Jr. (eds.), **The Development of the Number Field Sieve**, Lecture Notes in
> Mathematics **1554**, Springer 1993, pp. 50–94; **p. 52**:
>
> "Another improvement to be mentioned is that of Coppersmith [10]. His idea reduces the complexity estimate
> even further, namely to `L_n[1/3, c + o(1)]` for `n -> infinity`, where `c = (1/3)(92 + 26 sqrt 13)^{1/3}
> ≈ 1.901884`. However, it is unlikely that this method will be practical for numbers of reasonable size
> (of fewer than 1000 digits, say)."

> A. K. Lenstra, H. W. Lenstra, Jr., M. S. Manasse, J. M. Pollard, *The number field sieve*, same volume,
> pp. 11–42; end of §9.6, **p. 41**:
>
> "Coppersmith [11] showed that one can reduce the conjectural run time to `L_n[1/3, c]`, where
> `c = (1/3)(92 + 26 sqrt 13)^{1/3} ≈ 1.9019`, by using several number fields. There is no indication that
> the modification proposed by Coppersmith has any practical value."

`(1/3)(92 + 26*sqrt 13)^{1/3} = ((92 + 26*sqrt 13)/27)^{1/3} = 1.9018836118648...` — recomputed here;
exact match to the repo's value to all printed digits. The same closed form, in the DL literature:

* Razvan Barbulescu & Cécile Pierrot, *The multiple number field sieve for medium- and high-characteristic
  finite fields*, LMS J. Comput. Math. **17** (2014), 230–246 — high characteristic goes from
  `L(1/3, (64/9)^{1/3})` to `L(1/3, ((92+26 sqrt 13)/27)^{1/3})`.
* Cécile Pierrot, *The multiple number field sieve with conjugation and generalized Joux-Lercier methods*,
  EUROCRYPT 2015 — read directly; writes the constant as `(2(46 + 13 sqrt 13)/27)^{1/3}` (identical:
  `2(46+13 sqrt 13)/27 = (92+26 sqrt 13)/27`), notes "`(64/9)^{1/3} ≈ 1.92` whereas
  `(2(46 + 13 sqrt 13)/27)^{1/3} ≈ 1.90`", and states that the high-characteristic MNFS complexity "is the
  same as the complexity given for factoring an integer of the same size [Cop93]".

Coppersmith's own paper is confirmed to exist with the right bibliographic data — D. Coppersmith,
*Modifications to the number field sieve*, **J. Cryptology 6(3) (1993), 169–180**, DOI `10.1007/BF00198464`
— but **I could not read its full text** (Springer blocks automated retrieval). So the honest statement is:
the closed form and the attribution to Coppersmith are both in print from 1993, in the standard reference
volume, written by Buhler–Lenstra–Pomerance and by Lenstra–Lenstra–Manasse–Pollard; I verified those, not
Coppersmith's own words.

**Consequence for how the repo frames `sa-conjC-la`.** The constant is *not* a rediscovery — it has been in
print in exactly this closed form for 33 years. The repo's actual claim is the right one and should be kept
as stated: reproducing it is a **calibration check** on the extended model (`omega = 2` is the unique
exponent that lands on it). That reading survives; "rediscovery" would not.

### 2.4 Murphy's alpha — KNOWN

> Brian Antony Murphy, *Polynomial Selection for the Number Field Sieve Integer Factorisation Algorithm*,
> PhD thesis, The Australian National University, July 1999, §3.2.3 "Quantifying Root Properties", **pp.
> 48–50** (read directly):
>
> `alpha = sum_{p <= B} (1/(p-1) - cont_p(v)) log p`, and over the well-behaved primes
> `alpha(F) = sum_{p <= B} (1 - q_p · p/(p+1)) · log p/(p-1)`, so that `log F(x,y) = log i_r + alpha(F)`:
> "the value `F(x,y)` behaves like a random integer of size `F(x,y) · e^{alpha(F)}`. So if `alpha(F) < 0` we
> consider `F`-values to be more likely to be smooth than random integers of the same size."

Modern restatement with the page pinned: Shi Bai, Richard P. Brent & Emmanuel Thomé, *Root optimization of
polynomials in the number field sieve*, Math. Comp. **84** (2015), no. 295, 2447–2457 — "Murphy [14, p. 49]
defines the `alpha(F)` function to compare the cumulative expected `p`-valuation of polynomial values to
random integers of similar size. `alpha(F)` can be considered as the logarithmic benefit of using polynomial
values compared to using random integers."

The rigorous version — this is the citation to prefer:

> Razvan Barbulescu & Armand Lachand, *Some mathematical remarks on the polynomial selection in NFS*,
> Math. Comp. **86** (2017), 397–418, DOI `10.1090/mcom/3112` (arXiv:1403.0184). Gives a rigorous
> definition of `alpha(f)`, proves its convergence, and (Theorem 4.2) proves that when `alpha(F)` is small,
> `F` has a high proportion of smooth values — i.e. it proves the shift-the-effective-size accounting that
> the cryptographic community had been using heuristically. Their own framing: approximate the smooth count
> by "the probability of a random `C`-sifted integer of size `max |F(a,b)| + alpha(f,C)` to be `B`-smooth".

**`O(log B)`: PARTIALLY KNOWN.** The *shift* is standard and now rigorous (above). The specific magnitude
claim "`alpha` shifts effective norm size by `O(log B)`" I could **not** find stated anywhere. It follows in
one line from Murphy's definition plus Mertens (`sum_{p <= B} log p/(p-1) = log B + O(1)`), so it is safe to
assert — but it should be cited as the repo's own corollary of Murphy's definition, not attributed to Murphy
or to Barbulescu–Lachand. Terms tried: `Murphy alpha "O(log B)" number field sieve magnitude Mertens`.

### 2.5 Special-q lattice sieving — KNOWN, and the "no exponent change" answer is explicit

> J. M. Pollard, *The lattice sieve*, in A. K. Lenstra & H. W. Lenstra, Jr. (eds.), **The Development of the
> Number Field Sieve**, LNM **1554**, Springer 1993, **pp. 43–49**. Read directly. Its own summary:
>
> "We describe a possible improvement to the Number Field Sieve. In theory we can reduce the time for the
> sieve stage by a factor comparable with `log(B_1)`. In the real world, where much factoring takes place,
> the advantage will be less."
>
> Pollard credits the idea to "the 'special q' version of the QS method (due to Davis and Holdridge)", and
> Algorithm LS fixes a prime `q` in the medium range and sieves only `(a,b)` with `a + b*x ≡ 0 (mod q)`.

> D. J. Bernstein & A. K. Lenstra, *A general number field sieve implementation*, same volume, **pp.
> 103–126**, §§6.3–6.5. Read directly. Analysing both memory regimes they conclude: "the special-`q`
> approach is once again asymptotically `log max P` faster than the direct approach" and "as `max P` grows
> the special-`q` approach has a `log max P` advantage, both in theory and in practice."

**This answers the project's question directly and in print: special-`q` buys a logarithmic factor, not a
change in the asymptotic exponent.** A `log` factor is absorbed into the `o(1)` of `L[1/3, c]`. So the
repo's treatment of special-`q` chains as living inside the same `L[1/3]` accounting is literature-supported
at the level of the exponent, and the interesting content of §(2) of STATUS.md is about the *constant* under
chain non-uniformity, not about whether special-`q` escapes `L[1/3]`.

**Franke–Kleinjung: PARTIALLY KNOWN.** *Continued fractions and lattice sieving*, Workshop record of
**SHARCS 2005**. The paper is real and is cited by multiple independent peer-reviewed works (e.g. reference
[5] of *A New Angle on Lattice Sieving for the Number Field Sieve*, arXiv:2001.10860, which gives the
canonical URL `ruhr-uni-bochum.de/itsc/tanja/SHARCS/talks/FrankeKleinjung.pdf`). **I could not retrieve
it:** that URL returns 404 and the Internet Archive has no usable snapshot; I found no mirror. What it
claims, as described by papers that did use it: a continued-fraction / Gauss-reduction method for
enumerating the points of a 2-D lattice inside the *rectangular* sieve region — an **enumeration speedup
within one special-`q`**, dependent on the shape of the region, not an asymptotic claim. Cite it, but with
"workshop record; no retrievable copy located (2026-12)" attached, and do not attribute any asymptotic
statement to it.

---

## 3. How to orient a reader (for the public README)

> The ingredients of Wall II are standard, and most of its statements have close relatives already in the
> literature; the notes are an attempt to assemble them into one explicit model, not a claim of new
> mathematics. The unconditional core — that two polynomials sharing a root mod `N` cannot both have small
> coefficients, because `N` divides their non-zero resultant — is the "resultant bound" of NFS
> polynomial selection, written down with the skew-invariant refinement in Coxon (arXiv:1109.6398 §2.1.2 and
> arXiv:1412.6011 Lemma 3.1); we restate it with the Mahler measure in place of the 2-norm, which is a
> repackaging, not a new fact. The smoothness accounting is Murphy's `alpha` (PhD thesis, ANU 1999, §3.2.3),
> made rigorous by Barbulescu–Lachand (Math. Comp. 86 (2017), 397–418). Special-`q` lattice sieving is
> Pollard (*The lattice sieve*, LNM 1554, 1993, pp. 43–49), and the fact that it buys a logarithmic factor
> rather than a change of exponent is stated explicitly by Bernstein and A. K. Lenstra in the same volume
> (pp. 103–126, §6.5). The in-model optimum `((92+26*sqrt 13)/27)^{1/3} = 1.9018836` is **Coppersmith's 1993
> constant, in print in exactly this closed form** (Buhler–Lenstra–Pomerance, LNM 1554, p. 52;
> Lenstra–Lenstra–Manasse–Pollard, same volume, p. 41; and in the discrete-log line, Barbulescu–Pierrot, LMS
> J. Comput. Math. 17 (2014), 230–246) — reproducing it is a **calibration check on our model, not a
> rediscovery**. On the lower-bound side: a published lower bound for "NFS and all its variants" at
> `L(1/3, (32/9)^{1/3})`, the same constant as our Theorem A, already exists (Zhu–Lv–Liu, *Designs, Codes
> and Cryptography* 94(3), DOI 10.1007/s10623-025-01788-5); **we have not yet compared their model with
> ours**, and a reader should consult it alongside these notes. The nearest unconditional lower bound in a
> model of index calculus is the structured generic-group model of Corrigan-Gibbs, Henzinger and Wu (IACR
> ePrint 2026/384), which proves optimality at `L[1/2]` for discrete log among algorithms that are generic
> except for lifting to the integers and factoring — a different problem, a different exponent, and a model
> that does not contain the two-number-fields structure that produces `1/3`. The rigorous probabilistic
> result often cited nearby, Croot–Granville–Pemantle–Tetali (*Ann. of Math.* 175 (2012), 1507–1550; sharp
> threshold proved by Balister–Bollobás–Morris, *Ann. of Math.* 188 (2018), 49–143), bounds the **number of
> random integers** needed before a square product exists, not the **cost** of any algorithm, and its model
> has no polynomials, norms or sieve geometry; it is not a precedent for a cost lower bound. **We are aware
> of no result, and did not find one, stating that `L[1/3]` is optimal for NFS-like algorithms.** Finally,
> every constant here carries an `o(1)` whose size is quantified by Le Gluher–Spaenlehauer–Thomé
> (arXiv:2007.02730) as `~ 4 log log log N / (3 log log N)`, which converges very slowly; at RSA sizes it is
> not negligible, and the bracket `[1.2114, 1.9019]` should be read with that in mind.

---

## 4. Actions for the repo

1. **Obtain Zhu–Lv–Liu (DCC 94(3), DOI 10.1007/s10623-025-01788-5) and compare models.** Same shape, same
   constant `(32/9)^{1/3}` as R2-A Theorem A. This is prior art for the headline and must be cited, and
   probably discussed, before publication. Until the comparison is done, say exactly that.
2. **Clear the UNVERIFIED flag on the Coppersmith attribution** in `notes/spotcheck-sa-conjC-la.md` and
   STATUS.md §(4) — cite LNM 1554 p. 52 and p. 41. Keep the "calibration, not rediscovery" framing; drop any
   wording that could read as rediscovery.
3. **Correct the `paths/R2-A-nfs-barrier/REPORT.md` framing of Lemma 1** to cite Coxon for the standard
   2-norm form, and note the Mahler form as a repackaging.
4. **Drop Murphy's thesis as the guessed home of the resultant bound** — the word "resultant" does not occur
   in it.
5. **Attach the `o(1)` caveat** (Le Gluher–Spaenlehauer–Thomé) wherever the bracket `[1.2114, 1.9019]`
   appears.
6. **Annotate the Franke–Kleinjung citation** as "SHARCS 2005 workshop record; no retrievable copy located",
   and do not hang any asymptotic claim on it.
7. **Add the SGGM (ePrint 2026/384) to the related-work discussion** as the `L[1/2]`-layer counterpart, with
   the three differences spelled out.

## 5. What I could not verify

* Coppersmith 1993's own text (paywalled; Springer blocks automated retrieval). Attribution verified from
  two 1993 chapters instead.
* Zhu–Lv–Liu full text — abstract and summary snippets only.
* Franke–Kleinjung — no retrievable copy; existence confirmed only through independent citing papers.
* Barbulescu–Pierrot (LMS JCM 17) full text — blocked; its constant confirmed via Pierrot's EUROCRYPT 2015
  paper, which I did read in full, and via the paper's own abstract.
* Bai–Bouvier–Kruppa–Zimmermann full text — metadata only (Crossref `10.1090/mcom3048`).
* No `O(log B)` bound on `alpha` found stated anywhere in the literature.
