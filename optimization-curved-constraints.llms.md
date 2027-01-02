# Minimization under a Curved Constraint

Code

Published

Last modified: 2027-01-01 18:26:44 (PST)

# 1 Lagrange multiplier condition

> **NOTE:**
>
> **Theorem 1 (Lagrange multiplier theorem: one gradient is a multiple of the other at a minimizer over a constraint)** Let $g : \mathbb{R}^p \to \mathbb{R}$ have [continuous](vector-calculus-hessian.llms.md#def-continuous-several) [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative). Let $F$ be the [feasible set](optimization-constrained.llms.md#def-feasible-set) of the [constraint](optimization-constrained.llms.md#def-constraints) $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 0$. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ be a [minimizer of](optimization-constrained.llms.md#def-minimizer-over-feasible-set) $f$ over $F$ for a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : \mathbb{R}^p \to \mathbb{R}$. Let $f$ be [differentiable at](vector-calculus-differentiability.llms.md#def-differentiable-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$, and let the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $g$ there not be the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector). Then the gradient of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is a multiple of the gradient of $g$: some number $\lambda$, the [Lagrange multiplier](optimization-constrained.llms.md#def-lagrange-multipliers), satisfies this equation [\[1\]](#ref-wikipedia_lagrange_multiplier):
>
> $$\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) + \lambda\nabla g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}
> \tag{1}$$

