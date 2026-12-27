# Prescribing the modulus of uniform curvature and the rate of covariance decay

**Zhouding Liu** · Independent researcher · 27 December 2026

[Paper](Curvature_Dependence.pdf) · [LaTeX source](Curvature_Dependence.tex) · [Finite checks](check_curvature.py)

AI-assisted research preprint. It has not undergone independent peer review.

## Pisier’s Problem 2.3

[Pisier (2010), Problem 2.3, page 14 of the preprint](https://arxiv.org/pdf/0802.0476#page=14) asks whether uniform curvature forces a power bound. [Fantato and Ferenczi (2026), after Corollary 5.10](https://arxiv.org/abs/2612.37423) recall this question in connection with embeddings of unit spheres.

Theorem 1 gives a negative answer and prescribes the order of the modulus. For any positive nondecreasing function on (0,1] with ω(1) = 1 and ω(s)/s nonincreasing, a fully curved space X satisfies

$$\Delta_X(s) \asymp \mathcal R_X^\rho(s) \asymp \mathcal R_X^\alpha(s) \asymp \omega(s).$$

The second and third quantities are the largest bounded vector–functional covariance subject to a bound s on maximal correlation and on strong mixing, respectively. The comparisons are up to absolute constants.

- Taking ω(s) = 1/log(e/s) gives uniform curvature with no power bound.
- Taking ω(s) = 1 separates full from uniform curvature.

## Bradley’s dependence question

[Bradley (2001), Remark 1.12](https://doi.org/10.1216/rmjm/1020171670) and [Bradley (2005), Question 1](https://arxiv.org/pdf/math/0511078#page=4) ask about an unrestricted dichotomy for Banach-valued covariance. Corollary 5 supplies a fully curved example with neither equivalence. Section 4.2 explains how the qualitative negative answer already follows from the recent expander construction of [Cheng and Wang](https://arxiv.org/abs/2612.22918). The contribution here is simultaneous quantitative realization using one family of norms.

## Verification

With TeX Live and Python 3.10 or later, run

~~~sh
pdflatex -halt-on-error Curvature_Dependence.tex
pdflatex -halt-on-error Curvature_Dependence.tex
python3 check_curvature.py
~~~

The script enumerates disjoint row assignments on an 18-cycle, checks the sign distributions and tests the scale bounds on four sample curves. The infinite graph families enter through Morgenstern’s theorem. The computation only tests finite steps of the proof.

**MSC 2020** 46B20, 60E15, 46B07, 46M35, 05C50

**Keywords** Gilles Pisier, uniform curvature, power type, fully curved Banach space, regular operator, Ramanujan graph, Grothendieck factorization, Bradley dichotomy, strong mixing, maximal correlation, absolute regularity.
