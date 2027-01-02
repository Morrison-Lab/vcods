# Inverse and Implicit Functions

Code

Published

Last modified: 2027-01-01 18:55:11 (PST)

# 1 Functions that can be undone near a point

> **NOTE:**
>
> **Lemma 1 (A function with an invertible Jacobian matrix keeps nearby points apart)** Let $g : \mathbb{R}^p \to \mathbb{R}^p$ have [continuous](vector-calculus-hessian.llms.md#def-continuous-several) [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), and let $\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ be its [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. Let $\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})$ be an [invertible matrix](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-invertible-matrix). Then some [closed ball](vector-calculus-hessian.llms.md#def-closed-ball) around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$ and some positive number $m$ have this property: for every two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the [ball](vector-calculus-hessian.llms.md#def-ball), the distance between their values is at least $m$ times the distance between the points,
>
> $$\mathopen{}\left\lVert g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right\rVert\mathclose{} \ge m \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}.
> \tag{1}$$
>
> Also, $\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is [invertible](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-invertible-matrix) at every point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ of the ball.

> **NOTE:**
>
> *Proof*. **The choice of** $m$. The [Cauchy-Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz) for each [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) of a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\mathbf{A}$ shows that
>
> $$\mathopen{}\left\lVert\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{} \le {{\mathopen{}\left\lVert\mathbf{A}\right\rVert\mathclose{}}_{\mathrm{F}}} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{},
> \tag{2}$$
>
> where ${{\mathopen{}\left\lVert\mathbf{A}\right\rVert\mathclose{}}_{\mathrm{F}}}$ is the [Frobenius norm](https://morrison-lab.github.io/lads/linear-algebra-trace.html#def-frobenius-norm). Use this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) with $\mathbf{A} = {\mathopen{}\left(\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})\right)\mathclose{}}^{-1}$ and the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) $\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$. It shows that $\mathopen{}\left\lVert\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}$ is at least $2m \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}$, where $\frac{1}{2m} = {{\mathopen{}\left\lVert{\mathopen{}\left(\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})\right)\mathclose{}}^{-1}\right\rVert\mathclose{}}_{\mathrm{F}}}$. The [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative) are [continuous](vector-calculus-hessian.llms.md#def-continuous-several). So there is a small [closed ball](vector-calculus-hessian.llms.md#def-closed-ball) around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$. On it, each of them differs from its value at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$ by at most $\frac{m}{p}$.
>
> **Distances.** Let $D(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - \mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. Take two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ of the [ball](vector-calculus-hessian.llms.md#def-ball). The mean value theorem along the segment between them [\[1\]](#ref-wikipedia_mean_value_theorem) applies to each entry of $D$. So $D(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - D(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) = \mathbf{M}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$ for a matrix $\mathbf{M}$ with no entry above $\frac{m}{p}$ in [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value). It has $p^2$ entries, so its Frobenius norm is at most $m$. The [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-triangle-inequality) gives
>
> $$\begin{aligned}
> &\mathopen{}\left\lVert g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right\rVert\mathclose{}
> \\
> &\quad \ge \mathopen{}\left\lVert\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right\rVert\mathclose{} - \mathopen{}\left\lVert D(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - D(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right\rVert\mathclose{}
> \\
> &\quad \ge 2m \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{} - m \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}.
> \end{aligned}
> \tag{3}$$
>
> **The [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix).** In the same way, $\mathopen{}\left\lVert\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}$ is at least $2m \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{} - m \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}$ at every point of the ball. So $\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ only for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, and $\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is invertible.

> **NOTE:**
>
> **Example 1 (Polar coordinates)** A [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the plane at distance $r$ from the origin and at [angle](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-angle) $\theta$ has the [coordinates](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-coordinates)
>
> $$g(r, \theta) = \begin{bmatrix}r\, {\cos\mathopen{}\left(\theta\right)\mathclose{}} \\ r\, {\sin\mathopen{}\left(\theta\right)\mathclose{}}\end{bmatrix}.
> \tag{4}$$
>
> The [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) is
>
> $$\mathbf{J}(r, \theta) = \begin{bmatrix}{\cos\mathopen{}\left(\theta\right)\mathclose{}} & -r\, {\sin\mathopen{}\left(\theta\right)\mathclose{}} \\ {\sin\mathopen{}\left(\theta\right)\mathclose{}} & r\, {\cos\mathopen{}\left(\theta\right)\mathclose{}}\end{bmatrix}.
> \tag{5}$$
>
> Its [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) is $r$. So [the matrix is invertible](https://morrison-lab.github.io/lads/linear-algebra-determinant-row-operations.html#thm-det-invertible) everywhere except at the origin. [Figure 1](#fig-polar-coordinates) shows a grid around $r = 2$ and its image. No two points of the small grid land on the same point. At the origin, every angle gives the same point.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > distances <- seq(
> >   from = 1.5,
> >   to = 2.5,
> >   by = 0.25
> > )
> > angles <- seq(
> >   from = 0.3,
> >   to = 1.3,
> >   by = 0.25
> > )
> > panel_names <- c("Distance and angle", "Place in the plane")
> > angle_rows <- tibble::tibble(angle = angles)
> > grid_points <- tibble::tibble(distance = distances) |>
> >   dplyr::cross_join(angle_rows)
> > before <- grid_points |>
> >   dplyr::mutate(
> >     panel = panel_names[1],
> >     across = distance,
> >     up = angle
> >   )
> > after <- grid_points |>
> >   dplyr::mutate(
> >     panel = panel_names[2],
> >     across = distance * cos(angle),
> >     up = distance * sin(angle)
> >   )
> > both <- dplyr::bind_rows(before, after) |>
> >   labelled::set_variable_labels(
> >     across = "First coordinate",
> >     up = "Second coordinate"
> >   )
> > both |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = across,
> >     y = up
> >   ) +
> >   ggplot2::geom_path(
> >     mapping = ggplot2::aes(group = distance),
> >     colour = "#0072B2"
> >   ) +
> >   ggplot2::geom_path(
> >     mapping = ggplot2::aes(group = angle),
> >     colour = "#CC3377",
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point() +
> >   ggplot2::facet_wrap(
> >     facets = "panel",
> >     scales = "free"
> >   )
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > distances = np.linspace(1.5, 2.5, 5)
> > angles = np.linspace(0.3, 1.3, 5)
> > distance_grid, angle_grid = np.meshgrid(distances, angles)
> > across = distance_grid * np.cos(angle_grid)
> > up = distance_grid * np.sin(angle_grid)
> > panels = {
> >     "Distance and angle": (distance_grid, angle_grid),
> >     "Place in the plane": (across, up),
> > }
> >
> > fig, axes = plt.subplots(1, 2, figsize=(7, 3.5), layout="constrained")
> > named_panels = panels.items()
> > for ax, (name, (first, second)) in zip(axes, named_panels, strict=True):
> >     ax.plot(first, second, color="#0072B2")
> >     ax.plot(first.T, second.T, color="#CC3377", linestyle="--")
> >     ax.plot(first, second, "ko", markersize=4)
> >     ax.set_title(name)
> >     ax.set_xlabel("First coordinate")
> >     ax.set_ylabel("Second coordinate")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Two panels. The first has a square grid of lines for distances 1.5 to 2.5 and angles 0.3 to 1.3. The second has the image of the grid, a curved patch between two arcs. Lines that cross in the first panel cross in the second, and no two crossings coincide.](optimization-implicit-functions_files/figure-html/polar-coordinates-r-1.png)](optimization-implicit-functions_files/figure-html/polar-coordinates-r-1.png "Figure 1: A grid of distances and angles, and the places in the plane that it describes. Each solid curve has one distance. Each dashed line has one angle.")
> >
> > ## Python
> >
> > [![Two panels. The first has a square grid of lines for distances 1.5 to 2.5 and angles 0.3 to 1.3. The second has the image of the grid, a curved patch between two arcs. Lines that cross in the first panel cross in the second, and no two crossings coincide.](optimization-implicit-functions_files/figure-html/polar-coordinates-python-1.png)](optimization-implicit-functions_files/figure-html/polar-coordinates-python-1.png "Figure 1: A grid of distances and angles, and the places in the plane that it describes. Each solid curve has one distance. Each dashed line has one angle.")
> >
> > Figure 1: A grid of distances and [angles](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-angle), and the places in the plane that it describes. Each solid curve has one distance. Each dashed [line](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#def-hyperplane) has one angle.

> **NOTE:**
>
> **Theorem 1 (Inverse function theorem: a function with an invertible Jacobian matrix can be undone nearby)** Let $g : \mathbb{R}^p \to \mathbb{R}^p$ have [continuous](vector-calculus-hessian.llms.md#def-continuous-several) [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative). Let its [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) $\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})$ be an [invertible matrix](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-invertible-matrix), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} = g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})$. Then there are a [closed ball](vector-calculus-hessian.llms.md#def-closed-ball) $B$ around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$ and a [ball](vector-calculus-hessian.llms.md#def-ball) $C$ around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$ such that, for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ in $C$, exactly one $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ in $B$ has $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ [\[2\]](#ref-wikipedia_inverse_function_theorem). Each entry of this $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is [differentiable at](vector-calculus-differentiability.llms.md#def-differentiable-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$ as a function of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, and their Jacobian matrix there is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})$:
>
> $$\left.{\frac{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}{\partial {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top}}}\right|_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}} = {\mathopen{}\left(\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})\right)\mathclose{}}^{-1} \tag{6}$$