> **NOTE:**
>
> *Proof*. Shorten $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)$ to $\nabla f$ and $\nabla g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)$ to $\nabla g$. Choose $\lambda$ so that $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= \nabla f + \lambda\nabla g$ is [orthogonal](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-orthogonal-vectors) to $\nabla g$:
>
> $$\lambda= -\frac{{\nabla g}^{\top} \nabla f}{{\mathopen{}\left\lVert\nabla g\right\rVert\mathclose{}}^2}
> \tag{2}$$
>
> It remains to show that $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector).
>
> **A path along the [constraint](optimization-constrained.llms.md#def-constraints).** A step $s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ can break the constraint. Correct it by a multiple $w$ of $\nabla g$:
>
> $$g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}+ w \nabla g) = 0
> \tag{3}$$
>
> The numbers $s = 0$ and $w = 0$ solve this equation. There, the left side has the [partial derivative](vector-calculus-gradients.llms.md#def-partial-derivative) ${\mathopen{}\left\lVert\nabla g\right\rVert\mathclose{}}^2$ in $w$ and ${\nabla g}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ in $s$. The first is not zero. The second is zero. So [the equation defines](optimization-implicit-functions.llms.md#thm-implicit-function) $w$ as a function of $s$ near zero, and the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $w$ at $s = 0$ is zero. Each step $s$ now gives a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}+ w \nabla g$ that satisfies the constraint.
>
> **The [objective](optimization-constrained.llms.md#def-objective-function) along the path.** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f$ is [differentiable at](vector-calculus-differentiability.llms.md#def-differentiable-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$, and $\mathopen{}\left|w\right|\mathclose{}$ is at most any chosen [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of $\mathopen{}\left|s\right|\mathclose{}$ for small $s$. So the [change](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) in $f$ along the path is $s\, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{\top} \nabla f$ plus a remainder, and the remainder is also at most any chosen fraction of $\mathopen{}\left|s\right|\mathclose{}$. No point of the path has a smaller value than $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$. So the change is not negative for small $s$ of either sign. So ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{\top} \nabla f$ is zero.
>
> **The conclusion.** Put $\nabla f = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}- \lambda\nabla g$ into the last product. The part with $\nabla g$ is zero, because $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is [orthogonal](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-orthogonal-vectors) to $\nabla g$:
>
> $$\begin{aligned}
> 0
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{\top} \nabla f
> \\
> &= {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2
> \end{aligned}
> \tag{4}$$
>
> So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector).

> **NOTE:**
>
> **Example 1 (A quadratic form on the unit circle)** Minimize the [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-quadratic-forms.html#def-quadratic-form) $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ over the [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of length one, where
>
> $$\mathbf{S} = \begin{bmatrix}2 & 1 \\ 1 & 2\end{bmatrix}.
> \tag{5}$$
>
> The [constraint](optimization-constrained.llms.md#def-constraints) is $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 0$ with $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - 1$. The [gradients](vector-calculus-gradients.llms.md#def-vector-derivative) are
>
> $$\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 2 \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}},
> \quad
> \nabla g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 2 \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}.
> \tag{6}$$
>
> So [the condition](#thm-lagrange-condition) is
>
> $$\mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= -\lambda\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}.
> \tag{7}$$
>
> Every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) that satisfies it is an [eigenvector](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) of $\mathbf{S}$, and $-\lambda$ is its [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue). There are four such points on the [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle):
>
> - **Eigenvalue** $1$: $\pm \frac{1}{\sqrt{2}} (1, -1)$, where $f$ is $1$.
> - **Eigenvalue** $3$: $\pm \frac{1}{\sqrt{2}} (1, 1)$, where $f$ is $3$.
>
> [The minimum exists](optimization-existence.llms.md#thm-extreme-value), because the circle is [closed](optimization-existence.llms.md#def-closed-set) and [bounded](optimization-existence.llms.md#def-bounded-set). So the first two points are the [minimizers](optimization-constrained.llms.md#def-minimizer-over-feasible-set). The other two are maximizers. They satisfy the condition too. So the condition alone does not identify a minimizer. [Figure 1](#fig-lagrange-circle) shows that a [level curve](vector-calculus-gradients.llms.md#def-level-curve) of $f$ touches the circle at each of the four points.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > turns <- seq(
> >   from = 0,
> >   to = 2 * pi,
> >   length.out = 201
> > )
> > half <- sqrt(1 / 2)
> > turn_rows <- tibble::tibble(turn = turns)
> > level_rows <- tibble::tribble(
> >   ~level, ~curve,
> >   1, "f is 1",
> >   3, "f is 3"
> > ) |>
> >   dplyr::cross_join(turn_rows) |>
> >   dplyr::mutate(
> >     long = sqrt(level) * cos(turn),
> >     short = sqrt(level / 3) * sin(turn),
> >     first = half * (long + short),
> >     second = half * (short - long)
> >   ) |>
> >   labelled::set_variable_labels(
> >     first = "First entry of x",
> >     second = "Second entry of x",
> >     curve = "Level curve"
> >   )
> > circle_rows <- turn_rows |>
> >   dplyr::mutate(
> >     first = cos(turn),
> >     second = sin(turn)
> >   ) |>
> >   labelled::set_variable_labels(
> >     first = "First entry of x",
> >     second = "Second entry of x"
> >   )
> > touching_rows <- tibble::tribble(
> >   ~first, ~second,
> >   -half, -half,
> >   -half, half,
> >   half, -half,
> >   half, half
> > )
> > level_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_path(
> >     data = circle_rows,
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_path(
> >     mapping = ggplot2::aes(
> >       colour = curve,
> >       linetype = curve
> >     )
> >   ) +
> >   ggplot2::geom_point(
> >     data = touching_rows,
> >     size = 2
> >   ) +
> >   ggplot2::coord_equal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > turns = np.linspace(0, 2 * np.pi, 201)
> > half = np.sqrt(1 / 2)
> > styles = {1: ("#D55E00", "-"), 3: ("#0072B2", "--")}
> >
> > fig, ax = plt.subplots(figsize=(5, 5), layout="constrained")
> > across = np.cos(turns)
> > up = np.sin(turns)
> > ax.plot(across, up, color="black", linewidth=2)
> > for level, (color, style) in styles.items():
> >     long = np.sqrt(level) * across
> >     short = np.sqrt(level / 3) * up
> >     first = half * (long + short)
> >     second = half * (short - long)
> >     name = f"f is {level}"
> >     ax.plot(first, second, color=color, linestyle=style, label=name)
> > corners = [-half, -half, half, half]
> > ax.plot(corners, [-half, half, -half, half], "ko")
> > ax.set_aspect("equal")
> > ax.set_xlabel("First entry of x")
> > ax.set_ylabel("Second entry of x")
> > fig.legend(loc="outside lower center", ncols=2)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A unit circle and two tilted ellipses with the same center. The smaller ellipse, where f is 1, lies inside the circle and touches it at the two ends of its long axis, at the upper left and the lower right. The larger one, where f is 3, lies outside the circle and touches it at the two ends of its short axis.](optimization-curved-constraints_files/figure-html/lagrange-circle-r-1.png)](optimization-curved-constraints_files/figure-html/lagrange-circle-r-1.png "Figure 1: The vectors of length one (black circle) and two level curves of {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} for the matrix \mathbf{S} with 2 on its diagonal and 1 elsewhere. Dots mark where a level curve touches the circle.")
> >
> > ## Python
> >
> > [![A unit circle and two tilted ellipses with the same center. The smaller ellipse, where f is 1, lies inside the circle and touches it at the two ends of its long axis, at the upper left and the lower right. The larger one, where f is 3, lies outside the circle and touches it at the two ends of its short axis.](optimization-curved-constraints_files/figure-html/lagrange-circle-python-1.png)](optimization-curved-constraints_files/figure-html/lagrange-circle-python-1.png "Figure 1: The vectors of length one (black circle) and two level curves of {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} for the matrix \mathbf{S} with 2 on its diagonal and 1 elsewhere. Dots mark where a level curve touches the circle.")
> >
> > Figure 1: The [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of length one (black [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle)) and two [level curves](vector-calculus-gradients.llms.md#def-level-curve) of ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ for the [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\mathbf{S}$ with $2$ on its diagonal and $1$ elsewhere. Dots mark where a level curve touches the circle.

# 2 A case without a multiplier

> **NOTE:**
>
> **Example 2 (A constraint whose gradient is zero at the minimizer)** Minimize $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1$ subject to $x_2^2 = x_1^3$. A square is never negative, so $x_1$ is never negative. So the [minimizer](optimization-constrained.llms.md#def-minimizer-over-feasible-set) is the origin.
>
> The [constraint](optimization-constrained.llms.md#def-constraints) is $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 0$ with $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_2^2 - x_1^3$. At the origin the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $f$ is $(1, 0)$, and the gradient of $g$ is the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector). No $\lambda$ solves [Equation 1](#eq-lagrange-condition) there. [Theorem 1](#thm-lagrange-condition) does not apply, because it asks for a gradient of $g$ that is not zero. [Figure 2](#fig-lagrange-cusp) shows the sharp corner that the curve has at the origin.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > roots <- seq(
> >   from = -1.2,
> >   to = 1.2,
> >   by = 0.01
> > )
> > corner_rows <- tibble::tibble(root = roots) |>
> >   dplyr::mutate(
> >     first = root^2,
> >     second = root^3
> >   ) |>
> >   labelled::set_variable_labels(
> >     first = "First entry of x",
> >     second = "Second entry of x"
> >   )
> > corner_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_path(colour = "#0072B2") +
> >   ggplot2::geom_vline(
> >     xintercept = 0,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::annotate(
> >     geom = "point",
> >     x = 0,
> >     y = 0,
> >     size = 2
> >   )
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > roots = np.linspace(-1.2, 1.2, 241)
> >
> > fig, ax = plt.subplots(figsize=(5, 3.5), layout="constrained")
> > ax.plot(roots**2, roots**3, color="#0072B2")
> > ax.axvline(0, color="black", linestyle="--")
> > ax.plot(0, 0, "ko")
> > ax.set_xlabel("First entry of x")
> > ax.set_ylabel("Second entry of x")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A curve with two branches, one rising and one falling to the right. They meet in a sharp corner at the origin, marked by a dot. The curve has no point to the left of the vertical axis.](optimization-curved-constraints_files/figure-html/lagrange-cusp-r-3.png)](optimization-curved-constraints_files/figure-html/lagrange-cusp-r-3.png "Figure 2: The points with x_2^2 = x_1^3 (solid) and the level curve of x_1 at 0 (dashed). The dot marks the minimizer of x_1 on the solid curve.")
> >
> > ## Python
> >
> > [![A curve with two branches, one rising and one falling to the right. They meet in a sharp corner at the origin, marked by a dot. The curve has no point to the left of the vertical axis.](optimization-curved-constraints_files/figure-html/lagrange-cusp-python-1.png)](optimization-curved-constraints_files/figure-html/lagrange-cusp-python-1.png "Figure 2: The points with x_2^2 = x_1^3 (solid) and the level curve of x_1 at 0 (dashed). The dot marks the minimizer of x_1 on the solid curve.")
> >
> > Figure 2: The [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) with $x_2^2 = x_1^3$ (solid) and the [level curve](vector-calculus-gradients.llms.md#def-level-curve) of $x_1$ at $0$ (dashed). The dot marks the [minimizer](optimization-constrained.llms.md#def-minimizer-over-feasible-set) of $x_1$ on the solid curve.

# References

\[1\]

Wikipedia contributors, “Lagrange multiplier — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Lagrange_multiplier>

Back to top
