# Optimization

Code

Published

Last modified: 2027-01-02 02:29:37 (PST)

# 1 Topics by page

The optimization notes are split across several pages, in four groups. Related pages from another module come after them. A link to a section, theorem or definition on this page from before the split goes on to the page that now holds it.

## 1.1 Conditions for a minimum

- The [Critical Points and Optimization](optimization-critical-points.llms.md) page: flat points, critical points, the second derivative test, and inflection points.
- The [Optimality Conditions in Several Variables](optimization-optimality.llms.md) page: Fermat’s theorem, stationary points, Taylor approximations, the first- and second-order conditions, and saddle points.
- The [When a Minimum Exists](optimization-existence.llms.md) page: [closed](optimization-existence.llms.md#def-closed-set) and [bounded sets](optimization-existence.llms.md#def-bounded-set), the [extreme value theorem](optimization-existence.llms.md#thm-extreme-value), and [coercive functions](optimization-existence.llms.md#def-coercive).
- The [Inverse and Implicit Functions](optimization-implicit-functions.llms.md) page: the [inverse function theorem](optimization-implicit-functions.llms.md#thm-inverse-function) and the [implicit function theorem](optimization-implicit-functions.llms.md#thm-implicit-function).

## 1.2 Convexity and constraints

- The [Convex Sets and Functions](optimization-convex-sets.llms.md) page: convex sets and functions, convex hulls, and epigraphs.
- The [Convexity Tests in Several Variables](optimization-convexity.llms.md) page: tangent planes and the first-order and Hessian characterizations of convexity.
- [Quadratic Minimization under Linear Constraints](optimization-constrained.llms.md): minimization problems, optimization algorithms, the Lagrangian, and the sensitivity of the minimum to the constraints.
- The [Minimization under a Curved Constraint](optimization-curved-constraints.llms.md) page: the [Lagrange multiplier condition](optimization-curved-constraints.llms.md#thm-lagrange-condition).

## 1.3 Newton’s method and gradient descent

- [Newton’s Method](optimization-newton.llms.md): iterative methods, the quadratic approximation, and quadratic convergence.
- The [Gradient Descent](optimization-gradient-descent.llms.md) page: descent directions, gradient flow, and stopping rules.
- The [Hard Cost Surfaces](optimization-hard-surfaces.llms.md) page: the failure modes of gradient descent on the Rosenbrock function, surfaces with several wells, plateaus, cliffs, and mountains.
- The [Step Length and Momentum](optimization-step-length.llms.md) page: line search, step lengths, momentum, adaptive steps, and step-length schedules.

## 1.4 Refinements of Newton’s method

- The [Safeguards for Newton’s Method](optimization-newton-safeguards.llms.md) page: what to do when a step is too long or the Hessian is not positive definite.
- [Quasi-Newton Methods](optimization-quasi-newton.llms.md): the secant condition, the BFGS update, and L-BFGS.
- The [Nonlinear Least Squares](optimization-gauss-newton.llms.md) page: minimizing a sum of squared residuals when the curve is not linear in its unknown numbers.

## 1.5 Related pages on dynamical systems

[Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) applies one update again and again, so it is also a [discrete dynamical system](discrete-dynamical-systems.llms.md#def-discrete-dynamical-system). The [dynamical systems](discrete-dynamical-systems.llms.md#def-discrete-dynamical-system) module covers systems that change in steps or continuously:

- The [Differential Equations and Stability](differential-equations.llms.md) page: following a solution step by step, and testing whether it settles.
- The [Discrete Dynamical Systems](discrete-dynamical-systems.llms.md) page: what happens when one function is applied again and again, as gradient descent does.
- The [Contraction Mappings](contraction-mappings.llms.md) page: a result that says when repeating a step leads to the same place from every start.
- The [Chaos](chaos.llms.md) page: rules without randomness whose results nobody can predict far ahead.

# 2 Further reading

- Boyd and Vandenberghe [\[1\]](#ref-boyd2004convex) is the standard reference on [convex optimization](optimization-convexity.llms.md#def-convex-optimization-problem), covering [convex sets](optimization-convex-sets.llms.md#def-convex-set), [convex functions](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), [convex optimization problems](optimization-convexity.llms.md#def-convex-optimization-problem), duality, unconstrained minimization, and interior-point methods.
- Deisenroth et al. [\[2\]](#ref-deisenroth2020mml), Chapter 7, is a short introduction with machine learning examples. It covers [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent), [Lagrange multipliers](optimization-constrained.llms.md#def-lagrange-multipliers), and [convex optimization problems](optimization-convexity.llms.md#def-convex-optimization-problem). Its authors keep [a free PDF](https://mml-book.github.io/book/mml-book.pdf) online.
- Nocedal and Wright [\[3\]](#ref-nocedal2006numerical) is a comprehensive reference on continuous numerical optimization, covering line search methods, trust-region methods, conjugate gradient methods, quasi-Newton methods, and nonlinear equations.
- [Vector Calculus in Lean](https://adam.math.hhu.de/g/andrewpringle/lean-server-vector-calculus-game) is a free browser game in which you prove results in [Lean](https://lean-lang.org/), a programming language that checks proofs. Its Optimization Arena world proves facts about [critical points](optimization-critical-points.llms.md#def-critical-point), second variation, [saddle points](optimization-optimality.llms.md#def-saddle-point), and [Lagrange multipliers](optimization-constrained.llms.md#def-lagrange-multipliers). See the [Vector Calculus further reading](https://morrison-lab.github.io/mds/calculus.html#sec-additional-resources) for its other worlds.
- [M/CS 335, Linear Optimization](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164321) at Western Washington University covers optimizing [linear functions](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-linear-function) under linear [constraints](optimization-constrained.llms.md#def-constraints), including linear programming and duality.
- [M/CS 375, Numerical Computation](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164322) at Western Washington University covers computer arithmetic, solving nonlinear equations, optimization in a single variable, [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) factorization, and [iterative methods](optimization-newton.llms.md#def-iterative-method) for matrices.
- [M/CS 435, Nonlinear Optimization](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164323) at Western Washington University covers the theory of nonlinear optimization, including [Lagrange multipliers](optimization-constrained.llms.md#def-lagrange-multipliers) and the Kuhn-Tucker conditions, algorithms that solve such problems numerically, and dynamic programming.
- [M/CS 475, Numerical Analysis](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164324) at Western Washington University covers [polynomial](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial) interpolation, [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) approximation, numerical differentiation and [integration](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral), and unconstrained optimization.
- [EECE 512, Engineering Optimization](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=167018) at Western Washington University covers formulating optimization problems for engineering systems, gradient-based and gradient-free algorithms, problems with several [objectives](optimization-constrained.llms.md#def-objective-function), and optimization under uncertainty.
- [Hua Zhou](https://hua-zhou.github.io/)’s [course page for “UCLA Biostat 257 - Statistical Computing” (2025 Spring)](https://ucla-biostat-257.github.io/2025spring/) has lectures on optimization, from root finding to constrained problems. Its source is [on GitHub](https://github.com/ucla-biostat-257/2025spring) under the MIT License.
- [Hua Zhou](https://hua-zhou.github.io/)’s [lecture notes for “UCLA Biostat 216 - Mathematical Methods for Biostatistics” (2024 Fall)](https://ucla-biostat-216.github.io/2024fall/slides/13-optim/13-optim.html)
- [Neural Networks](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi) is a YouTube playlist by Grant Sanderson (3Blue1Brown); its chapters on gradient descent and backpropagation calculus visually illustrate how gradients of multivariate cost functions are computed and used for optimization.

# References

\[1\]

S. Boyd and L. Vandenberghe, *Convex optimization*. Cambridge University Press, 2004. doi: [10.1017/CBO9780511804441](https://doi.org/10.1017/CBO9780511804441).

\[2\]

M. P. Deisenroth, A. A. Faisal, and C. S. Ong, *Mathematics for machine learning*. Cambridge University Press, 2020. doi: [10.1017/9781108679930](https://doi.org/10.1017/9781108679930).

\[3\]

J. Nocedal and S. J. Wright, *Numerical optimization*, 2nd ed. in Springer series in operations research and financial engineering. Springer, 2006. doi: [10.1007/978-0-387-40065-5](https://doi.org/10.1007/978-0-387-40065-5).

Back to top