> **NOTE:**
>
> *Proof*. Let $B$ be the [closed ball](vector-calculus-hessian.llms.md#def-closed-ball) of [Lemma 1](#lem-inverse-distances), let $r$ be its radius, and let $m$ be the number in that lemma. Let $C$ be the [ball](vector-calculus-hessian.llms.md#def-ball) of radius $\frac{mr}{2}$ around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$.
>
> **At most one.** If two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of $B$ have the same value $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, then [Equation 1](#eq-inverse-distances) says that their distance is $0$.
>
> **At least one.** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ be in $C$. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {\mathopen{}\left\lVert g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}}^2$ is [continuous](vector-calculus-hessian.llms.md#def-continuous-several). So [it has a minimizer on the closed ball](optimization-existence.llms.md#thm-extreme-value). At the center, $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}) < {\mathopen{}\left(\frac{mr}{2}\right)\mathclose{}}^{2}$. At a [boundary point](optimization-existence.llms.md#def-boundary-point) of $B$, $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is at least $mr$ away from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$. So it is more than $\frac{mr}{2}$ away from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$. So the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) is not a boundary point, and [the gradient of](optimization-optimality.llms.md#thm-first-order-condition) $f$ is zero there:
>
> $$2\, {\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})}^{\top} \mathopen{}\left(g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}
> \tag{7}$$
>
> The [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is [invertible](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-invertible-matrix), and [so is its transpose](https://morrison-lab.github.io/lads/linear-algebra-cofactors.html#thm-det-transpose). So $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$.
>
> **The [derivative](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix).** [Each entry of](vector-calculus-differentiability.llms.md#thm-continuous-partials-differentiable) $g$ is differentiable. So
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} = \mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}) + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}},
> \tag{8}$$
>
> where $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}\right\rVert\mathclose{}$ is at most any chosen [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}\right\rVert\mathclose{}$ once $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is very close to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$. By [Equation 1](#eq-inverse-distances), $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}\right\rVert\mathclose{}$ is at most $\frac{1}{m} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right\rVert\mathclose{}$. Solving for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$ gives ${\mathopen{}\left(\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})\right)\mathclose{}}^{-1}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}})$ minus ${\mathopen{}\left(\mathbf{J}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}})\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}$. The second part is also at most any chosen fraction of $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right\rVert\mathclose{}$ once $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ is very close to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$.

> **NOTE:**
>
> **Example 2 (The distance and angle of a nearby point)** At $r = 2$ and $\theta = 0$, the [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) in [Equation 5](#eq-polar-jacobian) and its [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) are
>
> $$\mathbf{J} = \begin{bmatrix}1 & 0 \\ 0 & 2\end{bmatrix},
> \quad
> {\mathbf{J}^{-1}} = \begin{bmatrix}1 & 0 \\ 0 & 0.5\end{bmatrix}.
> \tag{9}$$
>
> The [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) there is $(2, 0)$. Move it up by $0.1$, to $(2, 0.1)$. [The inverse](#thm-inverse-function) says that the distance from the origin stays about the same and that the [angle](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-angle) grows by about $0.05$. The exact distance is $\sqrt{4.01} \approx 2.0025$. The exact angle is about $0.04996$.

# 2 Equations that define a function

> **NOTE:**
>
> **Theorem 2 (Implicit function theorem: an equation defines some of its variables as functions of the others)** Let $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}})$ have $q$ entries with [continuous](vector-calculus-hessian.llms.md#def-continuous-several) [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), where $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ has $p$ entries and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ has $q$. Let $\mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}$ and $\mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}$ be its [Jacobian matrices](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$. Let $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. Let $\mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}})$ be an [invertible matrix](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-invertible-matrix). Then for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ near $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$, exactly one $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ near $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$ has $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ [\[3\]](#ref-wikipedia_implicit_function_theorem). Each entry of this $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ is [differentiable at](vector-calculus-differentiability.llms.md#def-differentiable-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$ as a function of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$:
>
> $$\left.{\frac{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}{\partial {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top}}}\right|_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}} = -{\mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}^{-1}} \mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} \tag{10}$$
>
> Both [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) on the right are taken at $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}})$.

