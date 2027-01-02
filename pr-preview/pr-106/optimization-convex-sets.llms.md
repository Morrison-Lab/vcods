# Convex Sets and Functions

Code

Published

Last modified: 2027-01-01 18:04:29 (PST)

> **NOTE:**
>
> This section is adapted from the convexity part of Zhou [\[1\]](#ref-zhou2024optim), used under the MIT License (see the license text in [Linear Algebra](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#sec-subspaces)). The source states the first-order test (in one direction) and the second-derivative test for convexity without proof; here both directions of the first-order test are proved, and the second-derivative test is proved from the Taylor theorem of [Section 1 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#sec-optimality-vector). The source defines both concave and strictly concave as “$-f$ is strictly convex”; here $f$ is concave when $-f$ is convex. The source states that an intersection of convex sets is convex and that a maximum of convex functions is convex for any finite number of them; here each is stated for two and the general case follows by induction. These parts of the source are not part of this section:
>
> - its catalogs of convex sets and convex functions, including the positive semidefinite matrices and $-\log \det$
> - intersections of infinitely many convex sets, and suprema of infinitely many convex functions
> - its examples, exercises and figures, including the multivariate normal maximum likelihood example

# 1 Convex sets

> **NOTE:**
>
> **Definition 1 (Convex set)** A [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $K \subseteq \mathbb{R}^p$ is **convex** if for all $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in K$ and all $t \in [0, 1]$, the point $t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ is in $K$: $K$ contains the whole [line segment](https://morrison-lab.github.io/mds/algebra-convexity.html#def-line-segment) between any two of its points [\[2\]](#ref-wikipedia_convex_set).

> **NOTE:**
>
> **Example 1 (Convex sets)**  
>
> - $\mathbb{R}^p$ is convex, and so is any set with at most one point.
>
> - The [closed ball](vector-calculus-hessian.llms.md#def-closed-ball) $B = \mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}: \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} \le r\right\}\mathclose{}$ is convex: for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in B$ and $t \in [0, 1]$,
>
>   $$\begin{aligned}
>   \mathopen{}\left\lVert t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}
>   &\le \mathopen{}\left\lVert t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} + \mathopen{}\left\lVert(1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}
>   && \text{(triangle inequality)}
>   \\
>   &= t\,\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} + (1 - t)\,\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}
>   && \text{(norm of a multiple; } t, 1 - t \ge 0 \text{)}
>   \\
>   &\le t\,r + (1 - t)\,r
>   && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in B \text{)}
>   \\
>   &= r.
>   && \text{(arithmetic)}
>   \end{aligned}$$
>
>   The first step is the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-triangle-inequality), and the second uses [the norm of a multiple](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-norm-properties).

> **NOTE:**
>
> **Example 2 (A set that is not convex)** $K = \mathopen{}\left\{x \in \mathbb{R}: \mathopen{}\left|x\right|\mathclose{} \ge 1\right\}\mathclose{}$ is not convex: $-1$ and $1$ are in $K$, but with $t = \tfrac{1}{2}$ the point $\tfrac{1}{2}(-1) + \tfrac{1}{2}(1) = 0$ is not.

> **NOTE:**
>
> Show code
>
> ``` downlit
> cs_angle_fc <- seq(0, 2 * pi, length.out = 201)
> cs_cos_fc <- cos(cs_angle_fc)
> cs_sin_fc <- sin(cs_angle_fc)
> cs_disk_fc <- tibble::tibble(x1 = cs_cos_fc, x2 = cs_sin_fc)
> cs_points_x1_fc <- c(-0.7, 0.6)
> cs_points_x2_fc <- c(-0.4, 0.5)
> cs_points_fc <- tibble::tibble(x1 = cs_points_x1_fc, x2 = cs_points_x2_fc)
> cs_segment_fc <- tibble::tibble(
>   x1 = -0.7, x2 = -0.4, x1_end = 0.6, x2_end = 0.5
> )
> cs_aes_fc <- ggplot2::aes(x1, x2)
> cs_seg_aes_fc <- ggplot2::aes(xend = x1_end, yend = x2_end)
> ggplot2::ggplot(cs_disk_fc, cs_aes_fc) +
>   ggplot2::geom_polygon(fill = "#0072B2", alpha = 0.15, colour = "#0072B2") +
>   ggplot2::geom_segment(
>     data = cs_segment_fc, mapping = cs_seg_aes_fc, colour = "#D55E00"
>   ) +
>   ggplot2::geom_point(data = cs_points_fc, colour = "#D55E00", size = 3) +
>   ggplot2::coord_fixed() +
>   ggplot2::labs(x = "x1", y = "x2")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> cs_angle_fc = np.linspace(0, 2 * np.pi, 201)
> cs_x1_fc = np.array([-0.7, 0.6])
> cs_x2_fc = np.array([-0.4, 0.5])
> fig, ax = plt.subplots(figsize=(4, 4), layout="constrained")
> ax.fill(np.cos(cs_angle_fc), np.sin(cs_angle_fc), color="#0072B2", alpha=0.15)
> ax.plot(np.cos(cs_angle_fc), np.sin(cs_angle_fc), color="#0072B2")
> ax.plot(cs_x1_fc, cs_x2_fc, "o-", color="#D55E00", markersize=8)
> ax.set_aspect("equal")
> ax.set_xlabel("x1")
> ax.set_ylabel("x2")
> plt.show()
> ```
>
> ## R
>
> [![A blue-outlined disk of radius 1 centered at the origin, shaded light blue. Two vermilion circles mark points x and y inside it, joined by a vermilion segment that stays inside the disk.](optimization-convex-sets_files/figure-html/convex-set-r-1.png)](optimization-convex-sets_files/figure-html/convex-set-r-1.png "Figure 1: The closed ball of Example 1 in \mathbb{R}^2 with r = 1. The segment between two of its points stays in the ball, as a convex set requires.")
>
> ## Python
>
> [![A blue-outlined disk of radius 1 centered at the origin, shaded light blue. Two vermilion circles mark points x and y inside it, joined by a vermilion segment that stays inside the disk.](optimization-convex-sets_files/figure-html/convex-set-python-1.png)](optimization-convex-sets_files/figure-html/convex-set-python-1.png "Figure 1: The closed ball of Example 1 in \mathbb{R}^2 with r = 1. The segment between two of its points stays in the ball, as a convex set requires.")
>
> Figure 1: The [closed ball](vector-calculus-hessian.llms.md#def-closed-ball) of [Example 1](#exm-convex-set) in $\mathbb{R}^2$ with $r = 1$. The segment between two of its points stays in the ball, as a [convex set](#def-convex-set) requires.

> **NOTE:**
>
> **Definition 2 (Half-plane)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}} \in \mathbb{R}^2$ be a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) other than the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector), and let $c$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). A **half-plane** is a [closed half-space](https://morrison-lab.github.io/lads/linear-algebra-affine-subspaces.html#def-closed-half-space) of $\mathbb{R}^2$ [\[3\]](#ref-wikipedia_half_space_geometry), [\[4\]](#ref-wiktionary_half_plane):
>
> $$H \stackrel{\text{def}}{=}\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} \ge c\right\}\mathclose{}.
> \tag{1}$$
>
> It is one side of the line $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} = c\right\}\mathclose{}$, together with the line.

