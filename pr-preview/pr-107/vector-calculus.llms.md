# Vector Calculus

Code

Published

Last modified: 2027-01-01 18:36:45 (PST)

# 1 Pages on this topic

The notes on this topic are split across these pages:

- The [Partial Derivatives and Gradients](vector-calculus-gradients.llms.md) page: [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), [gradients](vector-calculus-gradients.llms.md#def-vector-derivative), [linear approximation](vector-calculus-gradients.llms.md#def-linear-approximation-vector), and [level sets](vector-calculus-gradients.llms.md#def-level-set).
- The [Jacobians and Derivative Rules](vector-calculus-derivative-rules.llms.md) page: [Jacobian matrices](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix), derivatives of linear forms and [quadratic forms](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form), and the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) chain rule.
- The [Second Partial Derivatives and the Hessian](vector-calculus-hessian.llms.md) page: [Hessian matrices](vector-calculus-hessian.llms.md#def-hessian), [continuity in several variables](vector-calculus-hessian.llms.md#def-continuous-several), and the [symmetry of the Hessian](vector-calculus-hessian.llms.md#thm-hessian-symmetric).
- The [Directional Derivatives](vector-calculus-directional-derivatives.llms.md) page: why a step along the gradient increases a function fastest, and the [vector field](vector-calculus-directional-derivatives.llms.md#def-vector-field) of its gradients.
- The [Differentiability in Several Variables](vector-calculus-differentiability.llms.md) page: when the [linear approximation](vector-calculus-gradients.llms.md#def-linear-approximation-vector) is [close enough](vector-calculus-differentiability.llms.md#def-differentiable-several) for the gradient to give every directional derivative.
- The [Length and Curvature of a Curve](vector-calculus-curves.llms.md) page: [arc length](vector-calculus-curves.llms.md#def-arc-length), the [unit tangent vector](vector-calculus-curves.llms.md#def-unit-tangent-vector), and [curvature](vector-calculus-curves.llms.md#def-curvature).

A link to a section, theorem or definition on this page from before the split goes on to the page that now holds it.

# 2 Further reading

- Marsden and Tromba [\[1\]](#ref-marsden2013vector) is a standard textbook on multivariable and vector calculus. It covers differentiation of functions of several variables, multiple integrals, line and surface integrals, and the theorems of Green, Gauss, and Stokes.

- Deisenroth et al. [\[2\]](#ref-deisenroth2020mml), Chapter 5, covers the calculus that machine learning uses. Its topics include [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), [Jacobian matrices](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix), and the [Hessian](vector-calculus-hessian.llms.md#def-hessian). Its authors keep [a free PDF](https://mml-book.github.io/book/mml-book.pdf) online.

- Petersen and Pedersen [\[3\]](#ref-petersen2012matrix) is a free desk reference that collects matrix identities. Its chapter on derivatives lists derivatives of vector and matrix expressions, such as the linear forms and [quadratic forms](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form) on the [Jacobians and Derivative Rules](vector-calculus-derivative-rules.llms.md) page.

- Miller [\[4\]](#ref-problifesavercalc) The [partial derivative](vector-calculus-gradients.llms.md#def-partial-derivative) review exercises and worked solutions on the [Partial Derivatives and Gradients](vector-calculus-gradients.llms.md) page are adapted from this supplemental review chapter.

- Wikipedia contributors [\[5\]](#ref-wp:gradient) — the gradient

See also the [Linear Algebra and Vector Calculus further reading](https://morrison-lab.github.io/lads/linear-algebra.html#sec-additional-resources).

- [Hua Zhou](https://hua-zhou.github.io/)’s [lecture notes for “UCLA Biostat 216 - Mathematical Methods for Biostatistics” (2023 Fall)](https://ucla-biostat-216.github.io/2023fall/schedule/schedule.html)
- [Neural Networks](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi) is a YouTube playlist by Grant Sanderson (3Blue1Brown); its chapters on gradient descent and backpropagation calculus visually illustrate how gradients of multivariate cost functions are computed and used for optimization.
- [Calculus III: Multivariable Calculus](https://www.youtube.com/playlist?list=PLHXZ9OQGMqxc_CvEy7xBKRQr6I214QJcd) and [Calculus IV: Vector Calculus](https://www.youtube.com/playlist?list=PLHXZ9OQGMqxfW0GMqeUE1bLKaYor6kbHa) are full-course YouTube playlists by Trefor Bazett. Calculus III covers curves, [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), multiple integrals, and optimization, including [Lagrange multipliers](optimization-constrained.llms.md#def-lagrange-multipliers) and [gradient descent](optimization-gradient-descent.llms.md). Calculus IV covers [vector fields](vector-calculus-directional-derivatives.llms.md#def-vector-field), line integrals, surface integrals, and the theorems of Green, Gauss, and Stokes.
- [Vector Calculus in Lean](https://adam.math.hhu.de/g/andrewpringle/lean-server-vector-calculus-game) by Andrew Pringle is a free browser game in which you prove multivariable calculus results in [Lean](https://lean-lang.org/), a programming language that checks proofs, with nothing to install. Its 16 worlds run from [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector), lines and planes through [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), [gradients](vector-calculus-gradients.llms.md#def-vector-derivative) and [Jacobian matrices](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix), optimization and [Lagrange multipliers](optimization-constrained.llms.md#def-lagrange-multipliers), and multiple integrals, to the theorems of Green, Stokes and Gauss. The game assumes you have finished the [Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4) and single-variable calculus. It is optional.
- [MATH 224, Multivariable Calculus and Geometry I](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164344) at Western Washington University covers curves and vectors in the plane and in three-dimensional [space](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space), [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative) and their use in optimization, and multiple integrals. Branko Curgus’s [Fall 2025 page for the course](https://faculty.curgus.wwu.edu/Courses/224_202540/224.html) has its course materials.
- [MATH 225, Multivariable Calculus and Geometry II](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164345) at Western Washington University covers multiple integrals, line and surface integrals, gradient fields, and the theorems of Green and Stokes. Branko Curgus’s [Summer 2019 page for the course](https://faculty.curgus.wwu.edu/Courses/225_201930/225.html) has its course materials.
- [MATH 422, Analysis on Euclidean Spaces](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164368) at Western Washington University proves the results behind differentiation and [integration](https://morrison-lab.github.io/mds/calculus-double-integrals.html#def-double-integral) in $\mathbb{R}^n$, including the implicit function theorem and the theorem that gives an [inverse function](https://morrison-lab.github.io/mcs/functions.html#def-inverse-function).

# References

\[1\]

J. E. Marsden and A. Tromba, *Vector calculus*, 6th ed. Macmillan Learning, 2013. Available: <https://www.macmillanlearning.com/college/us/product/Vector-Calculus/p/1429215089>

\[2\]

M. P. Deisenroth, A. A. Faisal, and C. S. Ong, *Mathematics for machine learning*. Cambridge University Press, 2020. doi: [10.1017/9781108679930](https://doi.org/10.1017/9781108679930).

\[3\]

K. B. Petersen and M. S. Pedersen, “The matrix cookbook,” Technical University of Denmark, Nov. 2012. Available: <https://www2.imm.dtu.dk/pubdb/edoc/imm3274.pdf>

\[4\]

S. J. Miller, *The probability lifesaver: Calculus review problems*. 2016. Available: <https://web.williams.edu/Mathematics/sjmiller/public_html/probabilitylifesaver/index.htm#:~:text=http%3A//web.williams.edu/Mathematics/sjmiller/public_html/probabilitylifesaver/supplementalchap_calcreview.pdf>

\[5\]

Wikipedia contributors, “Gradient — Wikipedia, the free encyclopedia.” Available: <https://en.wikipedia.org/wiki/Gradient>

Back to top