> **NOTE:**
>
> *Proof*. Let $G(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) = \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}})\right)\mathclose{}$. It keeps $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and replaces $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ by the value of $g$. Its [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) turns a step $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}})$ into $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}, \mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}+ \mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}})$. If that result is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and $\mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. The [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}$ is [invertible](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-invertible-matrix), so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ too. So [the Jacobian matrix of](https://morrison-lab.github.io/lads/linear-algebra-diagonalization.html#thm-invertible-rank) $G$ is invertible.
>
> [So](#thm-inverse-function) $G$ can be undone near $G(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}) = (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}})$. For $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ near $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$, exactly one [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) near $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}})$ has the value $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}})$. Its first part is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, and its second part is the $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ that solves $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. That $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ is [differentiable](vector-calculus-differentiability.llms.md#def-differentiable-several), again by [Theorem 1](#thm-inverse-function). A step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ comes with the step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$ that keeps the value of $g$ at zero:
>
> $$\mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}+ \mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}
> \tag{11}$$
>
> Solving for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$ gives $-{\mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}^{-1}} \mathbf{J}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$.

> **NOTE:**
>
> **Example 3 (A minimizer that moves with a setting of the problem)** Let $f(z) = \frac{z^4}{4} + \frac{z^2}{2} - t z$, where $t$ is a setting that we choose. The [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) is where the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is zero:
>
> $$z^3 + z - t = 0
> \tag{12}$$
>
> No short [formula](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression) gives $z$ from $t$. The left side has [partial derivative](vector-calculus-gradients.llms.md#def-partial-derivative) $3z^2 + 1$ in $z$ and $-1$ in $t$. The first is never zero. So [the equation defines](#thm-implicit-function) $z$ as a function of $t$, with [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative)
>
> $$\frac{d z}{d t} = \frac{1}{3z^2 + 1}.
> \tag{13}$$
>
> At $t = 2$ the minimizer is $z = 1$. The derivative there is $\frac{1}{4}$. So at $t = 2.4$ the minimizer is near $1.1$. The exact value is about $1.093$. [Figure 2](#fig-implicit-minimizer) shows the minimizer for other values of $t$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > minimizers <- seq(
> >   from = 0,
> >   to = 1.52,
> >   by = 0.01
> > )
> > solution_rows <- tibble::tibble(minimizer = minimizers) |>
> >   dplyr::mutate(
> >     setting = minimizer^3 + minimizer,
> >     tangent = 1 + (setting - 2) / 4
> >   ) |>
> >   labelled::set_variable_labels(
> >     setting = "Setting, t",
> >     minimizer = "Minimizer, z",
> >     tangent = "Minimizer, z"
> >   )
> > touching_point <- tibble::tibble(
> >   setting = 2,
> >   minimizer = 1
> > )
> > solution_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = setting,
> >     y = minimizer
> >   ) +
> >   ggplot2::geom_line(colour = "#0072B2") +
> >   ggplot2::geom_line(
> >     mapping = ggplot2::aes(y = tangent),
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(
> >     data = touching_point,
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
> > minimizers = np.linspace(0, 1.52, 153)
> > settings = minimizers**3 + minimizers
> > tangent = 1 + (settings - 2) / 4
> >
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > ax.plot(settings, minimizers, color="#0072B2")
> > ax.plot(settings, tangent, color="black", linestyle="--")
> > ax.plot(2, 1, "ko")
> > ax.set_xlabel("Setting, t")
> > ax.set_ylabel("Minimizer, z")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A rising curve of the minimizer against the setting t from 0 to 5. It starts at 0, passes through a dot at t = 2 and z = 1, and bends down. A dashed straight line touches the curve at the dot and lies above it on both sides.](optimization-implicit-functions_files/figure-html/implicit-minimizer-r-3.png)](optimization-implicit-functions_files/figure-html/implicit-minimizer-r-3.png "Figure 2: The minimizer of \frac{z^4}{4} + \frac{z^2}{2} - t z for each setting t (solid). The dashed line has the slope \frac{1}{4} that the theorem gives at t = 2.")
> >
> > ## Python
> >
> > [![A rising curve of the minimizer against the setting t from 0 to 5. It starts at 0, passes through a dot at t = 2 and z = 1, and bends down. A dashed straight line touches the curve at the dot and lies above it on both sides.](optimization-implicit-functions_files/figure-html/implicit-minimizer-python-1.png)](optimization-implicit-functions_files/figure-html/implicit-minimizer-python-1.png "Figure 2: The minimizer of \frac{z^4}{4} + \frac{z^2}{2} - t z for each setting t (solid). The dashed line has the slope \frac{1}{4} that the theorem gives at t = 2.")
> >
> > Figure 2: The [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of $\frac{z^4}{4} + \frac{z^2}{2} - t z$ for each setting $t$ (solid). The dashed [line](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#def-hyperplane) has the [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) $\frac{1}{4}$ that [the theorem](#thm-implicit-function) gives at $t = 2$.

# References

\[1\]

Wikipedia contributors, “Mean value theorem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Mean_value_theorem>

\[2\]

Wikipedia contributors, “Inverse function theorem — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Inverse_function_theorem>

\[3\]

Wikipedia contributors, “Implicit function theorem — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Implicit_function_theorem>

Back to top