> **NOTE:**
>
> **Example 3 (The right half-plane)** With $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}} = {(1, 0)}^{\top}$ and $c = 0$, the [half-plane](#def-half-plane) $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : x_1 \ge 0\right\}\mathclose{}$ holds every [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) on or to the right of the $x_2$-axis. [Figure 2](#fig-half-plane) shows three vectors as dots:
>
> - ${(1, 5)}^{\top}$ is in the half-plane, since $1 \ge 0$.
> - ${(0, -3)}^{\top}$ is in the half-plane, on its edge.
> - ${(-1, 0)}^{\top}$ is not, since $-1 < 0$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > half_points <- tibble::tribble(
> >   ~x1, ~x2, ~shape,
> >   1, 5, 19,
> >   0, -3, 19,
> >   -1, 0, 1
> > ) |>
> >   labelled::set_variable_labels(
> >     x1 = "First coordinate, x1",
> >     x2 = "Second coordinate, x2"
> >   )
> > axis_limits <- c(-6, 6)
> > half_points |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x1, y = x2, shape = shape) +
> >   ggplot2::annotate(
> >     "rect",
> >     xmin = 0,
> >     xmax = Inf,
> >     ymin = -Inf,
> >     ymax = Inf,
> >     fill = "#0072B2",
> >     alpha = 0.15
> >   ) +
> >   ggplot2::geom_vline(xintercept = 0, colour = "#0072B2") +
> >   ggplot2::geom_point(colour = "#D55E00", size = 3) +
> >   ggplot2::scale_shape_identity() +
> >   ggplot2::coord_fixed(xlim = axis_limits, ylim = axis_limits)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > fig, ax = plt.subplots(figsize=(4, 4), layout="constrained")
> > ax.axvspan(0, 6, color="#0072B2", alpha=0.15)
> > ax.axvline(0, color="#0072B2")
> > ax.plot([1, 0], [5, -3], "o", color="#D55E00", markersize=8)
> > ax.plot([-1], [0], "o", color="#D55E00", markersize=8, fillstyle="none")
> > limits = ax.axis([-6, 6, -6, 6])
> > ax.set_aspect("equal")
> > ax.set_xlabel("First coordinate, x1")
> > ax.set_ylabel("Second coordinate, x2")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![The right half of the plane is shaded light blue, and a vertical blue line at x1 equal to 0 marks its edge. Filled vermilion dots mark (1, 5) inside the shading and (0, -3) on the line. An open circle marks (-1, 0) to the left of the line.](optimization-convex-sets_files/figure-html/half-plane-r-3.png)](optimization-convex-sets_files/figure-html/half-plane-r-3.png "Figure 2: The right half-plane (shaded) holds its edge (blue line). The filled dots are in the half-plane, and the open one is not.")
> >
> > ## Python
> >
> > [![The right half of the plane is shaded light blue, and a vertical blue line at x1 equal to 0 marks its edge. Filled vermilion dots mark (1, 5) inside the shading and (0, -3) on the line. An open circle marks (-1, 0) to the left of the line.](optimization-convex-sets_files/figure-html/half-plane-python-1.png)](optimization-convex-sets_files/figure-html/half-plane-python-1.png "Figure 2: The right half-plane (shaded) holds its edge (blue line). The filled dots are in the half-plane, and the open one is not.")
> >
> > Figure 2: The right [half-plane](#def-half-plane) (shaded) holds its edge (blue line). The filled dots are in the half-plane, and the open one is not.

> **NOTE:**
>
> **Theorem 1 (An intersection of convex sets is convex)** If $K_1$ and $K_2$ are convex subsets of $\mathbb{R}^p$ ([Definition 1](#def-convex-set)), then $K_1 \cap K_2$ is convex.

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in K_1 \cap K_2$ and $t \in [0, 1]$. Then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in K_1$, so $t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in K_1$, since $K_1$ is convex; in the same way $t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in K_2$. So $t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in K_1 \cap K_2$.

> **NOTE:**
>
> **Example 4 (Intersecting a ball with a half-plane)** The closed [unit ball](vector-calculus-hessian.llms.md#def-unit-ball) in $\mathbb{R}^2$ is [convex](optimization-convex-sets.llms.md#def-convex-set) ([Example 1](#exm-convex-set)), and so is the [half-plane](#def-half-plane) $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}: x_1 \ge 0\right\}\mathclose{}$: if $x_1 \ge 0$ and $y_1 \ge 0$, then $t x_1 + (1 - t) y_1 \ge 0$ for $t \in [0, 1]$. By [Theorem 1](#thm-convex-intersection), the closed half-disk $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}: \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} \le 1,\ x_1 \ge 0\right\}\mathclose{}$ is convex. A union need not be convex: $\mathopen{}\left\{x \in \mathbb{R}: x \le -1\right\}\mathclose{}$ and $\mathopen{}\left\{x \in \mathbb{R}: x \ge 1\right\}\mathclose{}$ are convex, but their union is the set of [Example 2](#exm-not-convex-set).
>
> [Figure 3](#fig-convex-intersection) shows the half-disk.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > ci_angle_ci <- seq(-pi / 2, pi / 2, length.out = 101)
> > ci_half_x1_ci <- cos(ci_angle_ci)
> > ci_half_x2_ci <- sin(ci_angle_ci)
> > ci_half_ci <- tibble::tibble(x1 = ci_half_x1_ci, x2 = ci_half_x2_ci)
> > ci_full_angle_ci <- seq(0, 2 * pi, length.out = 201)
> > ci_full_x1_ci <- cos(ci_full_angle_ci)
> > ci_full_x2_ci <- sin(ci_full_angle_ci)
> > ci_full_ci <- tibble::tibble(x1 = ci_full_x1_ci, x2 = ci_full_x2_ci)
> > ci_edge_ci <- tibble::tibble(x1 = 0, x2 = -1, x1_end = 0, x2_end = 1)
> > ci_aes_ci <- ggplot2::aes(x1, x2)
> > ci_seg_aes_ci <- ggplot2::aes(xend = x1_end, yend = x2_end)
> > ci_full_ci |>
> >   ggplot2::ggplot() +
> >   ci_aes_ci +
> >   ggplot2::geom_path(colour = "grey60") +
> >   ggplot2::geom_polygon(
> >     data = ci_half_ci, fill = "#0072B2", alpha = 0.25, colour = "#0072B2"
> >   ) +
> >   ggplot2::geom_segment(
> >     data = ci_edge_ci, mapping = ci_seg_aes_ci,
> >     colour = "#D55E00", linewidth = 1
> >   ) +
> >   ggplot2::coord_fixed() +
> >   ggplot2::labs(x = "x1", y = "x2")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > ci_full_py = np.linspace(0, 2 * np.pi, 201)
> > ci_half_py = np.linspace(-np.pi / 2, np.pi / 2, 101)
> > fig, ax = plt.subplots(figsize=(4, 4), layout="constrained")
> > ax.plot(np.cos(ci_full_py), np.sin(ci_full_py), color="grey")
> > ax.fill(np.cos(ci_half_py), np.sin(ci_half_py), color="#0072B2", alpha=0.25)
> > ax.plot(np.cos(ci_half_py), np.sin(ci_half_py), color="#0072B2")
> > ax.plot([0, 0], [-1, 1], color="#D55E00", linewidth=2)
> > ax.set_aspect("equal")
> > ax.set_xlabel("x1")
> > ax.set_ylabel("x2")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![A circle of radius 1 centered at the origin, drawn as a grey outline, with the right half of the disk, where x1 is at least 0, shaded blue and outlined in blue. A vermilion vertical segment along the x2 axis from -1 to 1 marks the edge of the half-plane x1 equal to 0.](optimization-convex-sets_files/figure-html/convex-intersection-r-3.png)](optimization-convex-sets_files/figure-html/convex-intersection-r-3.png "Figure 3: The closed half-disk (blue) is the intersection of the unit ball with the half-plane x_1 \ge 0 of Example 4. The vermilion segment is the edge of the half-plane. The half-disk is convex, as Theorem 1 states.")
> >
> > ## Python
> >
> > [![A circle of radius 1 centered at the origin, drawn as a grey outline, with the right half of the disk, where x1 is at least 0, shaded blue and outlined in blue. A vermilion vertical segment along the x2 axis from -1 to 1 marks the edge of the half-plane x1 equal to 0.](optimization-convex-sets_files/figure-html/convex-intersection-python-1.png)](optimization-convex-sets_files/figure-html/convex-intersection-python-1.png "Figure 3: The closed half-disk (blue) is the intersection of the unit ball with the half-plane x_1 \ge 0 of Example 4. The vermilion segment is the edge of the half-plane. The half-disk is convex, as Theorem 1 states.")
> >
> > Figure 3: The closed half-disk (blue) is the [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) of the [unit ball](vector-calculus-hessian.llms.md#def-unit-ball) with the [half-plane](#def-half-plane) $x_1 \ge 0$ of [Example 4](#exm-convex-intersection). The vermilion segment is the edge of the half-plane. The half-disk is [convex](optimization-convex-sets.llms.md#def-convex-set), as [Theorem 1](#thm-convex-intersection) states.

> **NOTE:**
>
> **Definition 3 (Convex hull, convex envelope)** The **convex hull** (or **convex envelope**) [\[5\]](#ref-wikipedia_convex_hull) of a [set](https://morrison-lab.github.io/mcs/sets.html#def-set) $S \subseteq \mathbb{R}^p$ is the set of points that lie in every [convex set](#def-convex-set) containing $S$:
>
> $$\operatorname{conv}(S) \stackrel{\text{def}}{=}\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p : \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in K \text{ for every convex } K \subseteq \mathbb{R}^p \text{ with } S \subseteq K\right\}\mathclose{}.$$

> **NOTE:**
>
> **Example 5 (The convex hull of three points is a triangle)** Let $S = \mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_1, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_2\right\}\mathclose{} \subseteq \mathbb{R}^2$, with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_1 = {(1, 0)}^{\top}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_2 = {(0, 1)}^{\top}$, and let $T = \mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : x_1 \ge 0,\ x_2 \ge 0,\ x_1 + x_2 \le 1\right\}\mathclose{}$, the filled triangle with corners $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_1$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_2$. Then $\operatorname{conv}(S) = T$: the [convex hull](#def-convex-hull) of $S$ is $T$.
>
> - **Inclusion** $\operatorname{conv}(S) \subseteq T$. $T$ is the [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-indexed-intersection) of three [half-planes](#def-half-plane), with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}} = {(1, 0)}^{\top}$, ${(0, 1)}^{\top}$ and ${(-1, -1)}^{\top}$, and $c = 0$, $0$ and $-1$. Each half-plane $H = \mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}: \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} \ge c\right\}\mathclose{}$ is [convex](#def-convex-set): for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in H$ and $t \in [0, 1]$,
>
>   $$\begin{aligned}
>   \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}} \cdot t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
>   &= t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
>   && \text{(the dot product is linear)}
>   \\
>   &\ge t c + (1 - t) c
>   && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in H \text{ and } t, 1 - t \ge 0 \text{)}
>   \\
>   &= c.
>   && \text{(arithmetic)}
>   \end{aligned}$$
>
>   So $T$ is convex, by [Theorem 1](#thm-convex-intersection) applied twice. $T$ contains $S$, so every point of $\operatorname{conv}(S)$ is in $T$.
>
> - **Inclusion** $T \subseteq \operatorname{conv}(S)$. Let $K$ be a [convex set](#def-convex-set) containing $S$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in T$, and let $s = x_1 + x_2$, so $0 \le s \le 1$. If $s = 0$, then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\in K$. Otherwise $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}/ s$ has $p_1 + p_2 = 1$ with $p_1, p_2 \ge 0$, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}} = p_1 \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_1 + (1 - p_1) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_2$ is in $K$, by convexity with $t = p_1$. Then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}} + (1 - s) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ is in $K$, by convexity with $t = s$. So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is in every convex set containing $S$.
>
> [Figure 4](#fig-convex-hull) shows $S$, $T$ and the two steps for one point of $T$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > ch_corner_x1_fc <- c(0, 1, 0)
> > ch_corner_x2_fc <- c(0, 0, 1)
> > ch_corners_fc <- tibble::tibble(x1 = ch_corner_x1_fc, x2 = ch_corner_x2_fc)
> > ch_path_x1_fc <- c(0, 0.2, 0.4)
> > ch_path_x2_fc <- c(0, 0.3, 0.6)
> > ch_path_fc <- tibble::tibble(x1 = ch_path_x1_fc, x2 = ch_path_x2_fc)
> > ch_marks_x1_fc <- c(0.2, 0.4)
> > ch_marks_x2_fc <- c(0.3, 0.6)
> > ch_marks_label_fc <- c("x", "p")
> > ch_marks_fc <- tibble::tibble(
> >   x1 = ch_marks_x1_fc,
> >   x2 = ch_marks_x2_fc,
> >   label = ch_marks_label_fc
> > )
> > ch_aes_fc <- ggplot2::aes(x = x1, y = x2)
> > ch_label_aes_fc <- ggplot2::aes(x = x1, y = x2, label = label)
> > ggplot2::ggplot() +
> >   ggplot2::geom_polygon(
> >     data = ch_corners_fc, mapping = ch_aes_fc,
> >     fill = "#0072B2", alpha = 0.15, colour = "#0072B2"
> >   ) +
> >   ggplot2::geom_point(
> >     data = ch_corners_fc, mapping = ch_aes_fc,
> >     colour = "#0072B2", size = 3
> >   ) +
> >   ggplot2::geom_line(
> >     data = ch_path_fc, mapping = ch_aes_fc,
> >     colour = "#D55E00", linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(
> >     data = ch_marks_fc, mapping = ch_aes_fc,
> >     colour = "#D55E00", size = 3
> >   ) +
> >   ggplot2::geom_text(
> >     data = ch_marks_fc, mapping = ch_label_aes_fc,
> >     colour = "#D55E00", nudge_x = 0.07
> >   ) +
> >   ggplot2::coord_fixed() +
> >   ggplot2::labs(x = "x1", y = "x2")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > ch_x1_fc = [0, 1, 0]
> > ch_x2_fc = [0, 0, 1]
> > fig, ax = plt.subplots(figsize=(4, 4), layout="constrained")
> > ax.fill(ch_x1_fc, ch_x2_fc, color="#0072B2", alpha=0.15);
> > ax.plot(ch_x1_fc + [0], ch_x2_fc + [0], "o-", color="#0072B2", markersize=8);
> > ax.plot([0, 0.4], [0, 0.6], "--", color="#D55E00");
> > ax.plot([0.2, 0.4], [0.3, 0.6], "o", color="#D55E00", markersize=8);
> > ax.annotate("x", (0.2, 0.3), xytext=(6, 0), textcoords="offset points",
> >             color="#D55E00");
> > ax.annotate("p", (0.4, 0.6), xytext=(6, 0), textcoords="offset points",
> >             color="#D55E00");
> > ax.set_aspect("equal");
> > ax.set_xlabel("x1");
> > ax.set_ylabel("x2");
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![A light blue filled triangle with blue corners at (0, 0), (1, 0) and (0, 1). A vermilion point p at (0.4, 0.6) sits on the edge from (1, 0) to (0, 1). A dashed vermilion segment runs from the origin to p, passing through a second vermilion point x at (0.2, 0.3), halfway along it.](optimization-convex-sets_files/figure-html/convex-hull-r-3.png)](optimization-convex-sets_files/figure-html/convex-hull-r-3.png "Figure 4: The three blue corners are the set S of Example 5. The shaded triangle T is its convex hull. The point \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(0.2, 0.3)}^{\top} has s = 0.5. The point \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}} = {(0.4, 0.6)}^{\top} lies on the segment between \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_1 and \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_2, and \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} lies on the segment between \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} and \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}}.")
> >
> > ## Python
> >
> > [![A light blue filled triangle with blue corners at (0, 0), (1, 0) and (0, 1). A vermilion point p at (0.4, 0.6) sits on the edge from (1, 0) to (0, 1). A dashed vermilion segment runs from the origin to p, passing through a second vermilion point x at (0.2, 0.3), halfway along it.](optimization-convex-sets_files/figure-html/convex-hull-python-1.png)](optimization-convex-sets_files/figure-html/convex-hull-python-1.png "Figure 4: The three blue corners are the set S of Example 5. The shaded triangle T is its convex hull. The point \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(0.2, 0.3)}^{\top} has s = 0.5. The point \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}} = {(0.4, 0.6)}^{\top} lies on the segment between \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_1 and \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_2, and \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} lies on the segment between \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} and \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}}.")
> >
> > Figure 4: The three blue corners are the [set](https://morrison-lab.github.io/mcs/sets.html#def-set) $S$ of [Example 5](#exm-convex-hull). The shaded triangle $T$ is its [convex hull](#def-convex-hull). The point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(0.2, 0.3)}^{\top}$ has $s = 0.5$. The point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}} = {(0.4, 0.6)}^{\top}$ lies on the segment between $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_1$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}_2$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ lies on the segment between $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}}$.

> **NOTE:**
>
> **Theorem 2 (An open ball is convex)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 \in \mathbb{R}^p$ and $r > 0$. The [open ball](vector-calculus-hessian.llms.md#def-ball) of radius $r$ around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0$ is a [convex set](#def-convex-set).

> **NOTE:**
>
> *Proof*. Call the [open ball](vector-calculus-hessian.llms.md#def-ball) $B$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in B$ and $t \in [0, 1]$. The [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-triangle-inequality) and the [absolute homogeneity of the norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-norm-properties) give
>
> $$\begin{aligned}
> \mathopen{}\left\lVert t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0\right\rVert\mathclose{}
> &= \mathopen{}\left\lVert t (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0) + (1 - t) (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0)\right\rVert\mathclose{}
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 = t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 + (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 \text{)}
> \\
> &\le t \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0\right\rVert\mathclose{} + (1 - t) \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0\right\rVert\mathclose{}
> && \text{(triangle inequality and } t, 1 - t \ge 0 \text{)}
> \\
> &< r,
> && \text{(weighted mean of two numbers less than } r \text{)}
> \end{aligned}$$
>
> so $t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in B$.

> **NOTE:**
>
> **Example 6 (Halfway between two vectors of a ball)** Take the [open ball](vector-calculus-hessian.llms.md#def-ball) of radius $2$ around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 = {(1, 0)}^{\top}$. The [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(0, 1)}^{\top}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}= {(2, 1)}^{\top}$ are both at distance $\sqrt{2}$ from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0$, so both are in this open ball. Halfway between them is ${(1, 1)}^{\top}$, which is at distance $1$ from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0$, so it is in this open ball too. [Figure 5](#fig-ball-segment) draws all three.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > angle <- seq(0, 2 * pi, length.out = 201)
> > circle <- tibble::tibble(angle = angle) |>
> >   dplyr::mutate(x1 = 1 + 2 * cos(angle), x2 = 2 * sin(angle)) |>
> >   labelled::set_variable_labels(
> >     x1 = "First coordinate, x1",
> >     x2 = "Second coordinate, x2"
> >   )
> > segment_ends <- tibble::tribble(
> >   ~x1, ~x2,
> >   0, 1,
> >   1, 1,
> >   2, 1
> > )
> > circle |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x1, y = x2) +
> >   ggplot2::geom_path(colour = "#0072B2", linetype = "dashed") +
> >   ggplot2::geom_line(data = segment_ends, colour = "#D55E00") +
> >   ggplot2::geom_point(
> >     data = segment_ends,
> >     colour = "#D55E00",
> >     size = 3
> >   ) +
> >   ggplot2::annotate("point", x = 1, y = 0, shape = 4, size = 3) +
> >   ggplot2::coord_fixed()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > angle = np.linspace(0, 2 * np.pi, 201)
> > circle_x1 = 1 + 2 * np.cos(angle)
> > circle_x2 = 2 * np.sin(angle)
> > fig, ax = plt.subplots(figsize=(4, 4), layout="constrained")
> > ax.plot(circle_x1, circle_x2, "--", color="#0072B2")
> > ax.plot([0, 1, 2], [1, 1, 1], "o-", color="#D55E00")
> > ax.plot([1], [0], "x", color="black", markersize=8)
> > ax.set_aspect("equal")
> > ax.set_xlabel("First coordinate, x1")
> > ax.set_ylabel("Second coordinate, x2")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A dashed blue circle of radius 2 around (1, 0). A vermilion segment joins the dots (0, 1) and (2, 1) inside it, with a third dot at the midpoint (1, 1). A black cross marks the center.](optimization-convex-sets_files/figure-html/ball-segment-r-3.png)](optimization-convex-sets_files/figure-html/ball-segment-r-3.png "Figure 5: The segment between the two vectors stays inside the open ball. The cross marks the center \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0.")
> >
> > ## Python
> >
> > [![A dashed blue circle of radius 2 around (1, 0). A vermilion segment joins the dots (0, 1) and (2, 1) inside it, with a third dot at the midpoint (1, 1). A black cross marks the center.](optimization-convex-sets_files/figure-html/ball-segment-python-1.png)](optimization-convex-sets_files/figure-html/ball-segment-python-1.png "Figure 5: The segment between the two vectors stays inside the open ball. The cross marks the center \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0.")
> >
> > Figure 5: The segment between the two [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) stays inside the [open ball](vector-calculus-hessian.llms.md#def-ball). The cross marks the center $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0$.

# 2 Functions that are convex on a set

> **NOTE:**
>
> **Definition 4 (Convex function on a set)** Let $K \subseteq \mathbb{R}^p$ be a [convex set](#def-convex-set). A function $f : \mathbb{R}^p \to \mathbb{R}$ is **convex on** $K$ if
>
> $$f(t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \le t f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + (1 - t) f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$$
>
> [for all](https://morrison-lab.github.io/mcs/proof-writing.html#def-universal-quantifier) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in K$ and all $t \in [0, 1]$.

> **NOTE:**
>
> **Example 7 (A function convex on an interval but not on the whole line)** Let $f(x) = {\min\mathopen{}\left(x^2, 1\right)\mathclose{}}$.
>
> - $f$ is [convex on](#def-convex-on) $[-1, 1]$, which is the [closed ball](vector-calculus-hessian.llms.md#def-closed-ball) of radius $1$ around $0$ and so [convex](#def-convex-set) by [Example 1](#exm-convex-set). For $x, y \in [-1, 1]$ and $t \in [0, 1]$, the point $t x + (1 - t) y$ is also in $[-1, 1]$, where $f$ agrees with $x^2$, so the defining [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality) of $f$ is the defining inequality of $x^2$, which holds by [the example of a strictly convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#exm-strictly-convex).
>
> - $f$ is not [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) on all of $\mathbb{R}$: with $x = 0$, $y = 2$ and $t = \tfrac{1}{2}$,
>
>   $$\begin{aligned}
>   f\mathopen{}\left(\tfrac{1}{2} \cdot 0 + \tfrac{1}{2} \cdot 2\right)\mathclose{}
>   &= f(1)
>   && \text{(} \tfrac{1}{2} \cdot 0 + \tfrac{1}{2} \cdot 2 = 1 \text{)}
>   \\
>   &= 1,
>   && \text{(} {\min\mathopen{}\left(1, 1\right)\mathclose{}} = 1 \text{)}
>   \end{aligned}$$
>
>   which is greater than $\tfrac{1}{2} f(0) + \tfrac{1}{2} f(2) = \tfrac{1}{2}$, since $f(0) = 0$ and $f(2) = 1$.
>
> In [Figure 6](#fig-convex-on), the [chord](https://morrison-lab.github.io/mds/algebra-convexity.html#def-chord) from $0$ to $2$ passes below the [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) at $1$, while every chord with both ends in $[-1, 1]$ lies on or above it.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > co_x_co <- seq(-2, 2.5, length.out = 451)
> > co_square_co <- co_x_co^2
> > co_f_co <- pmin(co_square_co, 1)
> > co_graph_co <- tibble::tibble(x = co_x_co, f = co_f_co)
> > co_chord_x_co <- c(0, 2)
> > co_chord_f_co <- c(0, 1)
> > co_chord_co <- tibble::tibble(x = co_chord_x_co, f = co_chord_f_co)
> > co_mid_x_co <- c(1, 1)
> > co_mid_f_co <- c(0.5, 1)
> > co_mid_co <- tibble::tibble(x = co_mid_x_co, f = co_mid_f_co)
> > co_mid_cols_co <- c("#D55E00", "#0072B2")
> > co_graph_co |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x, y = f) +
> >   ggplot2::annotate(
> >     "rect",
> >     xmin = -1, xmax = 1, ymin = -Inf, ymax = Inf,
> >     fill = "#0072B2", alpha = 0.1
> >   ) +
> >   ggplot2::geom_line(colour = "#0072B2") +
> >   ggplot2::geom_line(
> >     data = co_chord_co, colour = "#D55E00", linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(data = co_chord_co, colour = "#D55E00", size = 2) +
> >   ggplot2::geom_point(data = co_mid_co, colour = co_mid_cols_co, size = 2) +
> >   ggplot2::labs(x = "x", y = "f(x)") +
> >   ggplot2::theme_minimal()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > co_x_py = np.linspace(-2, 2.5, 451)
> > co_f_py = np.minimum(co_x_py**2, 1)
> > fig, ax = plt.subplots(figsize=(6, 3.5))
> > ax.axvspan(-1, 1, color="#0072B2", alpha=0.1)
> > ax.plot(co_x_py, co_f_py, color="#0072B2")
> > ax.plot([0, 2], [0, 1], "--o", color="#D55E00", markersize=4)
> > ax.plot([1], [0.5], "o", color="#D55E00", markersize=4)
> > ax.plot([1], [1], "o", color="#0072B2", markersize=4)
> > ax.set_xlabel("x")
> > ax.set_ylabel("f(x)")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![The graph of f(x) = min(x^2, 1) for x from -2 to 2.5: a parabola between -1 and 1, flat at height 1 outside. The interval from -1 to 1 is shaded. A dashed vermilion chord joins (0, 0) and (2, 1) and passes through (1, 0.5), below the graph's value 1 at x = 1.](optimization-convex-sets_files/figure-html/convex-on-r-3.png)](optimization-convex-sets_files/figure-html/convex-on-r-3.png "Figure 6: The graph of f(x) = {\min\mathopen{}\left(x^2, 1\right)\mathclose{}} from Example 7. On the shaded interval [-1, 1], f is x^2 and is convex on it. The dashed chord from 0 to 2 is at \tfrac{1}{2} above x = 1, below f(1) = 1.")
> >
> > ## Python
> >
> > [![The graph of f(x) = min(x^2, 1) for x from -2 to 2.5: a parabola between -1 and 1, flat at height 1 outside. The interval from -1 to 1 is shaded. A dashed vermilion chord joins (0, 0) and (2, 1) and passes through (1, 0.5), below the graph's value 1 at x = 1.](optimization-convex-sets_files/figure-html/convex-on-python-1.png)](optimization-convex-sets_files/figure-html/convex-on-python-1.png "Figure 6: The graph of f(x) = {\min\mathopen{}\left(x^2, 1\right)\mathclose{}} from Example 7. On the shaded interval [-1, 1], f is x^2 and is convex on it. The dashed chord from 0 to 2 is at \tfrac{1}{2} above x = 1, below f(1) = 1.")
> >
> > Figure 6: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of $f(x) = {\min\mathopen{}\left(x^2, 1\right)\mathclose{}}$ from [Example 7](#exm-convex-on). On the shaded [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval) $[-1, 1]$, $f$ is $x^2$ and is [convex on](#def-convex-on) it. The dashed [chord](https://morrison-lab.github.io/mds/algebra-convexity.html#def-chord) from $0$ to $2$ is at $\tfrac{1}{2}$ above $x = 1$, below $f(1) = 1$.

> **NOTE:**
>
> **Definition 5 (Function convex at a point)** Let $f : \mathbb{R}^p \to \mathbb{R}$ and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 \in \mathbb{R}^p$. $f$ is **convex at** $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0$ if there is an $r > 0$ such that $f$ is [convex on](#def-convex-on) the [open ball](vector-calculus-hessian.llms.md#def-ball) of radius $r$ around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0$.

> **NOTE:**
>
> **Example 8 (A function convex at one point and not at another)** Let $f(x) = {\min\mathopen{}\left(x^2, 1\right)\mathclose{}}$, as in [Example 7](#exm-convex-on).
>
> - $f$ is [convex at](#def-convex-at) $0$: the [open ball](vector-calculus-hessian.llms.md#def-ball) of radius $1$ around $0$ is $(-1, 1)$, a [subset](https://morrison-lab.github.io/mcs/sets.html#def-subset) of $[-1, 1]$, and $f$ is [convex on](#def-convex-on) $[-1, 1]$ by [Example 7](#exm-convex-on), so the defining [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality) holds [for all](https://morrison-lab.github.io/mcs/proof-writing.html#def-universal-quantifier) $x, y \in (-1, 1)$ as well.
>
> - $f$ is not convex at $1$. Take any $r > 0$, let $\varepsilon= \tfrac{1}{2} {\min\mathopen{}\left(r, 1\right)\mathclose{}}$, and take $x = 1 - \varepsilon$, $y = 1 + \varepsilon$ and $t = \tfrac{1}{2}$, so that $x$ and $y$ are in the open ball of radius $r$ around $1$ and $t x + (1 - t) y = 1$. Then $f(1) = 1$, while
>
>   $$\begin{aligned}
>   \tfrac{1}{2} f(1 - \varepsilon) + \tfrac{1}{2} f(1 + \varepsilon)
>   &= \tfrac{1}{2} (1 - \varepsilon)^2 + \tfrac{1}{2} \cdot 1
>   && \text{(} 0 < 1 - \varepsilon< 1 < 1 + \varepsilon\text{)}
>   \\
>   &< \tfrac{1}{2} + \tfrac{1}{2}
>   && \text{(} (1 - \varepsilon)^2 < 1 \text{)}
>   \\
>   &= 1,
>   && \text{(add)}
>   \end{aligned}$$
>
>   so the defining inequality fails on every open ball around $1$.
>
> In [Figure 7](#fig-convex-at), the [chord](https://morrison-lab.github.io/mds/algebra-convexity.html#def-chord) from $1 - \varepsilon$ to $1 + \varepsilon$ passes below the [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) at $1$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > ca_x_ca <- seq(0.4, 1.6, length.out = 241)
> > ca_square_ca <- ca_x_ca^2
> > ca_f_ca <- pmin(ca_square_ca, 1)
> > ca_graph_ca <- tibble::tibble(x = ca_x_ca, f = ca_f_ca)
> > ca_ends_ca <- c(0.75, 1.25)
> > ca_end_squares_ca <- ca_ends_ca^2
> > ca_end_f_ca <- pmin(ca_end_squares_ca, 1)
> > ca_chord_ca <- tibble::tibble(x = ca_ends_ca, f = ca_end_f_ca)
> > ca_chord_mid_ca <- mean(ca_end_f_ca)
> > ca_mid_x_ca <- c(1, 1)
> > ca_mid_f_ca <- c(ca_chord_mid_ca, 1)
> > ca_mid_ca <- tibble::tibble(x = ca_mid_x_ca, f = ca_mid_f_ca)
> > ca_mid_cols_ca <- c("#D55E00", "#0072B2")
> > ca_graph_ca |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x, y = f) +
> >   ggplot2::annotate(
> >     "rect",
> >     xmin = 0.5, xmax = 1.5, ymin = -Inf, ymax = Inf,
> >     fill = "#0072B2", alpha = 0.1
> >   ) +
> >   ggplot2::geom_line(colour = "#0072B2") +
> >   ggplot2::geom_line(
> >     data = ca_chord_ca, colour = "#D55E00", linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(data = ca_chord_ca, colour = "#D55E00", size = 2) +
> >   ggplot2::geom_point(data = ca_mid_ca, colour = ca_mid_cols_ca, size = 2) +
> >   ggplot2::labs(x = "x", y = "f(x)") +
> >   ggplot2::theme_minimal()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > ca_x_py = np.linspace(0.4, 1.6, 241)
> > ca_f_py = np.minimum(ca_x_py**2, 1)
> > ca_ends_py = np.array([0.75, 1.25])
> > ca_end_f_py = np.minimum(ca_ends_py**2, 1)
> > fig, ax = plt.subplots(figsize=(6, 3.5))
> > ax.axvspan(0.5, 1.5, color="#0072B2", alpha=0.1)
> > ax.plot(ca_x_py, ca_f_py, color="#0072B2")
> > ax.plot(ca_ends_py, ca_end_f_py, "--o", color="#D55E00", markersize=4)
> > ax.plot([1], [ca_end_f_py.mean()], "o", color="#D55E00", markersize=4)
> > ax.plot([1], [1], "o", color="#0072B2", markersize=4)
> > ax.set_xlabel("x")
> > ax.set_ylabel("f(x)")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![The graph of f(x) = min(x^2, 1) for x from 0.4 to 1.6: rising as x^2 up to x = 1, then flat at height 1. The open ball of radius 0.5 around 1, the interval from 0.5 to 1.5, is shaded. A dashed vermilion chord joins (0.75, 0.5625) and (1.25, 1) and passes through (1, 0.78125), below the graph's value 1 at x = 1.](optimization-convex-sets_files/figure-html/convex-at-r-3.png)](optimization-convex-sets_files/figure-html/convex-at-r-3.png "Figure 7: The graph of f(x) = {\min\mathopen{}\left(x^2, 1\right)\mathclose{}} near 1, from Example 8, with r = \tfrac{1}{2} and \varepsilon= \tfrac{1}{4}. The dashed chord from \tfrac{3}{4} to \tfrac{5}{4} stays inside the shaded open ball of radius r around 1, and is at \tfrac{25}{32} above x = 1, below f(1) = 1.")
> >
> > ## Python
> >
> > [![The graph of f(x) = min(x^2, 1) for x from 0.4 to 1.6: rising as x^2 up to x = 1, then flat at height 1. The open ball of radius 0.5 around 1, the interval from 0.5 to 1.5, is shaded. A dashed vermilion chord joins (0.75, 0.5625) and (1.25, 1) and passes through (1, 0.78125), below the graph's value 1 at x = 1.](optimization-convex-sets_files/figure-html/convex-at-python-1.png)](optimization-convex-sets_files/figure-html/convex-at-python-1.png "Figure 7: The graph of f(x) = {\min\mathopen{}\left(x^2, 1\right)\mathclose{}} near 1, from Example 8, with r = \tfrac{1}{2} and \varepsilon= \tfrac{1}{4}. The dashed chord from \tfrac{3}{4} to \tfrac{5}{4} stays inside the shaded open ball of radius r around 1, and is at \tfrac{25}{32} above x = 1, below f(1) = 1.")
> >
> > Figure 7: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of $f(x) = {\min\mathopen{}\left(x^2, 1\right)\mathclose{}}$ near $1$, from [Example 8](#exm-convex-at), with $r = \tfrac{1}{2}$ and $\varepsilon= \tfrac{1}{4}$. The dashed [chord](https://morrison-lab.github.io/mds/algebra-convexity.html#def-chord) from $\tfrac{3}{4}$ to $\tfrac{5}{4}$ stays inside the shaded [open ball](vector-calculus-hessian.llms.md#def-ball) of radius $r$ around $1$, and is at $\tfrac{25}{32}$ above $x = 1$, below $f(1) = 1$.

> **NOTE:**
>
> **Theorem 3 (The maximum of convex functions is convex)** If $f_1$ and $f_2$ are [convex functions](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) on $\mathbb{R}^p$, then $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \stackrel{\text{def}}{=}\max\mathopen{}\left\{f_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}), f_2(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\}\mathclose{}$ is convex.

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p$ and $t \in [0, 1]$. For $i = 1, 2$,
>
> $$\begin{aligned}
> f_i(t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> &\le t f_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + (1 - t) f_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> && \text{(} f_i \text{ is convex)}
> \\
> &\le t f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + (1 - t) f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}).
> && \text{(} f_i \le f \text{, and } t, 1 - t \ge 0 \text{)}
> \end{aligned}$$
>
> Both $f_1$ and $f_2$ at $t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ are at most $t f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + (1 - t) f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$, so their maximum $f(t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$ is too.

> **NOTE:**
>
> **Example 9 (A maximum is convex; a minimum need not be)**  
>
> - $f_1(x) = x$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), by the computation for $2x + 1$ in [the example of a strictly convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#exm-strictly-convex) with $2$ and $1$ replaced by $1$ and $0$, and $f_2(x) = x^2$ is convex by the same example, so $\max\mathopen{}\left\{x, x^2\right\}\mathclose{}$ is convex by [Theorem 3](#thm-convex-max).
>
> - The minimum of two convex functions need not be convex: $g(x) = \min\mathopen{}\left\{x^2, (x - 2)^2\right\}\mathclose{}$ has
>
>   $$\begin{aligned}
>   g(0) &= g(2) \\
>   &= 0,
>   \end{aligned}$$
>
>   but at the midpoint
>
>   $$\begin{aligned}
>   g(1) &= \min\mathopen{}\left\{1, 1\right\}\mathclose{} \\
>   &= 1 \\
>   &> \tfrac{1}{2} g(0) + \tfrac{1}{2} g(2) \\
>   &= 0.
>   \end{aligned}$$

> **NOTE:**
>
> Show code
>
> ``` downlit
> cm_x_fm <- seq(-1, 3, length.out = 201)
> cm_levels_fm <- c("max{x, x^2}", "min{x^2, (x - 2)^2}")
> cm_max_value_fm <- pmax(cm_x_fm, cm_x_fm^2)
> cm_min_value_fm <- pmin(cm_x_fm^2, (cm_x_fm - 2)^2)
> cm_max_fm <- tibble::tibble(
>   x = cm_x_fm, value = cm_max_value_fm, panel = cm_levels_fm[1]
> )
> cm_min_fm <- tibble::tibble(
>   x = cm_x_fm, value = cm_min_value_fm, panel = cm_levels_fm[2]
> )
> cm_main_fm <- dplyr::bind_rows(cm_max_fm, cm_min_fm)
> cm_main_fm$panel <- factor(cm_main_fm$panel, levels = cm_levels_fm)
> cm_square_value_fm <- cm_x_fm^2
> cm_line_fm <- tibble::tibble(
>   x = cm_x_fm, value = cm_x_fm, panel = cm_levels_fm[1], part = "x"
> )
> cm_square_fm <- tibble::tibble(
>   x = cm_x_fm, value = cm_square_value_fm, panel = cm_levels_fm[1],
>   part = "x^2"
> )
> cm_parts_fm <- dplyr::bind_rows(cm_line_fm, cm_square_fm)
> cm_parts_fm$panel <- factor(cm_parts_fm$panel, levels = cm_levels_fm)
> cm_chord_fm <- tibble::tibble(
>   x = 0, xend = 2, value = 0, panel = cm_levels_fm[2]
> )
> cm_chord_fm$panel <- factor(cm_chord_fm$panel, levels = cm_levels_fm)
> cm_mid_fm <- tibble::tibble(x = 1, value = 1, panel = cm_levels_fm[2])
> cm_mid_fm$panel <- factor(cm_mid_fm$panel, levels = cm_levels_fm)
> cm_aes_fm <- ggplot2::aes(x, value)
> cm_parts_aes_fm <- ggplot2::aes(group = part)
> cm_chord_aes_fm <- ggplot2::aes(xend = xend, yend = value)
> ggplot2::ggplot(cm_main_fm, cm_aes_fm) +
>   ggplot2::geom_line(
>     data = cm_parts_fm, mapping = cm_parts_aes_fm,
>     colour = "grey60", linewidth = 0.4
>   ) +
>   ggplot2::geom_line(colour = "#0072B2") +
>   ggplot2::geom_segment(
>     data = cm_chord_fm, mapping = cm_chord_aes_fm, colour = "#D55E00"
>   ) +
>   ggplot2::geom_point(data = cm_mid_fm, colour = "#D55E00", size = 3) +
>   ggplot2::facet_wrap(~panel, scales = "free_y") +
>   ggplot2::labs(x = "x", y = NULL)
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> cm_x_fm = np.linspace(-1, 3, 201)
> fig, axes = plt.subplots(1, 2, figsize=(7, 3.5), layout="constrained")
> axes[0].plot(cm_x_fm, cm_x_fm, color="grey", linewidth=0.8)
> axes[0].plot(cm_x_fm, cm_x_fm**2, color="grey", linewidth=0.8)
> axes[0].plot(cm_x_fm, np.maximum(cm_x_fm, cm_x_fm**2), color="#0072B2")
> axes[0].set_title("max{x, x^2}")
> axes[1].plot(cm_x_fm, np.minimum(cm_x_fm**2, (cm_x_fm - 2)**2), color="#0072B2")
> axes[1].plot([0, 2], [0, 0], "o-", color="#D55E00", markersize=6)
> axes[1].plot(1, 1, "o", color="#D55E00", markersize=8)
> axes[1].set_title("min{x^2, (x - 2)^2}")
> for ax in axes:
>     ax.set_xlabel("x")
> plt.show()
> ```
>
> ## R
>
> [![Two panels over x. Left: the lines x and x squared in thin grey and their pointwise maximum in blue, a curve that is convex. Right: the curve g of x, the smaller of x squared and x minus 2 squared, in blue, a double dip with a peak of 1 at x of 1. A vermilion segment along the x-axis joins the points (0, 0) and (2, 0) on the curve, and a vermilion circle at (1, 1) lies above that segment.](optimization-convex-sets_files/figure-html/convex-max-r-3.png)](optimization-convex-sets_files/figure-html/convex-max-r-3.png "Figure 8: The functions of Example 9. The maximum of the two convex functions on the left is again one. The minimum on the right is not: g(1) = 1 is above \tfrac{1}{2} g(0) + \tfrac{1}{2} g(2) = 0, the height of the segment.")
>
> ## Python
>
> [![Two panels over x. Left: the lines x and x squared in thin grey and their pointwise maximum in blue, a curve that is convex. Right: the curve g of x, the smaller of x squared and x minus 2 squared, in blue, a double dip with a peak of 1 at x of 1. A vermilion segment along the x-axis joins the points (0, 0) and (2, 0) on the curve, and a vermilion circle at (1, 1) lies above that segment.](optimization-convex-sets_files/figure-html/convex-max-python-1.png)](optimization-convex-sets_files/figure-html/convex-max-python-1.png "Figure 8: The functions of Example 9. The maximum of the two convex functions on the left is again one. The minimum on the right is not: g(1) = 1 is above \tfrac{1}{2} g(0) + \tfrac{1}{2} g(2) = 0, the height of the segment.")
>
> Figure 8: The [functions](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Example 9](#exm-convex-max). The [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of the two [convex functions](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) on the left is again one. The [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) on the right is not: $g(1) = 1$ is above $\tfrac{1}{2} g(0) + \tfrac{1}{2} g(2) = 0$, the height of the segment.

# 3 Epigraphs

> **NOTE:**
>
> **Definition 6 (Epigraph)** The **epigraph** [\[6\]](#ref-wikipedia_epigraph_mathematics) of $f : \mathbb{R}^p \to \mathbb{R}$ is the [set](https://morrison-lab.github.io/mcs/sets.html#def-set) of points on or over its [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph),
>
> $$\operatorname{epi} f \stackrel{\text{def}}{=}\mathopen{}\left\{(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, s) : \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p,\ s \in \mathbb{R},\ f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \le s\right\}\mathclose{}.$$
>
> A pair $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, s)$ is treated as the $(p + 1)$-vector with entries $x_1, \ldots, x_p, s$, so $\operatorname{epi} f \subseteq \mathbb{R}^{p+1}$, and sums and multiples of pairs are taken entry by entry.

> **NOTE:**
>
> **Example 10 (The epigraph of** $x^2$) For $f(x) = x^2$, $\operatorname{epi} f = \mathopen{}\left\{(x, s) : x^2 \le s\right\}\mathclose{}$, the points $(x, s)$ on the parabola $s = x^2$ or on the side of it where $s$ is larger. $(1, 2)$ is in it, since $1^2 \le 2$; $(2, 1)$ is not, since $2^2 > 1$.

> **NOTE:**
>
> Show code
>
> ``` downlit
> ep_x_fe <- seq(-2, 2, length.out = 201)
> ep_curve_fe <- tibble::tibble(x = ep_x_fe, s = ep_x_fe^2, top = 5)
> ep_marks_x_fe <- c(1, 2)
> ep_marks_s_fe <- c(2, 1)
> ep_marks_kind_fe <- c("in the epigraph", "not in the epigraph")
> ep_marks_fe <- tibble::tibble(
>   x = ep_marks_x_fe, s = ep_marks_s_fe, kind = ep_marks_kind_fe
> )
> ep_aes_fe <- ggplot2::aes(x, s)
> ep_ribbon_aes_fe <- ggplot2::aes(ymin = s, ymax = top)
> ep_marks_aes_fe <- ggplot2::aes(shape = kind)
> ep_shapes_fe <- c("in the epigraph" = 16, "not in the epigraph" = 4)
> ggplot2::ggplot(ep_curve_fe, ep_aes_fe) +
>   ggplot2::geom_ribbon(
>     mapping = ep_ribbon_aes_fe, fill = "#0072B2", alpha = 0.15
>   ) +
>   ggplot2::geom_line(colour = "#0072B2") +
>   ggplot2::geom_point(
>     data = ep_marks_fe, mapping = ep_marks_aes_fe,
>     colour = "#D55E00", size = 3
>   ) +
>   ggplot2::scale_shape_manual(values = ep_shapes_fe) +
>   ggplot2::labs(x = "x", y = "s", shape = NULL)
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> ep_x_fe = np.linspace(-2, 2, 201)
> fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> ax.fill_between(ep_x_fe, ep_x_fe**2, 5, color="#0072B2", alpha=0.15)
> ax.plot(ep_x_fe, ep_x_fe**2, color="#0072B2")
> ax.plot(1, 2, "o", color="#D55E00", markersize=8, label="in the epigraph")
> ax.plot(2, 1, "x", color="#D55E00", markersize=8, label="not in the epigraph")
> ax.set_ylim(0, 5)
> #> (0.0, 5.0)
> ax.set_xlabel("x")
> ax.set_ylabel("s")
> ax.legend(loc="upper center")
> plt.show()
> ```
>
> ## R
>
> [![Plot of the parabola s equals x squared for x from -2 to 2. The region on and above the parabola is shaded light blue. A vermilion filled circle at (1, 2) lies in the shaded region, and a vermilion cross at (2, 1) lies below the parabola, outside it.](optimization-convex-sets_files/figure-html/epigraph-r-3.png)](optimization-convex-sets_files/figure-html/epigraph-r-3.png "Figure 9: The epigraph of f(x) = x^2 (Example 10): the shaded points on or above the parabola. (1, 2) is in it, and (2, 1) is not.")
>
> ## Python
>
> [![Plot of the parabola s equals x squared for x from -2 to 2. The region on and above the parabola is shaded light blue. A vermilion filled circle at (1, 2) lies in the shaded region, and a vermilion cross at (2, 1) lies below the parabola, outside it.](optimization-convex-sets_files/figure-html/epigraph-python-1.png)](optimization-convex-sets_files/figure-html/epigraph-python-1.png "Figure 9: The epigraph of f(x) = x^2 (Example 10): the shaded points on or above the parabola. (1, 2) is in it, and (2, 1) is not.")
>
> Figure 9: The [epigraph](#def-epigraph) of $f(x) = x^2$ ([Example 10](#exm-def-epigraph)): the shaded [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) on or above the [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-parabola). $(1, 2)$ is in it, and $(2, 1)$ is not.

> **NOTE:**
>
> **Theorem 4 (Convexity through the epigraph)** $f : \mathbb{R}^p \to \mathbb{R}$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) if and only if its epigraph ([Definition 6](#def-epigraph)) is convex ([Definition 1](#def-convex-set)).

> **NOTE:**
>
> *Proof*. **If.** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p$ and $t \in [0, 1]$. The points $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}))$ and $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}, f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}))$ are in $\operatorname{epi} f$, since $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ and $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$. Since $\operatorname{epi} f$ is convex, it contains
>
> $$t\,(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})) + (1 - t)\,(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}, f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})) = \mathopen{}\left(t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}},\ t f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + (1 - t) f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right)\mathclose{},$$
>
> and by [Definition 6](#def-epigraph) that membership means $f(t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \le t f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + (1 - t) f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$.
>
> **Only if.** Let $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, s)$ and $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}, u)$ be in $\operatorname{epi} f$, so $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \le s$ and $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \le u$, and let $t \in [0, 1]$. Then
>
> $$\begin{aligned}
> f(t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> &\le t f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + (1 - t) f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> && \text{(} f \text{ is convex)}
> \\
> &\le t s + (1 - t) u,
> && \text{(} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \le s \text{, } f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \le u \text{, and } t, 1 - t \ge 0 \text{)}
> \end{aligned}$$
>
> so $t\,(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, s) + (1 - t)\,(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}, u) = (t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}},\ t s + (1 - t) u)$ is in $\operatorname{epi} f$.

> **NOTE:**
>
> **Example 11 (Two epigraphs)**  
>
> - The epigraph of $f(x) = \mathopen{}\left|x\right|\mathclose{}$ is $\mathopen{}\left\{(x, s) : \mathopen{}\left|x\right|\mathclose{} \le s\right\}\mathclose{}$, a wedge. It is the intersection of the half-planes $\mathopen{}\left\{(x, s) : s - x \ge 0\right\}\mathclose{}$ and $\mathopen{}\left\{(x, s) : s + x \ge 0\right\}\mathclose{}$. Each [half-plane](#def-half-plane) is [convex](#def-convex-set) by the reasoning in [Example 5](#exm-convex-hull). So the wedge is convex ([Theorem 1](#thm-convex-intersection)), and $\mathopen{}\left|x\right|\mathclose{}$ is convex by [Theorem 4](#thm-epigraph).
> - The epigraph of $g(x) = -x^2$ is not convex: $(-1, -1)$ and $(1, -1)$ are in it, since $g(\pm 1) = -1$, but their midpoint $(0, -1)$ is not, since $g(0) = 0 > -1$. So $-x^2$ is not convex.
>
> [Figure 10](#fig-two-epigraphs) shades both epigraphs.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > te_x <- seq(-2, 2, length.out = 101)
> > te_names <- c("Absolute value", "Minus the square")
> > te_curves <- tibble::tibble(
> >   x = c(te_x, te_x),
> >   s = c(abs(te_x), -te_x^2),
> >   panel = rep(te_names, each = 101)
> > )
> > te_chord <- tibble::tibble(
> >   x = c(-1, 1),
> >   s = c(-1, -1),
> >   panel = "Minus the square"
> > )
> > te_middle <- tibble::tibble(
> >   x = 0,
> >   s = -1,
> >   panel = "Minus the square"
> > )
> > ggplot2::ggplot(te_curves, ggplot2::aes(x = x, y = s)) +
> >   ggplot2::geom_ribbon(
> >     ggplot2::aes(ymin = s, ymax = 3),
> >     fill = "#56B4E9",
> >     alpha = 0.4
> >   ) +
> >   ggplot2::geom_line(color = "#0072B2") +
> >   ggplot2::geom_line(
> >     data = te_chord,
> >     color = "#D55E00",
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(data = te_chord, color = "#D55E00", size = 2) +
> >   ggplot2::geom_point(
> >     data = te_middle,
> >     color = "#D55E00",
> >     shape = 4,
> >     size = 3
> >   ) +
> >   ggplot2::facet_wrap("panel") +
> >   ggplot2::labs(x = "Input, x", y = "Height, s")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > te_x_ax = np.linspace(-2, 2, 101)
> > te_abs_ax = np.abs(te_x_ax)
> > fig, (ax_abs, ax_sq) = plt.subplots(
> >     1, 2, figsize=(6, 3.5), sharey=True, layout="constrained"
> > )
> > te_fill = ax_abs.fill_between(te_x_ax, te_abs_ax, 3, color="#56B4E9",
> >                               alpha=0.4)
> > te_line = ax_abs.plot(te_x_ax, te_abs_ax, color="#0072B2")
> > ax_abs.set_title("Absolute value");
> > ax_abs.set_xlabel("Input, x")
> > ax_abs.set_ylabel("Height, s")
> > te_fill = ax_sq.fill_between(te_x_ax, -(te_x_ax**2), 3, color="#56B4E9",
> >                              alpha=0.4)
> > te_line = ax_sq.plot(te_x_ax, -(te_x_ax**2), color="#0072B2")
> > te_line = ax_sq.plot([-1, 1], [-1, -1], "o--", color="#D55E00")
> > te_line = ax_sq.plot(0, -1, "x", color="#D55E00", markersize=9)
> > ax_sq.set_title("Minus the square");
> > ax_sq.set_xlabel("Input, x")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Two panels, each with the region on and above a curve shaded light blue. Left: the region above the absolute value is a wedge with its corner at 0. Right: the region above minus x squared. A vermilion dashed segment joins (-1, -1) to (1, -1) on the curve, and its midpoint, a cross at (0, -1), lies below the curve, outside the shaded region.](optimization-convex-sets_files/figure-html/two-epigraphs-fig-r-3.png)](optimization-convex-sets_files/figure-html/two-epigraphs-fig-r-3.png "Figure 10: Each shaded region is the epigraph of one function in Example 11. The wedge on the left is convex. On the right, the dashed segment joins two points of the epigraph, and its midpoint, the cross, is outside it.")
> >
> > ## Python
> >
> > [![Two panels, each with the region on and above a curve shaded light blue. Left: the region above the absolute value is a wedge with its corner at 0. Right: the region above minus x squared. A vermilion dashed segment joins (-1, -1) to (1, -1) on the curve, and its midpoint, a cross at (0, -1), lies below the curve, outside the shaded region.](optimization-convex-sets_files/figure-html/two-epigraphs-fig-python-1.png)](optimization-convex-sets_files/figure-html/two-epigraphs-fig-python-1.png "Figure 10: Each shaded region is the epigraph of one function in Example 11. The wedge on the left is convex. On the right, the dashed segment joins two points of the epigraph, and its midpoint, the cross, is outside it.")
> >
> > Figure 10: Each shaded region is the [epigraph](#def-epigraph) of one [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) in [Example 11](#exm-epigraph). The wedge on the left is [convex](#def-convex-set). On the right, the dashed segment joins two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the epigraph, and its midpoint, the cross, is outside it.

# Definitions on this page

- [Definition 1 (Convex set)](#def-convex-set)
- [Definition 2 (Half-plane)](#def-half-plane)
- [Definition 3 (Convex hull, convex envelope)](#def-convex-hull)
- [Definition 4 (Convex function on a set)](#def-convex-on)
- [Definition 5 (Function convex at a point)](#def-convex-at)
- [Definition 6 (Epigraph)](#def-epigraph)

Back to top

## References

\[1\]

H. Zhou, “Optimization and multivariate calculus.” Lecture notes for Biostat 216, Mathematical Methods for Biostatistics, University of California, Los Angeles, 2024. Accessed: Oct. 05, 2026. \[Online\]. Available: <https://ucla-biostat-216.github.io/2024fall/slides/13-optim/13-optim.html>

\[2\]

Wikipedia contributors, “Convex set — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Convex_set>

\[3\]

Wikipedia contributors, “Half-space (geometry) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Half-space_(geometry)>

\[4\]

Wiktionary contributors, “Half-plane — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/half-plane>

\[5\]

Wikipedia contributors, “Convex hull — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Convex_hull>

\[6\]

Wikipedia contributors, “Epigraph (mathematics) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Epigraph_(mathematics)>
