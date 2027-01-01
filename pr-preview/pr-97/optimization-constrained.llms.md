# Quadratic Minimization under Linear Constraints

Code

Published

Last modified: 2027-01-01 12:32:44 (PST)

# 1 Constrained minimization problems

> **NOTE:**
>
> This section is adapted from the Lagrange-multiplier part of Zhou [\[1\]](#ref-zhou2024optim), used under the MIT License (see the license text in [Linear Algebra](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#sec-subspaces)). The source solves the stationarity equations of the Lagrangian and reports the solution; here the solution is also proved to be the unique minimizer, directly from the positive definiteness of the matrices involved. The source assumes only that $\mathbf{S}$ is positive definite; the added hypothesis that the columns of $\mathbf{A}$ are linearly independent makes ${\mathbf{A}}^{\top} \mathbf{S}^{-1} \mathbf{A}$ invertible. The source’s example with general coefficients $a_1, a_2, b$ is specialized here to $3, 4, 5$. These parts of the source are not part of this section:
>
> - the Lagrange multiplier method for constraints that are not linear, or objectives that are not quadratic, including its multinomial maximum likelihood example
> - the eigenvalues of the block matrix of the stationarity equations, and the convexity of the Lagrangian in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and its concavity in the multipliers
> - its homework examples

> **NOTE:**
>
> **Definition 1 (Feasible set)** In a problem that looks for a best point among some allowed points of $\mathbb{R}^p$, the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $F \subseteq \mathbb{R}^p$ of allowed points is the **feasible set**, [\[2\]](#ref-wikipedia_feasible_region) and its points are feasible.

> **NOTE:**
>
> **Definition 2 (Constraints)** When the feasible set $F$ ([Definition 1](#def-feasible-set)) is the set of points that satisfy some equations or inequalities, those equations or inequalities are the **constraints** [\[3\]](#ref-wikipedia_constraint_mathematics), [\[4\]](#ref-wiktionary_constraint).

> **NOTE:**
>
> **Example 1 (A line as a feasible set)** With the single constraint $3 x_1 + 4 x_2 = 5$, the feasible set is the line $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : 3 x_1 + 4 x_2 = 5\right\}\mathclose{}$. ${(1, 0.5)}^{\top}$ is feasible, since
>
> $$\begin{aligned}
> 3 \cdot 1 + 4 \cdot 0.5 &= 3 + 2 \\
> &= 5;
> \end{aligned}$$
>
> $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ is not feasible, since $3 \cdot 0 + 4 \cdot 0 = 0 \ne 5$.
>
> [Figure 1](#fig-feasible-line) shows the two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) and the line.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > fl_label_x1 <- "First coordinate, x1"
> > fl_label_x2 <- "Second coordinate, x2"
> > fl_line_x1 <- c(-0.5, 2)
> > fl_line_x2 <- (5 - 3 * fl_line_x1) / 4
> > fl_line <- tibble::tibble(x1 = fl_line_x1, x2 = fl_line_x2)
> > fl_points_x1 <- c(1, 0)
> > fl_points_x2 <- c(0.5, 0)
> > fl_points_name <- c("feasible", "not feasible")
> > fl_points <- tibble::tibble(
> >   x1 = fl_points_x1,
> >   x2 = fl_points_x2,
> >   name = fl_points_name
> > )
> > fl_shapes <- c(feasible = 16, `not feasible` = 1)
> > ggplot2::ggplot() +
> >   ggplot2::aes(x = x1, y = x2) +
> >   ggplot2::geom_line(data = fl_line, colour = "#0072B2", linewidth = 1) +
> >   ggplot2::geom_point(
> >     data = fl_points, mapping = ggplot2::aes(shape = name),
> >     colour = "#D55E00", size = 3, stroke = 1.2
> >   ) +
> >   ggplot2::geom_text(
> >     data = fl_points, mapping = ggplot2::aes(label = name),
> >     colour = "#A04000", hjust = 0, nudge_x = 0.1, nudge_y = 0.05
> >   ) +
> >   ggplot2::scale_shape_manual(values = fl_shapes, guide = "none") +
> >   ggplot2::coord_fixed(xlim = c(-0.5, 2), ylim = c(-0.5, 2)) +
> >   ggplot2::labs(x = fl_label_x1, y = fl_label_x2)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > fl_x1 = np.array([-0.5, 2])
> > fl_x2 = (5 - 3 * fl_x1) / 4
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.plot(fl_x1, fl_x2, color="#0072B2", linewidth=2)
> > ax.plot(1, 0.5, "o", color="#D55E00", markersize=8)
> > ax.plot(0, 0, "o", color="#D55E00", markersize=8,
> >         markerfacecolor="none", markeredgewidth=2)
> > ax.text(1.1, 0.55, "feasible", color="#A04000")
> > ax.text(0.1, 0.05, "not feasible", color="#A04000")
> > ax.set_xlim(-0.5, 2);
> > ax.set_ylim(-0.5, 2);
> > ax.set_aspect("equal")
> > ax.set_xlabel("First coordinate, x1")
> > ax.set_ylabel("Second coordinate, x2")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Plot over the plane of a blue straight line that falls from upper left to lower right. A filled vermilion dot on the line at (1, 0.5) is labeled feasible. An open vermilion dot at the origin, below and to the left of the line, is labeled not feasible.](optimization-constrained_files/figure-html/feasible-line-r-1.png)](optimization-constrained_files/figure-html/feasible-line-r-1.png "Figure 1: The blue line is the feasible set of Example 1. The filled dot {(1, 0.5)}^{\top} is on the line, and the open dot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} is not.")
> >
> > ## Python
> >
> > [![Plot over the plane of a blue straight line that falls from upper left to lower right. A filled vermilion dot on the line at (1, 0.5) is labeled feasible. An open vermilion dot at the origin, below and to the left of the line, is labeled not feasible.](optimization-constrained_files/figure-html/feasible-line-python-1.png)](optimization-constrained_files/figure-html/feasible-line-python-1.png "Figure 1: The blue line is the feasible set of Example 1. The filled dot {(1, 0.5)}^{\top} is on the line, and the open dot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} is not.")
> >
> > Figure 1: The blue line is the [feasible set](#def-feasible-set) of [Example 1](#exm-feasible-set). The filled dot ${(1, 0.5)}^{\top}$ is on the line, and the open dot $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ is not.

> **NOTE:**
>
> **Definition 3 (Objective function, objective)** Let $f : \mathbb{R}^p \to \mathbb{R}$ and let $F \subseteq \mathbb{R}^p$ be a feasible set ([Definition 1](#def-feasible-set)). In the problem of minimizing $f$ over $F$, $f$ is the **objective function** (or **objective**). Sources: [\[5\]](#ref-wikipedia_mathematical_optimization), [\[6\]](#ref-wiktionary_objective_function).

> **NOTE:**
>
> **Definition 4 (Minimizer over a feasible set)** With $f$ and $F$ as in [Definition 3](#def-objective-function), a **minimizer of** $f$ over $F$ is a feasible $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ with $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ for every feasible $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$: a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of $f$ with its [domain](https://morrison-lab.github.io/mcs/functions.html#def-domain) restricted to $F$.
>
> In symbols, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ belongs to $F$, and
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \quad \mathopen{}\left(\forall \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in F\right)\mathclose{}.
> \tag{1}$$

> **NOTE:**
>
> **Definition 5 (Minimization problem)** With $f$ and $F$ as in [Definition 3](#def-objective-function), the **minimization problem** [\[5\]](#ref-wikipedia_mathematical_optimization) is to find a minimizer of $f$ over $F$ ([Definition 4](#def-minimizer-over-feasible-set)). When $F$ is given by constraints ([Definition 2](#def-constraints)), the problem is to minimize $f$ subject to them.

> **NOTE:**
>
> **Example 2 (Minimizing over a line)** In the problem of minimizing $x_1^2 + x_2^2$ subject to $3 x_1 + 4 x_2 = 5$, the objective function is $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + x_2^2$, and the feasible set is the line of [Example 1](#exm-feasible-set). The feasible point ${(1, 0.5)}^{\top}$ has
>
> $$\begin{aligned}
> f(1, 0.5) &= 1 + 0.25 \\
> &= 1.25.
> \end{aligned}$$
>
> $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ minimizes $f$ over all of $\mathbb{R}^2$, with $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}) = 0$, but it is not a [minimizer over the feasible set](#def-minimizer-over-feasible-set), because it is not feasible.
>
> ${(1, 0.5)}^{\top}$ is not a minimizer over the feasible set either. In [Figure 2](#fig-minimize-over-line), part of the line is inside the [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) of [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) where the objective function is $1.25$. That part is closer to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ than the circle is, so the objective function is less than $1.25$ there.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > ml_label_x1 <- "First coordinate, x1"
> > ml_label_x2 <- "Second coordinate, x2"
> > ml_angle <- seq(0, 2 * pi, length.out = 201)
> > ml_radius <- sqrt(1.25)
> > ml_circle <- tibble::tibble(
> >   x1 = ml_radius * cos(ml_angle),
> >   x2 = ml_radius * sin(ml_angle)
> > )
> > ml_line_x1 <- c(-0.5, 2)
> > ml_line_x2 <- (5 - 3 * ml_line_x1) / 4
> > ml_line <- tibble::tibble(x1 = ml_line_x1, x2 = ml_line_x2)
> > ml_points_x1 <- c(1, 0)
> > ml_points_x2 <- c(0.5, 0)
> > ml_points_name <- c("f = 1.25", "f = 0")
> > ml_points <- tibble::tibble(
> >   x1 = ml_points_x1,
> >   x2 = ml_points_x2,
> >   name = ml_points_name
> > )
> > ml_shapes <- c(`f = 1.25` = 16, `f = 0` = 1)
> > ggplot2::ggplot() +
> >   ggplot2::aes(x = x1, y = x2) +
> >   ggplot2::geom_path(data = ml_circle, colour = "grey50") +
> >   ggplot2::geom_line(data = ml_line, colour = "#0072B2", linewidth = 1) +
> >   ggplot2::geom_point(
> >     data = ml_points, mapping = ggplot2::aes(shape = name),
> >     colour = "#D55E00", size = 3, stroke = 1.2
> >   ) +
> >   ggplot2::geom_text(
> >     data = ml_points, mapping = ggplot2::aes(label = name),
> >     colour = "#A04000", hjust = 0, nudge_x = 0.13, nudge_y = 0.05
> >   ) +
> >   ggplot2::scale_shape_manual(values = ml_shapes, guide = "none") +
> >   ggplot2::coord_fixed(xlim = c(-1.3, 2), ylim = c(-1.3, 2)) +
> >   ggplot2::labs(x = ml_label_x1, y = ml_label_x2)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > ml_angle = np.linspace(0, 2 * np.pi, 201)
> > ml_radius = np.sqrt(1.25)
> > ml_circle_x1 = ml_radius * np.cos(ml_angle)
> > ml_circle_x2 = ml_radius * np.sin(ml_angle)
> > ml_x1 = np.array([-0.5, 2])
> > ml_x2 = (5 - 3 * ml_x1) / 4
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.plot(ml_circle_x1, ml_circle_x2, color="grey")
> > ax.plot(ml_x1, ml_x2, color="#0072B2", linewidth=2)
> > ax.plot(1, 0.5, "o", color="#D55E00", markersize=8)
> > ax.plot(0, 0, "o", color="#D55E00", markersize=8,
> >         markerfacecolor="none", markeredgewidth=2)
> > ax.text(1.13, 0.55, "f = 1.25", color="#A04000")
> > ax.text(0.13, 0.05, "f = 0", color="#A04000")
> > ax.set_xlim(-1.3, 2);
> > ax.set_ylim(-1.3, 2);
> > ax.set_aspect("equal")
> > ax.set_xlabel("First coordinate, x1")
> > ax.set_ylabel("Second coordinate, x2")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Plot over the plane of a gray circle centered at the origin and a blue straight line that falls from upper left to lower right. The line crosses the circle at (0.2, 1.1) and at (1, 0.5), and is inside the circle between them. A filled vermilion dot at (1, 0.5) is labeled f = 1.25. An open vermilion dot at the origin is labeled f = 0.](optimization-constrained_files/figure-html/minimize-over-line-r-3.png)](optimization-constrained_files/figure-html/minimize-over-line-r-3.png "Figure 2: The gray circle holds the points where the objective function of Example 2 is 1.25, and the blue line is the feasible set. The circle passes through the feasible point {(1, 0.5)}^{\top}.")
> >
> > ## Python
> >
> > [![Plot over the plane of a gray circle centered at the origin and a blue straight line that falls from upper left to lower right. The line crosses the circle at (0.2, 1.1) and at (1, 0.5), and is inside the circle between them. A filled vermilion dot at (1, 0.5) is labeled f = 1.25. An open vermilion dot at the origin is labeled f = 0.](optimization-constrained_files/figure-html/minimize-over-line-python-1.png)](optimization-constrained_files/figure-html/minimize-over-line-python-1.png "Figure 2: The gray circle holds the points where the objective function of Example 2 is 1.25, and the blue line is the feasible set. The circle passes through the feasible point {(1, 0.5)}^{\top}.")
> >
> > Figure 2: The gray [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) holds the [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) where the [objective function](#def-objective-function) of [Example 2](#exm-minimization-problem) is $1.25$, and the blue line is the [feasible set](#def-feasible-set). The circle passes through the feasible point ${(1, 0.5)}^{\top}$.

> **NOTE:**
>
> **Definition 6 (Optimization algorithm)** Let:
>
> - $f : \mathbb{R}^p \to \mathbb{R}$: an [objective function](#def-objective-function);
> - $F \subseteq \mathbb{R}^p$: a [feasible set](#def-feasible-set).
>
> An **optimization algorithm** [\[5\]](#ref-wikipedia_mathematical_optimization) is a step-by-step procedure that [maps](https://morrison-lab.github.io/mcs/functions.html#def-function) the pair $(f, F)$ to a feasible point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^\dagger$:
>
> $$(f, F) \mapsto \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^\dagger \in F.
> \tag{2}$$
>
> In words: given $(f, F)$, the procedure returns a feasible point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^\dagger$ intended to make $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^\dagger)$ small.

> **NOTE:**
>
> **Example 3 (Exhaustive search over a finite feasible set)** Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + x_2^2$, with the [feasible set](#def-feasible-set) the three points $\mathopen{}\left\{{(1, 0.5)}^{\top}, {(3, -1)}^{\top}, {(-1, 2)}^{\top}\right\}\mathclose{}$ of the line of [Example 1](#exm-feasible-set). The procedure “evaluate $f$ at every feasible point; return the point with the smallest [value](https://morrison-lab.github.io/mcs/functions.html#def-value)” is an [optimization algorithm](#def-optimization-algorithm). Computing $f$ at each point gives
>
> $$\begin{aligned}
> f(1, 0.5) &= 1 + 0.25 = 1.25, \\
> f(3, -1) &= 9 + 1 = 10, \\
> f(-1, 2) &= 1 + 4 = 5,
> \end{aligned}$$
>
> so it returns ${(1, 0.5)}^{\top}$, a [minimizer of](#def-minimizer-over-feasible-set) $f$ over this feasible set.
>
> [Figure 3](#fig-optimization-algorithm) marks the three values and the point that the procedure returns.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > oa_x <- c(1, 3, -1)
> > oa_y <- c(0.5, -1, 2)
> > oa_points <- tibble::tibble(
> >   x = oa_x,
> >   y = oa_y,
> >   value = oa_x^2 + oa_y^2,
> >   returned = c("Returned", "Not returned", "Not returned")
> > )
> > oa_angle <- seq(0, 2 * pi, length.out = 181)
> > oa_circles <- tidyr::expand_grid(
> >   value = oa_points$value,
> >   angle = oa_angle
> > ) |>
> >   dplyr::mutate(
> >     x = sqrt(value) * cos(angle),
> >     y = sqrt(value) * sin(angle)
> >   )
> > ggplot2::ggplot(oa_points, ggplot2::aes(x = x, y = y)) +
> >   ggplot2::geom_path(
> >     data = oa_circles,
> >     ggplot2::aes(group = value),
> >     color = "gray60"
> >   ) +
> >   ggplot2::geom_point(ggplot2::aes(color = returned), size = 3) +
> >   ggplot2::geom_text(
> >     ggplot2::aes(label = value),
> >     hjust = 1,
> >     nudge_x = -0.25
> >   ) +
> >   ggplot2::scale_color_manual(values = c("#0072B2", "#D55E00")) +
> >   ggplot2::coord_equal() +
> >   ggplot2::labs(
> >     x = "First coordinate, x1",
> >     y = "Second coordinate, x2",
> >     color = NULL
> >   ) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > oa_x_ax = np.array([1, 3, -1])
> > oa_y_ax = np.array([0.5, -1, 2])
> > oa_value_ax = oa_x_ax**2 + oa_y_ax**2
> > oa_radius_ax = np.sqrt(oa_value_ax)
> > oa_angle_ax = np.linspace(0, 2 * np.pi, 181)
> > oa_cos_ax = np.cos(oa_angle_ax)
> > oa_sin_ax = np.sin(oa_angle_ax)
> > fig, ax = plt.subplots(figsize=(5, 3.5), layout="constrained")
> > for oa_radius in oa_radius_ax:
> >     oa_line = ax.plot(
> >         oa_radius * oa_cos_ax,
> >         oa_radius * oa_sin_ax,
> >         color="0.6",
> >     )
> > oa_other = ax.plot(oa_x_ax[1:], oa_y_ax[1:], "o", color="#0072B2",
> >                    label="Not returned")
> > oa_best = ax.plot(oa_x_ax[:1], oa_y_ax[:1], "o", color="#D55E00",
> >                   label="Returned")
> > for oa_index in range(3):
> >     oa_text = ax.annotate(
> >         f"{oa_value_ax[oa_index]:g}",
> >         (oa_x_ax[oa_index], oa_y_ax[oa_index]),
> >         xytext=(-7, 0),
> >         textcoords="offset points",
> >         ha="right",
> >         va="center",
> >     )
> > ax.set_aspect("equal")
> > ax.set_xlabel("First coordinate, x1")
> > ax.set_ylabel("Second coordinate, x2")
> > fig.legend(loc="outside lower center", ncols=2)
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Three labeled points in the plane with circles centered at the origin through each of them. The vermilion point (1, 0.5), labeled 1.25, is on the smallest circle. The blue points (-1, 2), labeled 5, and (3, -1), labeled 10, are on larger circles.](optimization-constrained_files/figure-html/optimization-algorithm-fig-r-3.png)](optimization-constrained_files/figure-html/optimization-algorithm-fig-r-3.png "Figure 3: Each feasible point of Example 3 is labeled with its value. Each circle joins the points of the plane that share a value. The algorithm returns the point on the smallest circle.")
> >
> > ## Python
> >
> > [![Three labeled points in the plane with circles centered at the origin through each of them. The vermilion point (1, 0.5), labeled 1.25, is on the smallest circle. The blue points (-1, 2), labeled 5, and (3, -1), labeled 10, are on larger circles.](optimization-constrained_files/figure-html/optimization-algorithm-fig-python-1.png)](optimization-constrained_files/figure-html/optimization-algorithm-fig-python-1.png "Figure 3: Each feasible point of Example 3 is labeled with its value. Each circle joins the points of the plane that share a value. The algorithm returns the point on the smallest circle.")
> >
> > Figure 3: Each feasible [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of [Example 3](#exm-optimization-algorithm) is labeled with its value. Each [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) joins the points of the plane that share a value. The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) returns the point on the smallest circle.

# 2 Lagrangians and dual functions

Here the [objective](#def-objective-function) is a quadratic $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with $\mathbf{S}$ [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and the constraints ([Definition 2](#def-constraints)) are $m$ linear equations ${\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$, where $\mathbf{A}$ is a $p \times m$ matrix and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} \in \mathbb{R}^m$. The only stationary point of the objective alone ([Definition 1 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#def-stationary-point)) is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{p \times 1}$ (its [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) is $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, and $\mathbf{S}$ is [invertible](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-invertible-matrix)), which may not satisfy the constraints. A Lagrange multiplier adds one unknown per constraint, and the minimizer over the feasible set ([Definition 1](#def-feasible-set)) is then found among the stationary points of a new function of the extended set of unknowns.

> **NOTE:**
>
> **Definition 7 (Lagrangian)** For the [problem](#def-minimization-problem) of minimizing ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ over $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^{p}$ subject to the $m$ [constraints](#def-constraints) ${\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$, with $\mathbf{A}$ a $p\times m$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\in \mathbb{R}^{m}$, the **Lagrangian** is the [objective](#def-objective-function) plus a weighted combination of the amounts by which $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ misses the constraints [\[7\]](#ref-wikipedia_lagrange_multiplier), [\[8\]](#ref-wiktionary_lagrangian). It is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^{p}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\in \mathbb{R}^{m}$:
>
> $${L\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}} \stackrel{\text{def}}{=}{f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}}^{\top} \mathopen{}\left({\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right)\mathclose{}.
> \tag{3}$$

> **NOTE:**
>
> **Definition 8 (Lagrange multipliers)** In the [Lagrangian](#def-lagrangian) ${L\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}}$, the entries of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}$ are the **Lagrange multipliers** [\[7\]](#ref-wikipedia_lagrange_multiplier), one per constraint.

> **NOTE:**
>
> **Example 4 (The gradients of the Lagrangian of a quadratic)** Let ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with $\mathbf{S}$ a [symmetric matrix](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) that does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, and denote the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of [Lagrange multipliers](#def-lagrange-multipliers) by $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}$. By the [transpose of a product](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#thm-transpose-product), ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}}^{\top} {\mathbf{A}}^{\top} = {\mathopen{}\left(\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}}^{\top}$. The [Lagrangian](#def-lagrangian) is therefore
>
> $$\begin{aligned}
> &{L\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}}
> \\
> &= \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}}^{\top} {\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> \\
> &\quad \text{(distribute)}
> \\
> &= \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + {\mathopen{}\left(\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}.
> \\
> &\quad \text{(transpose of a product)}
> \end{aligned}
> \tag{4}$$
>
> The product ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}}^{\top} \mathopen{}\left({\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right)\mathclose{}$ is $1 \times 1$, so it equals its transpose. The Lagrangian then has a second form:
>
> $${L\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}} = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + {\mathopen{}\left({\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right)\mathclose{}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}.
> \tag{5}$$
>
> The partial derivatives of a sum are the sums of the partial derivatives, entry by entry. Using the first of these forms, the [derivative of a quadratic form](vector-calculus-derivative-rules.llms.md#cor-quadratic-form-symmetric) applies to the first [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term), the [derivative of a linear combination](vector-calculus-derivative-rules.llms.md#cor-deriv-lincom-tp) to the second ($\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}$ is [constant](vector-calculus-derivative-rules.llms.md#def-constant-wrt-vector) in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$), and the third is also constant in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$:
>
> $$\begin{aligned}
> &\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {L\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}}
> \\
> &= \tfrac{1}{2}\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} \mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{} + \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} \mathopen{}\left({\mathopen{}\left(\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}
> \\
> &\quad {}- \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} \mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right)\mathclose{}
> \\
> &\quad \text{(sum)}
> \\
> &= \tfrac{1}{2} \mathopen{}\left(2 \mathbf{S}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{} + \mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{p\times 1}
> \\
> &\quad \text{(differentiate)}
> \\
> &= \mathbf{S}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}.
> \\
> &\quad \text{(simplify)}
> \end{aligned}
> \tag{6}$$
>
> In the second form, ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ and ${\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$ are constant in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}$. The [derivative of a linear combination](vector-calculus-derivative-rules.llms.md#cor-deriv-lincom-tp) applies again:
>
> $$\begin{aligned}
> &\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}} {L\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}}
> \\
> &= \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} + \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}} \mathopen{}\left({\mathopen{}\left({\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right)\mathclose{}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}
> \\
> &\quad \text{(sum)}
> \\
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{m\times 1} + \mathopen{}\left({\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right)\mathclose{}
> \\
> &\quad \text{(differentiate)}
> \\
> &= {\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}.
> \\
> &\quad \text{(simplify)}
> \end{aligned}
> \tag{7}$$
>
> Both [gradients](vector-calculus-gradients.llms.md#def-vector-derivative) are zero exactly when
>
> $$\begin{aligned}
> \mathbf{S}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}&= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{p\times 1}
> \\
> {\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}.
> \end{aligned}
> \tag{8}$$
>
> The second equation is the constraint itself. As one system in both unknowns, the two equations are
>
> $$\underbrace{\begin{bmatrix} \mathbf{S}& \mathbf{A}\\ {\mathbf{A}}^{\top} & \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{m\times m} \end{bmatrix}}_{(p+ m) \times (p+ m)}
> \underbrace{\begin{bmatrix} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\\ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\end{bmatrix}}_{(p+ m) \times 1}
> = \underbrace{\begin{bmatrix} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{p\times 1} \\ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\end{bmatrix}}_{(p+ m) \times 1}.
> \tag{9}$$

> **NOTE:**
>
> **Definition 9 (Dual function, Lagrange dual function)**  
>
> For a [minimization problem](#def-minimization-problem) with equality [constraints](#def-constraints) and [Lagrangian](#def-lagrangian) ${L\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}}$, the **dual function** (or **Lagrange dual function**) [\[9, Sec. 5.1.2\]](#ref-boyd2004convex), [\[10\]](#ref-wiktionary_lagrange), [\[11\]](#ref-wiktionary_dual), [\[12\]](#ref-wiktionary_function) is the function of the [Lagrange multipliers](#def-lagrange-multipliers) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}$ whose value is the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) of the Lagrangian over $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}$ held fixed:
>
> $${{\mathcal{J}_{\mathrm{D}}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}} \stackrel{\text{def}}{=}\min_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {L\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}},
> \tag{10}$$
>
> defined at each $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}$ for which that minimum exists.

> **NOTE:**
>
> **Example 5 (The dual function of a one-variable problem)** Minimize $x^2$ over $x\in \mathbb{R}$ subject to the single constraint $x= 1$. The [Lagrangian](#def-lagrangian) has one [Lagrange multiplier](#def-lagrange-multipliers) $\lambda$:
>
> $${L\mathopen{}\left(x, \lambda\right)\mathclose{}} = x^2 + \lambda{\mathopen{}\left(x - 1\right)\mathclose{}}.
> \tag{11}$$
>
> Expanding a completed square gives the same function:
>
> $$\begin{aligned}
> \mathopen{}\left(x+ \tfrac{\lambda}{2}\right)\mathclose{}^2 - \tfrac{\lambda^2}{4} - \lambda
> &= x^2 + \lambda x+ \tfrac{\lambda^2}{4} - \tfrac{\lambda^2}{4} - \lambda
> && \text{(square of a sum)}
> \\
> &= x^2 + \lambda x- \lambda
> && \text{(} \tfrac{\lambda^2}{4} - \tfrac{\lambda^2}{4} = 0 \text{)}
> \\
> &= x^2 + \lambda{\mathopen{}\left(x - 1\right)\mathclose{}}.
> && \text{(factor out } \lambda\text{)}
> \end{aligned}
> \tag{12}$$
>
> With $\lambda$ held fixed, the square $\mathopen{}\left(x+ \tfrac{\lambda}{2}\right)\mathclose{}^2$ is never negative and equals $0$ at $x= -\tfrac{\lambda}{2}$, so the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) over $x$ exists for every $\lambda$, and the [dual function](#def-dual-function) is
>
> $${{\mathcal{J}_{\mathrm{D}}}\mathopen{}\left(\lambda\right)\mathclose{}} = -\tfrac{\lambda^2}{4} - \lambda.
> \tag{13}$$
>
> [Figure 4](#fig-dual-function-lagrangian) shows the Lagrangian as a function of $x$ for four values of $\lambda$, with the lowest value of each curve marked: the height of each mark is ${{\mathcal{J}_{\mathrm{D}}}\mathopen{}\left(\lambda\right)\mathclose{}}$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > lagr_multipliers <- c(-4, -2, 0, 2)
> > lagr_curves <- tidyr::expand_grid(
> >   multiplier = lagr_multipliers,
> >   decision = seq(-3, 3, length.out = 201)
> > ) |>
> >   dplyr::mutate(
> >     lagrangian = decision^2 + multiplier * (decision - 1),
> >     multiplier = factor(multiplier)
> >   )
> > lagr_minima <- tibble::tibble(
> >   multiplier = lagr_multipliers,
> >   decision = -lagr_multipliers / 2,
> >   lagrangian = -lagr_multipliers^2 / 4 - lagr_multipliers
> > ) |>
> >   dplyr::mutate(multiplier = factor(multiplier))
> > ggplot2::ggplot(
> >   lagr_curves,
> >   ggplot2::aes(decision, lagrangian, colour = multiplier)
> > ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point(data = lagr_minima, size = 2) +
> >   ggplot2::scale_colour_manual(
> >     values = c("#E69F00", "#0072B2", "#009E73", "#CC79A7")
> >   ) +
> >   ggplot2::labs(
> >     x = "decision variable (x)",
> >     y = "Lagrangian value L(x, lambda)",
> >     colour = "Lagrange multiplier (lambda)"
> >   )
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > lagr_decision = np.linspace(-3, 3, 201)
> > lagr_colours = ["#E69F00", "#0072B2", "#009E73", "#CC79A7"]
> > fig, ax = plt.subplots(figsize=(5.5, 3.5), layout="constrained")
> > for lagr_multiplier, lagr_colour in zip([-4, -2, 0, 2], lagr_colours):
> >     ax.plot(
> >         lagr_decision,
> >         lagr_decision**2 + lagr_multiplier * (lagr_decision - 1),
> >         color=lagr_colour,
> >         label=str(lagr_multiplier),
> >     )
> >     ax.plot(
> >         [-lagr_multiplier / 2],
> >         [-lagr_multiplier**2 / 4 - lagr_multiplier],
> >         "o",
> >         color=lagr_colour,
> >     )
> > ax.set_xlabel("decision variable (x)")
> > ax.set_ylabel("Lagrangian value L(x, lambda)")
> > ax.legend(title="Lagrange multiplier (lambda)")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Four upward-opening parabolas, the Lagrangian x squared plus lambda times x minus 1, against x from -3 to 3, one for each of lambda equal to -4, -2, 0 and 2. Each curve's lowest point is marked: at x equal to 2 with height 0 for lambda equal to -4, at x equal to 1 with height 1 for lambda equal to -2, at x equal to 0 with height 0 for lambda equal to 0, and at x equal to -1 with height -3 for lambda equal to 2. The mark for lambda equal to -2 is the highest.](optimization-constrained_files/figure-html/dual-function-lagrangian-fig-r-3.png)](optimization-constrained_files/figure-html/dual-function-lagrangian-fig-r-3.png "Figure 4: The Lagrangian of Example 5, {L\mathopen{}\left(x, \lambda\right)\mathclose{}} = x^2 + \lambda{\mathopen{}\left(x - 1\right)\mathclose{}}, as a function of x for four values of the Lagrange multiplier \lambda. The dot on each curve marks its minimum, whose height is the dual function value {{\mathcal{J}_{\mathrm{D}}}\mathopen{}\left(\lambda\right)\mathclose{}}. Every curve passes through the point (1, 1): at x= 1, the only value the constraint allows, the term \lambda{\mathopen{}\left(x - 1\right)\mathclose{}} is 0 whatever \lambda is, so no dot is higher than 1. The highest dot, at \lambda= -2, has height 1.")
> >
> > ## Python
> >
> > [![Four upward-opening parabolas, the Lagrangian x squared plus lambda times x minus 1, against x from -3 to 3, one for each of lambda equal to -4, -2, 0 and 2. Each curve's lowest point is marked: at x equal to 2 with height 0 for lambda equal to -4, at x equal to 1 with height 1 for lambda equal to -2, at x equal to 0 with height 0 for lambda equal to 0, and at x equal to -1 with height -3 for lambda equal to 2. The mark for lambda equal to -2 is the highest.](optimization-constrained_files/figure-html/dual-function-lagrangian-fig-python-1.png)](optimization-constrained_files/figure-html/dual-function-lagrangian-fig-python-1.png "Figure 4: The Lagrangian of Example 5, {L\mathopen{}\left(x, \lambda\right)\mathclose{}} = x^2 + \lambda{\mathopen{}\left(x - 1\right)\mathclose{}}, as a function of x for four values of the Lagrange multiplier \lambda. The dot on each curve marks its minimum, whose height is the dual function value {{\mathcal{J}_{\mathrm{D}}}\mathopen{}\left(\lambda\right)\mathclose{}}. Every curve passes through the point (1, 1): at x= 1, the only value the constraint allows, the term \lambda{\mathopen{}\left(x - 1\right)\mathclose{}} is 0 whatever \lambda is, so no dot is higher than 1. The highest dot, at \lambda= -2, has height 1.")
> >
> > Figure 4: The [Lagrangian](#def-lagrangian) of [Example 5](#exm-dual-function), ${L\mathopen{}\left(x, \lambda\right)\mathclose{}} = x^2 + \lambda{\mathopen{}\left(x - 1\right)\mathclose{}}$, as a function of $x$ for four values of the [Lagrange multiplier](#def-lagrange-multipliers) $\lambda$. The dot on each curve marks its [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum), whose height is the [dual function](#def-dual-function) value ${{\mathcal{J}_{\mathrm{D}}}\mathopen{}\left(\lambda\right)\mathclose{}}$. Every curve passes through the [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $(1, 1)$: at $x= 1$, the only value the constraint allows, the term $\lambda{\mathopen{}\left(x - 1\right)\mathclose{}}$ is $0$ whatever $\lambda$ is, so no dot is higher than $1$. The highest dot, at $\lambda= -2$, has height $1$.

> **NOTE:**
>
> **Definition 10 (Dual problem, Lagrange dual problem)** For a [minimization problem](#def-minimization-problem) with equality [constraints](#def-constraints) and [dual function](#def-dual-function) ${\mathcal{J}_{\mathrm{D}}}$, the **dual problem** (or **Lagrange dual problem**) [\[9, Sec. 5.2\]](#ref-boyd2004convex), [\[10\]](#ref-wiktionary_lagrange), [\[13\]](#ref-wikipedia_dual_problem) is to find [Lagrange multipliers](#def-lagrange-multipliers) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^*$ at which ${\mathcal{J}_{\mathrm{D}}}$ reaches its [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum):
>
> $${{\mathcal{J}_{\mathrm{D}}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^*\right)\mathclose{}} = \max_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}} {{\mathcal{J}_{\mathrm{D}}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}\right)\mathclose{}}.
> \tag{14}$$

> **NOTE:**
>
> **Example 6 (Solving the dual of a one-variable problem)** The [dual function](#def-dual-function) of [Example 5](#exm-dual-function) is ${{\mathcal{J}_{\mathrm{D}}}\mathopen{}\left(\lambda\right)\mathclose{}} = -\tfrac{\lambda^2}{4} - \lambda$. Expanding a completed square gives the same function:
>
> $$\begin{aligned}
> -\mathopen{}\left(\tfrac{\lambda}{2} + 1\right)\mathclose{}^2 + 1
> &= -\mathopen{}\left(\tfrac{\lambda^2}{4} + \lambda+ 1\right)\mathclose{} + 1
> && \text{(square of a sum)}
> \\
> &= -\tfrac{\lambda^2}{4} - \lambda- 1 + 1
> && \text{(distribute } -1 \text{)}
> \\
> &= -\tfrac{\lambda^2}{4} - \lambda.
> && \text{(} -1 + 1 = 0 \text{)}
> \end{aligned}
> \tag{15}$$
>
> The square $\mathopen{}\left(\tfrac{\lambda}{2} + 1\right)\mathclose{}^2$ is never negative and equals $0$ at $\lambda= -2$, so the [dual problem](#def-dual-problem) has the solution $\lambda^* = -2$, with
>
> $${{\mathcal{J}_{\mathrm{D}}}\mathopen{}\left(-2\right)\mathclose{}} = 1.
> \tag{16}$$
>
> In the original problem, the constraint allows only $x= 1$, where the [objective](#def-objective-function) is $1^2 = 1$. [Figure 5](#fig-dual-function) shows that the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of the dual function equals the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) of the original problem.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > dual_lambda <- seq(-6, 2, length.out = 201)
> > dual_curve <- tibble::tibble(
> >   lambda = dual_lambda,
> >   g = -dual_lambda^2 / 4 - dual_lambda
> > )
> > dual_peak <- tibble::tibble(lambda = -2, g = 1)
> > ggplot2::ggplot(dual_curve, ggplot2::aes(lambda, g)) +
> >   ggplot2::geom_hline(yintercept = 1, linetype = "dashed", colour = "grey50") +
> >   ggplot2::geom_line(colour = "#0072B2") +
> >   ggplot2::geom_point(data = dual_peak, colour = "#0072B2", size = 2) +
> >   ggplot2::labs(x = "Lagrange multiplier (lambda)", y = "dual function value")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > dual_lambda = np.linspace(-6, 2, 201)
> > fig, ax = plt.subplots(figsize=(5, 3), layout="constrained")
> > ax.axhline(1, linestyle="--", color="grey")
> > ax.plot(dual_lambda, -dual_lambda**2 / 4 - dual_lambda, color="#0072B2")
> > ax.plot([-2], [1], "o", color="#0072B2")
> > ax.set_xlabel("Lagrange multiplier (lambda)")
> > ax.set_ylabel("dual function value")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Graph of the dual function of lambda, minus lambda squared over 4 minus lambda, for lambda from -6 to 2. The blue curve is a downward-opening parabola whose peak, marked with a point, is at lambda equal to -2 with height 1. A dashed grey horizontal line at height 1 marks the minimum value of the original problem, and it touches the curve only at the peak.](optimization-constrained_files/figure-html/dual-function-fig-r-3.png)](optimization-constrained_files/figure-html/dual-function-fig-r-3.png "Figure 5: The dual function of Example 5 (blue curve) reaches its maximum of 1 at \lambda= -2 (dot), the same value as the minimum of x^2 subject to x= 1 (dashed line).")
> >
> > ## Python
> >
> > [![Graph of the dual function of lambda, minus lambda squared over 4 minus lambda, for lambda from -6 to 2. The blue curve is a downward-opening parabola whose peak, marked with a point, is at lambda equal to -2 with height 1. A dashed grey horizontal line at height 1 marks the minimum value of the original problem, and it touches the curve only at the peak.](optimization-constrained_files/figure-html/dual-function-fig-python-1.png)](optimization-constrained_files/figure-html/dual-function-fig-python-1.png "Figure 5: The dual function of Example 5 (blue curve) reaches its maximum of 1 at \lambda= -2 (dot), the same value as the minimum of x^2 subject to x= 1 (dashed line).")
> >
> > Figure 5: The [dual function](#def-dual-function) of [Example 5](#exm-dual-function) (blue curve) reaches its [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of $1$ at $\lambda= -2$ (dot), the same value as the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) of $x^2$ subject to $x= 1$ (dashed line).

# 3 Quadratic programs

> **NOTE:**
>
> **Definition 11 (Quadratic program (quadratic programming problem))** A **quadratic program**, or **quadratic programming problem**, [\[14\]](#ref-wikipedia_quadratic_programming) is a [minimization problem](#def-minimization-problem) whose [objective](#def-objective-function) is
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}},$$
>
> for a $p \times p$ [positive semidefinite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite) $\mathbf{S}$ and a vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \in \mathbb{R}^p$, and whose [constraints](#def-constraints) are linear equations and linear [inequalities](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality) in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$.

> **NOTE:**
>
> **Example 7 (The closest point of a half-plane to the origin)** Minimizing $x_1^2 + x_2^2$ subject to $x_1 + x_2 \ge 1$ is a [quadratic program](#def-quadratic-program): the [objective](#def-objective-function) is $\tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with $\mathbf{S} = 2 \mathbf{I}_2$, which is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite); $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$; and the single constraint is a linear [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality). The point ${(0.5, 0.5)}^{\top}$ is feasible, since $0.5 + 0.5 = 1$, and its objective value is
>
> $$\begin{aligned}
> f(0.5, 0.5)
> &= 0.25 + 0.25
> \\
> &= 0.5.
> \end{aligned}$$
>
> [Figure 6](#fig-quadratic-program) shows that it is the [minimizer](#def-minimizer-over-feasible-set): it is where the smallest contour [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) of the objective touches the feasible [half-plane](optimization-convex-sets.llms.md#def-half-plane).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # The objective on a grid, for its contour circles.
> > axis_values <- seq(-1.5, 1.5, length.out = 301)
> > grid <- tidyr::expand_grid(x1 = axis_values, x2 = axis_values)
> > grid <- dplyr::mutate(grid, f = x1^2 + x2^2)
> >
> > # The feasible half-plane x1 + x2 >= 1, clipped to the plotted square.
> > feasible <- tibble::tribble(
> >   ~x1, ~x2,
> >   -0.5, 1.5,
> >   1.5, 1.5,
> >   1.5, -0.5
> > )
> > # Contour heights: 0.5 is the minimum over the half-plane; the others frame it.
> > heights <- c(0.25, 0.5, 1, 2)
> > limits <- c(-1.5, 1.5)
> > minimizer <- tibble::tibble(x1 = 0.5, x2 = 0.5)
> >
> > grid |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x1, y = x2) +
> >   ggplot2::geom_polygon(data = feasible, fill = "grey85") +
> >   ggplot2::geom_abline(intercept = 1, slope = -1) +
> >   ggplot2::geom_contour(
> >     mapping = ggplot2::aes(z = f),
> >     breaks = heights, # check-unexplained-choices: allow
> >     colour = "grey30"
> >   ) +
> >   ggplot2::geom_point(data = minimizer, size = 3) +
> >   ggplot2::coord_fixed(xlim = limits, ylim = limits) +
> >   ggplot2::labs(x = "first coordinate", y = "second coordinate")
> > ```
> >
> > [![Contour circles of x1 squared plus x2 squared around the origin, at heights 0.25, 0.5, 1 and 2, drawn on equal axes. The shaded region above the line x1 + x2 = 1 is the feasible half-plane. A dot at (0.5, 0.5) marks where the circle at height 0.5 touches the line.](optimization-constrained_files/figure-html/quadratic-program-plot-3.png)](optimization-constrained_files/figure-html/quadratic-program-plot-3.png "Figure 6: The objective x_1^2 + x_2^2 has circular contours at heights 0.25, 0.5, 1 and 2. The shaded half-plane satisfies x_1 + x_2 \ge 1, and the dot at (0.5, 0.5) is where the contour at height 0.5 touches its edge.")
> >
> > Figure 6: The [objective](#def-objective-function) $x_1^2 + x_2^2$ has circular contours at heights $0.25$, $0.5$, $1$ and $2$. The shaded [half-plane](optimization-convex-sets.llms.md#def-half-plane) satisfies $x_1 + x_2 \ge 1$, and the dot at $(0.5, 0.5)$ is where the contour at height $0.5$ touches its edge.
>
> [Figure 7](#fig-quadratic-program-3d) shows the same [function](https://morrison-lab.github.io/mcs/functions.html#def-function) as a surface.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > qp_axis_sf <- seq(-1.5, 1.5, length.out = 101)
> > qp_grid_sf <- tidyr::expand_grid(x1 = qp_axis_sf, x2 = qp_axis_sf)
> > qp_value_sf <- qp_grid_sf$x1^2 + qp_grid_sf$x2^2
> > qp_n_sf <- length(qp_axis_sf)
> > qp_z_sf <- matrix(qp_value_sf, nrow = qp_n_sf)
> > # The edge x1 + x2 = 1 of the feasible half-plane, lifted onto the surface.
> > qp_edge_x1_sf <- seq(-0.5, 1.5, length.out = 41)
> > qp_edge_sf <- tibble::tibble(x1 = qp_edge_x1_sf)
> > qp_edge_sf$x2 <- 1 - qp_edge_sf$x1
> > qp_edge_sf$z <- qp_edge_sf$x1^2 + qp_edge_sf$x2^2
> > qp_min_sf <- tibble::tibble(x1 = 0.5, x2 = 0.5, z = 0.5)
> > qp_dash_sf <- list(color = "#D55E00", dash = "dash", width = 5)
> > qp_marker_sf <- list(color = "black", size = 5)
> > qp_stops_sf <- c(0, 1)
> > qp_cols_sf <- c("#CCE0F0", "#0072B2")
> > qp_scale_sf <- list(qp_stops_sf, qp_cols_sf)
> > qp_eye_sf <- list(x = 1.6, y = -1.6, z = 0.9)
> > qp_camera_sf <- list(eye = qp_eye_sf)
> > qp_xaxis_sf <- list(title = "x1")
> > qp_yaxis_sf <- list(title = "x2")
> > qp_zaxis_sf <- list(title = "f(x)")
> > qp_scene_sf <- list(
> >   xaxis = qp_xaxis_sf,
> >   yaxis = qp_yaxis_sf,
> >   zaxis = qp_zaxis_sf,
> >   camera = qp_camera_sf
> > )
> > qp_legend_sf <- list(orientation = "h")
> > plotly::plot_ly() |>
> >   plotly::add_surface(
> >     x = qp_axis_sf,
> >     y = qp_axis_sf,
> >     z = qp_z_sf,
> >     colorscale = qp_scale_sf,
> >     showscale = FALSE,
> >     opacity = 0.8
> >   ) |>
> >   plotly::add_trace(
> >     data = qp_edge_sf,
> >     x = ~x1,
> >     y = ~x2,
> >     z = ~z,
> >     type = "scatter3d",
> >     mode = "lines",
> >     line = qp_dash_sf,
> >     name = "above x1 + x2 = 1"
> >   ) |>
> >   plotly::add_trace(
> >     data = qp_min_sf,
> >     x = ~x1,
> >     y = ~x2,
> >     z = ~z,
> >     type = "scatter3d",
> >     mode = "markers",
> >     marker = qp_marker_sf,
> >     name = "minimizer"
> >   ) |>
> >   plotly::layout(scene = qp_scene_sf, legend = qp_legend_sf)
> > ```
> >
> > Figure 7: The [objective](#def-objective-function) $x_1^2 + x_2^2$ of [Example 7](#exm-quadratic-program) as a surface, whose [level curves](vector-calculus-gradients.llms.md#def-level-set) are the [circles](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) in [Figure 6](#fig-quadratic-program). The dashed curve lies above the edge $x_1 + x_2 = 1$ of the feasible [half-plane](optimization-convex-sets.llms.md#def-half-plane), and its lowest point, at ${(0.5, 0.5)}^{\top}$ and height $0.5$, is the dot.

> **NOTE:**
>
> **Theorem 1 (Minimizing a positive definite quadratic under linear constraints)** Let $\mathbf{S}$ be a $p \times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), $\mathbf{A}$ a $p \times m$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent) [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column), and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} \in \mathbb{R}^m$. Then the $m \times m$ matrix $\mathbf{M} \stackrel{\text{def}}{=}{\mathbf{A}}^{\top} \mathbf{S}^{-1} \mathbf{A}$ is invertible, and $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ has exactly one minimizer over the $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$ with ${\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$, namely
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* = \mathbf{S}^{-1} \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}.$$
>
> With $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^* \stackrel{\text{def}}{=}-\mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$, the pair $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^*)$ solves [Equation 9](#eq-kkt), and the minimum value is $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}}^{\top} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$.

> **NOTE:**
>
> *Proof*. The steps marked “transpose of a product” use the [transpose of a product](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#thm-transpose-product), and $\mathbf{S}$ is [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) because it is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite).
>
> $\mathbf{M}$ is invertible. $\mathbf{S}^{-1}$ is positive definite, by the [positive definite inverse theorem](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#thm-pd-inverse), so $\mathbf{M} = {\mathbf{A}}^{\top} \mathbf{S}^{-1} \mathbf{A}$ is positive definite, by [operations that preserve definiteness](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-pd-operations) (part 1), and so invertible, again by the positive definite inverse. $\mathbf{S}^{-1}$ and $\mathbf{M}^{-1}$ are symmetric, by the [inverse of a symmetric matrix](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#cor-inverse-symmetric), because $\mathbf{S}$ and $\mathbf{M}$ are.
>
> $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ satisfies the constraint, and the pair solves [Equation 9](#eq-kkt).
>
> $$\begin{aligned}
> {\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*
> &= {\mathbf{A}}^{\top} \mathbf{S}^{-1} \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(substitute } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* \text{)}
> \\
> &= \mathbf{M} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(definition of } \mathbf{M} \text{)}
> \\
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}},
> && \text{(} \mathbf{M} \mathbf{M}^{-1} = \mathbf{I}_m \text{)}
> \\
> \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^*
> &= \mathbf{S} \mathbf{S}^{-1} \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} - \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(substitute } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* \text{ and } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^* \text{)}
> \\
> &= \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} - \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(} \mathbf{S} \mathbf{S}^{-1} = \mathbf{I}_p \text{)}
> \\
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{p \times 1}.
> && \text{(subtract)}
> \end{aligned}$$
>
> $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is the unique minimizer. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ satisfy ${\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$, so
>
> $$\begin{aligned}
> {\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} &= {\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- {\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* \\
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} \\
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{m \times 1}
> \end{aligned}$$
>
> (matrix products distribute; both points satisfy the constraint). First, the cross term vanishes:
>
> $$\begin{aligned}
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathbf{S}^{-1} \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(substitute } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* \text{)}
> \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(} \mathbf{S} \mathbf{S}^{-1} = \mathbf{I}_p \text{)}
> \\
> &= {({\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}})}^{\top} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(transpose of a product; } {({\mathbf{A}}^{\top})}^{\top} = \mathbf{A} \text{)}
> \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{m \times 1}}^{\top} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(} {\mathbf{A}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{m \times 1} \text{)}
> \\
> &= 0.
> && \text{(a product with a zero factor is zero)}
> \end{aligned}$$
>
> Then
>
> $$\begin{aligned}
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= \tfrac{1}{2}\,{(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}})}^{\top} \mathbf{S} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}})
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} \text{)}
> \\
> &= \tfrac{1}{2} \mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*{}}^{\top} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top}\right)\mathclose{} \mathbf{S} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}})
> && \text{(the transpose of a sum is the sum of the transposes)}
> \\
> &= \tfrac{1}{2} \mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*{}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*{}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}\right)\mathclose{}
> && \text{(distribute)}
> \\
> &= \tfrac{1}{2} \mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*{}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} {\mathbf{S}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}\right)\mathclose{}
> && \text{(} 1 \times 1 \text{: } {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*{}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} = {({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*{}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}})}^{\top} \text{; transpose of a product)}
> \\
> &= \tfrac{1}{2} \mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*{}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + 2\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}\right)\mathclose{}
> && \text{(} {\mathbf{S}}^{\top} = \mathbf{S} \text{; combine)}
> \\
> &= \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*{}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(distribute } \tfrac{1}{2} \text{)}
> \\
> &= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) + \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(the cross term is } 0 \text{)}
> \\
> &\ge f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*),
> && \text{(} \mathbf{S} \text{ is positive definite)}
> \end{aligned}$$
>
> with equality only when $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{p \times 1}$, that is, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$.
>
> **The minimum value.**
>
> $$\begin{aligned}
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)
> &= \tfrac{1}{2}\,{(\mathbf{S}^{-1} \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}})}^{\top} \mathbf{S} \mathbf{S}^{-1} \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(substitute } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* \text{)}
> \\
> &= \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}}^{\top}\,{(\mathbf{M}^{-1})}^{\top}\,{\mathbf{A}}^{\top}\,{(\mathbf{S}^{-1})}^{\top}\,\mathbf{S} \mathbf{S}^{-1} \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(transpose of a product, applied repeatedly)}
> \\
> &= \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}}^{\top} \mathbf{M}^{-1} {\mathbf{A}}^{\top} \mathbf{S}^{-1} \mathbf{S} \mathbf{S}^{-1} \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(} \mathbf{S}^{-1} \text{ and } \mathbf{M}^{-1} \text{ are symmetric)}
> \\
> &= \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}}^{\top} \mathbf{M}^{-1} {\mathbf{A}}^{\top} \mathbf{S}^{-1} \mathbf{A} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(} \mathbf{S}^{-1} \mathbf{S} = \mathbf{I}_p \text{)}
> \\
> &= \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}}^{\top} \mathbf{M}^{-1} \mathbf{M} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(definition of } \mathbf{M} \text{)}
> \\
> &= \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}}^{\top} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}.
> && \text{(} \mathbf{M}^{-1} \mathbf{M} = \mathbf{I}_m \text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 8 (The closest point on a line to the origin)** Minimize $x_1^2 + x_2^2$ subject to $3 x_1 + 4 x_2 = 5$. In the form of [Theorem 1](#thm-qp-equality), $x_1^2 + x_2^2 = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} (2 \mathbf{I}_2) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, so $\mathbf{S} = 2 \mathbf{I}_2$, $\mathbf{A} = {(3, 4)}^{\top}$ ($p = 2$, $m = 1$) and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} = [5]$. The hypotheses hold: $2 \mathbf{I}_2$ is positive definite, and the single column ${(3, 4)}^{\top}$ is nonzero, so it is linearly independent. Also $\mathbf{S}^{-1} = \tfrac{1}{2} \mathbf{I}_2$. Then, from the formulas of [Theorem 1](#thm-qp-equality),
>
> $$\begin{aligned}
> \mathbf{M}
> &= {\mathbf{A}}^{\top}\,\tfrac{1}{2} \mathbf{I}_2\,\mathbf{A} \\
> &= \tfrac{1}{2}\,(3^2 + 4^2) \\
> &= \tfrac{25}{2},
> \\
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*
> &= \tfrac{1}{2} \mathbf{I}_2 \begin{bmatrix} 3 \\ 4 \end{bmatrix} \mathopen{}\left(\tfrac{2}{25}\right)\mathclose{} (5) \\
> &= \tfrac{5}{25} \begin{bmatrix} 3 \\ 4 \end{bmatrix} \\
> &= \begin{bmatrix} 0.6 \\ 0.8 \end{bmatrix},
> \\
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^*
> &= -\mathopen{}\left(\tfrac{2}{25}\right)\mathclose{} (5) \\
> &= -0.4,
> \\
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)
> &= \tfrac{1}{2} (5) \mathopen{}\left(\tfrac{2}{25}\right)\mathclose{} (5) \\
> &= 1.
> \end{aligned}$$
>
> Checks:
>
> - the constraint:
>
>   $$\begin{aligned}
>   3 (0.6) + 4 (0.8) &= 1.8 + 3.2 \\
>   &= 5;
>   \end{aligned}$$
>
> - the first block of [Equation 9](#eq-kkt):
>
>   $$\begin{aligned}
>   \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^* &= {(1.2, 1.6)}^{\top} + {(3, 4)}^{\top} (-0.4) \\
>   &= {(1.2, 1.6)}^{\top} - {(1.2, 1.6)}^{\top} \\
>   &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{2 \times 1};
>   \end{aligned}$$
>
> - the value:
>
>   $$\begin{aligned}
>   0.6^2 + 0.8^2 &= 0.36 + 0.64 \\
>   &= 1.
>   \end{aligned}$$
>
> Geometrically, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is the point of the line nearest the origin, at distance $1$.

> **NOTE:**
>
> Show code
>
> ``` downlit
> ll_theta_ll <- seq(0, 2 * pi, length.out = 201)
> ll_radii_ll <- c(0.5, 1, 1.5)
> ll_circles_ll <- expand.grid(theta = ll_theta_ll, radius = ll_radii_ll)
> ll_circles_ll$x1 <- ll_circles_ll$radius * cos(ll_circles_ll$theta)
> ll_circles_ll$x2 <- ll_circles_ll$radius * sin(ll_circles_ll$theta)
> ll_line_x1_ll <- c(-0.5, 2)
> ll_line_x2_ll <- (5 - 3 * ll_line_x1_ll) / 4
> ll_line_ll <- tibble::tibble(x1 = ll_line_x1_ll, x2 = ll_line_x2_ll)
> ll_point_ll <- tibble::tibble(x1 = 0.6, x2 = 0.8)
> ll_arrow_ll <- tibble::tibble(x = 0, y = 0, xend = 0.6, yend = 0.8)
> ll_aes_ll <- ggplot2::aes(x1, x2)
> ll_aes_circle_ll <- ggplot2::aes(x1, x2, group = radius)
> ll_aes_arrow_ll <- ggplot2::aes(x = x, y = y, xend = xend, yend = yend)
> ll_head_length_ll <- grid::unit(0.15, "inches")
> ll_head_ll <- grid::arrow(length = ll_head_length_ll)
> ll_lim_ll <- c(-1.6, 2)
> ggplot2::ggplot() +
>   ggplot2::geom_path(
>     data = ll_circles_ll, mapping = ll_aes_circle_ll, colour = "grey60"
>   ) +
>   ggplot2::geom_line(
>     data = ll_line_ll, mapping = ll_aes_ll, colour = "#0072B2"
>   ) +
>   ggplot2::geom_segment(
>     data = ll_arrow_ll, mapping = ll_aes_arrow_ll,
>     colour = "#D55E00", arrow = ll_head_ll
>   ) +
>   ggplot2::geom_point(
>     data = ll_point_ll, mapping = ll_aes_ll, colour = "#D55E00", size = 3
>   ) +
>   ggplot2::coord_fixed(xlim = ll_lim_ll, ylim = ll_lim_ll) +
>   ggplot2::labs(x = "x1", y = "x2")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> ll_theta_ll = np.linspace(0, 2 * np.pi, 201)
> fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> for ll_radius_ll in (0.5, 1, 1.5):
>     ax.plot(ll_radius_ll * np.cos(ll_theta_ll),
>             ll_radius_ll * np.sin(ll_theta_ll), color="grey")
> ll_x1_ll = np.array([-0.5, 2])
> ax.plot(ll_x1_ll, (5 - 3 * ll_x1_ll) / 4, color="#0072B2")
> ax.annotate("", xy=(0.6, 0.8), xytext=(0, 0),
>             arrowprops={"arrowstyle": "->", "color": "#D55E00"})
> ax.plot(0.6, 0.8, "o", color="#D55E00", markersize=8)
> ax.set_xlim(-1.6, 2)
> #> (-1.6, 2.0)
> ax.set_ylim(-1.6, 2)
> #> (-1.6, 2.0)
> ax.set_aspect("equal")
> ax.set_xlabel("x1")
> ax.set_ylabel("x2")
> plt.show();
> ```
>
> ## R
>
> [![Plot over the plane of concentric circles centered at the origin, in grey, with radii 0.5, 1 and 1.5, and a blue straight line 3 x1 plus 4 x2 equals 5 running from upper left to lower right. The line touches the circle of radius 1 at the point (0.6, 0.8), marked by a vermilion circle, and stays outside the circle everywhere else. A vermilion arrow from the origin to that point is perpendicular to the line.](optimization-constrained_files/figure-html/lagrange-line-r-1.png)](optimization-constrained_files/figure-html/lagrange-line-r-1.png "Figure 8: The level curves x_1^2 + x_2^2 = c of the objective (circles) and the constraint line 3 x_1 + 4 x_2 = 5. The line touches the circle c = 1 at the minimizer {(0.6, 0.8)}^{\top} (Example 8), and the arrow from the origin to that point points along the gradient there, which is perpendicular to the line.")
>
> ## Python
>
> [![Plot over the plane of concentric circles centered at the origin, in grey, with radii 0.5, 1 and 1.5, and a blue straight line 3 x1 plus 4 x2 equals 5 running from upper left to lower right. The line touches the circle of radius 1 at the point (0.6, 0.8), marked by a vermilion circle, and stays outside the circle everywhere else. A vermilion arrow from the origin to that point is perpendicular to the line.](optimization-constrained_files/figure-html/lagrange-line-python-1.png)](optimization-constrained_files/figure-html/lagrange-line-python-1.png "Figure 8: The level curves x_1^2 + x_2^2 = c of the objective (circles) and the constraint line 3 x_1 + 4 x_2 = 5. The line touches the circle c = 1 at the minimizer {(0.6, 0.8)}^{\top} (Example 8), and the arrow from the origin to that point points along the gradient there, which is perpendicular to the line.")
>
> Figure 8: The [level curves](vector-calculus-gradients.llms.md#def-level-curve) $x_1^2 + x_2^2 = c$ of the [objective](#def-objective-function) ([circles](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-circle)) and the constraint line $3 x_1 + 4 x_2 = 5$. The line touches the circle $c = 1$ at the [minimizer](#def-minimizer-over-feasible-set) ${(0.6, 0.8)}^{\top}$ ([Example 8](#exm-qp-equality)), and the arrow from the origin to that [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) points along the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) there, which is perpendicular to the line.

> **NOTE:**
>
> Show code
>
> ``` downlit
> ll_x1_sf <- seq(-1.6, 2, length.out = 101)
> ll_x2_sf <- seq(-1.6, 2, length.out = 101)
> ll_grid_sf <- tidyr::expand_grid(x1 = ll_x1_sf, x2 = ll_x2_sf)
> ll_value_sf <- ll_grid_sf$x1^2 + ll_grid_sf$x2^2
> ll_n2_sf <- length(ll_x2_sf)
> ll_z_sf <- matrix(ll_value_sf, nrow = ll_n2_sf)
> ll_l_x1_sf <- seq(-0.5, 2, length.out = 101)
> ll_line_sf <- tibble::tibble(x1 = ll_l_x1_sf)
> ll_line_sf$x2 <- (5 - 3 * ll_line_sf$x1) / 4
> ll_line_sf$z <- ll_line_sf$x1^2 + ll_line_sf$x2^2
> ll_point_sf <- tibble::tibble(x1 = 0.6, x2 = 0.8, z = 1)
> ll_line_style_sf <- list(color = "#0072B2", width = 5)
> ll_mark_sf <- list(color = "#D55E00", size = 6, symbol = "circle")
> ll_stops_sf <- c(0, 1)
> ll_cols_sf <- c("#E5E5E5", "#808080")
> ll_scale_sf <- list(ll_stops_sf, ll_cols_sf)
> ll_eye_sf <- list(x = 1.6, y = -1.6, z = 0.9)
> ll_camera_sf <- list(eye = ll_eye_sf)
> ll_xaxis_sf <- list(title = "x1")
> ll_yaxis_sf <- list(title = "x2")
> ll_zaxis_sf <- list(title = "f(x)")
> ll_scene_sf <- list(
>   xaxis = ll_xaxis_sf,
>   yaxis = ll_yaxis_sf,
>   zaxis = ll_zaxis_sf,
>   camera = ll_camera_sf
> )
> ll_legend_sf <- list(orientation = "h")
> plotly::plot_ly() |>
>   plotly::add_surface(
>     x = ll_x1_sf,
>     y = ll_x2_sf,
>     z = ll_z_sf,
>     colorscale = ll_scale_sf,
>     showscale = FALSE,
>     opacity = 0.7
>   ) |>
>   plotly::add_trace(
>     data = ll_line_sf,
>     x = ~x1,
>     y = ~x2,
>     z = ~z,
>     type = "scatter3d",
>     mode = "lines",
>     line = ll_line_style_sf,
>     name = "constraint"
>   ) |>
>   plotly::add_markers(
>     data = ll_point_sf,
>     x = ~x1,
>     y = ~x2,
>     z = ~z,
>     marker = ll_mark_sf,
>     name = "minimizer"
>   ) |>
>   plotly::layout(scene = ll_scene_sf, legend = ll_legend_sf)
> ```
>
> Show code
>
> ``` python
> import html
> import numpy as np
> import plotly.graph_objects as go
>
> fig_alt = (
>     "Surface plot of x1 squared plus x2 squared over x1 and x2 from -1.6 to 2, "
>     "a bowl opening upward with its lowest point at the origin. A blue curve on "
>     "the bowl lies above the straight line 3 x1 plus 4 x2 equals 5, running "
>     "from upper left to lower right. Its lowest point, above (0.6, 0.8) at "
>     "height 1, is marked by a vermilion circle. That height is the smallest "
>     "value of x1 squared plus x2 squared on the line."
> )
>
> ll_x_3d = np.linspace(-1.6, 2, 101)
> ll_line_x1_3d = np.linspace(-0.5, 2, 101)
> ll_line_x2_3d = (5 - 3 * ll_line_x1_3d) / 4
> ll_line_z_3d = ll_line_x1_3d**2 + ll_line_x2_3d**2
> ll_xx_3d, ll_yy_3d = np.meshgrid(ll_x_3d, ll_x_3d)
> fig = go.Figure(data=[
>     go.Surface(
>         x=ll_x_3d,
>         y=ll_x_3d,
>         z=ll_xx_3d**2 + ll_yy_3d**2,
>         colorscale=[[0, "#E5E5E5"], [1, "#808080"]],
>         showscale=False,
>         opacity=0.6,
>         showlegend=False,
>     ),
>     go.Scatter3d(x=ll_line_x1_3d, y=ll_line_x2_3d, z=ll_line_z_3d,
>                  mode="lines", line=dict(color="#0072B2", width=5),
>                  name="constraint"),
>     go.Scatter3d(x=[0.6], y=[0.8], z=[1], mode="markers",
>                  marker=dict(color="#D55E00", size=4, symbol="circle"),
>                  name="minimizer"),
> ])
> fig.update_layout(
>     scene=dict(
>         xaxis_title="x1",
>         yaxis_title="x2",
>         zaxis_title="f(x)",
>         camera=dict(eye=dict(x=1.6, y=-1.6, z=0.9)),
>     ),
>     legend=dict(orientation="h"),
> );
> print(
>     "```{=html}\n"
>     + f'<div role="img" aria-label="{html.escape(fig_alt)}">\n'
>     + fig.to_html(full_html=False, include_plotlyjs="cdn")
>     + "\n</div>\n```"
> )
> ```
>
> ## R
>
> ## Python
>
> Figure 9: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of the [objective](#def-objective-function) $x_1^2 + x_2^2$, the surface whose [level curves](vector-calculus-gradients.llms.md#def-level-curve) ([circles](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-circle)) are in [Figure 8](#fig-lagrange-line), with the constraint line $3 x_1 + 4 x_2 = 5$ lifted onto it. Along the constraint the objective is lowest above the [minimizer](#def-minimizer-over-feasible-set) ${(0.6, 0.8)}^{\top}$ ([Example 8](#exm-qp-equality)), where the line touches the circle $c = 1$.

> **NOTE:**
>
> **Example 9 (The hypotheses are needed)**  
>
> - If $\mathbf{S}$ is not positive definite there may be no minimizer: with $\mathbf{S} = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ and the constraint $x_1 = 1$ ($\mathbf{A} = {(1, 0)}^{\top}$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} = [1]$), $f(1, x_2) = \tfrac{1}{2} (1 - x_2^2)$ decreases without bound as $x_2$ grows.
>
> - If the columns of $\mathbf{A}$ are dependent, $\mathbf{M}$ is not invertible: with $\mathbf{S} = \mathbf{I}_2$ and $\mathbf{A} = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$,
>
>   $$\begin{aligned}
>   \mathbf{M} &= {\mathbf{A}}^{\top} \mathbf{A} \\
>   &= \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix},
>   \end{aligned}$$
>
>   whose columns are equal. So $\mathbf{M} {(1, -1)}^{\top} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{2 \times 1}$, and $\mathbf{M}$ is not [invertible](https://morrison-lab.github.io/lads/linear-algebra-diagonalization.html#thm-invertible-rank), since a [square matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-square-matrix) is invertible exactly when its [null space](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-null-space) is zero. The two constraints both read $x_1 + x_2 = b_i$, so they have no solution at all when $b_1 \ne b_2$. When $b_1 = b_2$ a unique minimizer still exists,
>
>   $$\begin{aligned}
>   x_1 &= x_2 \\
>   &= b_1 / 2,
>   \end{aligned}$$
>
>   but the formula of [Theorem 1](#thm-qp-equality) cannot produce it.

> **NOTE:**
>
> Show code
>
> ``` downlit
> qf_x2_qf <- seq(-3, 3, length.out = 201)
> qf_curve_qf <- tibble::tibble(x2 = qf_x2_qf, f = 0.5 * (1 - qf_x2_qf^2))
> ggplot2::ggplot(qf_curve_qf, ggplot2::aes(x2, f)) +
>   ggplot2::geom_line(colour = "#0072B2") +
>   ggplot2::labs(x = "x2", y = "f(1, x2)")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> qf_x2_ax = np.linspace(-3, 3, 201)
> fig, ax = plt.subplots(figsize=(5, 3), layout="constrained")
> ax.plot(qf_x2_ax, 0.5 * (1 - qf_x2_ax**2), color="#0072B2")
> ax.set_xlabel("x2")
> ax.set_ylabel("f(1, x2)")
> plt.show();
> ```
>
> ## R
>
> [![Graph of the value of f along the constraint line x1 equals 1, against x2 from -3 to 3. The blue curve is a downward-opening parabola with its peak of 0.5 at x2 equal to 0, and it falls without bound on both sides, so it has no lowest point.](optimization-constrained_files/figure-html/qp-equality-fails-fig-r-1.png)](optimization-constrained_files/figure-html/qp-equality-fails-fig-r-1.png "Figure 10: The first case of Example 9: with \mathbf{S} = \operatorname{diag}(1, -1), which is not positive definite, the value f(1, x_2) along the constraint x_1 = 1 falls without bound as \mathopen{}\left|x_2\right|\mathclose{} grows, so this problem has no minimizer.")
>
> ## Python
>
> [![Graph of the value of f along the constraint line x1 equals 1, against x2 from -3 to 3. The blue curve is a downward-opening parabola with its peak of 0.5 at x2 equal to 0, and it falls without bound on both sides, so it has no lowest point.](optimization-constrained_files/figure-html/qp-equality-fails-fig-python-1.png)](optimization-constrained_files/figure-html/qp-equality-fails-fig-python-1.png "Figure 10: The first case of Example 9: with \mathbf{S} = \operatorname{diag}(1, -1), which is not positive definite, the value f(1, x_2) along the constraint x_1 = 1 falls without bound as \mathopen{}\left|x_2\right|\mathclose{} grows, so this problem has no minimizer.")
>
> Figure 10: The first case of [Example 9](#exm-qp-equality-fails): with $\mathbf{S} = \operatorname{diag}(1, -1)$, which is not [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), the [value](https://morrison-lab.github.io/mcs/functions.html#def-value) $f(1, x_2)$ along the constraint $x_1 = 1$ falls without [bound](https://morrison-lab.github.io/mcs/sets.html#def-bound) as $\mathopen{}\left|x_2\right|\mathclose{}$ grows, so this problem has no [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer).

# 4 Sensitivity to the constraints

> **NOTE:**
>
> **Definition 12 (Sensitivity)** Suppose a minimization problem ([Definition 5](#def-minimization-problem)) depends on a vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} \in \mathbb{R}^m$, and let $f^*(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}})$ be its minimum value, as a function of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$. Where $f^*$ has a [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}} f^*(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}})$, that gradient is the **sensitivity** of the minimum value to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$: by the definition of a [partial derivative](vector-calculus-gradients.llms.md#def-partial-derivative), its entry $i$ is the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) as a change in $b_i$ alone shrinks to $0$, of the resulting change in the minimum value divided by the change in $b_i$.

> **NOTE:**
>
> **Example 10 (The sensitivity of a one-point problem)** Minimize $x^2$ subject to $x = b$, for a number $b$. The feasible set ([Definition 1](#def-feasible-set)) is $\mathopen{}\left\{b\right\}\mathclose{}$, so the minimum value is $f^*(b) = b^2$, and its sensitivity to $b$ is $\frac{d }{d b} f^*(b) = 2b$. At $b = 3$ the sensitivity is $6$: moving $b$ from $3$ to $3.1$ raises the minimum value from $9$ to $9.61$, an increase of $0.61$, close to $6 \times 0.1 = 0.6$.
>
> [Figure 11](#fig-sensitivity) draws the minimum value and the line with that [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > sn_b <- seq(0, 5, length.out = 101)
> > sn_lines <- tibble::tibble(
> >   b = c(sn_b, sn_b),
> >   value = c(sn_b^2, 9 + 6 * (sn_b - 3)),
> >   line = rep(c("Minimum value", "Tangent line"), each = 101)
> > )
> > ggplot2::ggplot(
> >   sn_lines,
> >   ggplot2::aes(x = b, y = value, colour = line, linetype = line)
> > ) +
> >   ggplot2::geom_line() +
> >   ggplot2::annotate("point", x = 3, y = 9, size = 3) +
> >   ggplot2::scale_colour_manual(values = c("#0072B2", "#D55E00")) +
> >   ggplot2::scale_linetype_manual(values = c("solid", "dashed")) +
> >   ggplot2::labs(
> >     x = "Right side of the constraint, b",
> >     y = "Value",
> >     colour = NULL,
> >     linetype = NULL
> >   ) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > sn_b_ax = np.linspace(0, 5, 101)
> > fig, ax = plt.subplots(figsize=(5, 3.5), layout="constrained")
> > ax.plot(sn_b_ax, sn_b_ax**2, color="#0072B2", label="Minimum value")
> > ax.plot(sn_b_ax, 9 + 6 * (sn_b_ax - 3), "--", color="#D55E00",
> >         label="Tangent line")
> > ax.plot(3, 9, "o", color="black")
> > ax.set_xlabel("Right side of the constraint, b")
> > ax.set_ylabel("Value")
> > fig.legend(loc="outside lower center", ncols=2)
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Line graph for b from 0 to 5. The blue curve, b squared, rises from 0 to 25. The vermilion dashed line touches it at the black point where b is 3 and the value is 9. The line crosses 0 at b of 1.5 and reaches 21 at b of 5, below the curve.](optimization-constrained_files/figure-html/sensitivity-fig-r-3.png)](optimization-constrained_files/figure-html/sensitivity-fig-r-3.png "Figure 11: The curve shows the minimum value of the problem in Example 10, as the right side of its constraint changes. The slope of the tangent line at the black dot is the sensitivity, 6. The curve stays close to the line near the dot.")
> >
> > ## Python
> >
> > [![Line graph for b from 0 to 5. The blue curve, b squared, rises from 0 to 25. The vermilion dashed line touches it at the black point where b is 3 and the value is 9. The line crosses 0 at b of 1.5 and reaches 21 at b of 5, below the curve.](optimization-constrained_files/figure-html/sensitivity-fig-python-1.png)](optimization-constrained_files/figure-html/sensitivity-fig-python-1.png "Figure 11: The curve shows the minimum value of the problem in Example 10, as the right side of its constraint changes. The slope of the tangent line at the black dot is the sensitivity, 6. The curve stays close to the line near the dot.")
> >
> > Figure 11: The curve shows the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) value of the [problem](#def-minimization-problem) in [Example 10](#exm-sensitivity), as the right side of its constraint changes. The [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of the [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) at the black dot is the [sensitivity](#def-sensitivity), $6$. The curve stays close to the line near the dot.

> **NOTE:**
>
> **Corollary 1 (The multiplier is the sensitivity of the minimum value)** In [Theorem 1](#thm-qp-equality), write the minimum value as a function of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$, $f^*(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}) = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}}^{\top} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$. Its sensitivity to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$ ([Definition 12](#def-sensitivity)) is
>
> $$\begin{aligned}
> \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}} f^*(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}})
> &= \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} \\
> &= -\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^*.
> \end{aligned}$$

> **NOTE:**
>
> *Proof*. $\mathbf{M}^{-1}$ is symmetric and does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$, so [derivative of a quadratic form](vector-calculus-derivative-rules.llms.md#cor-quadratic-form-symmetric) applies with $\mathbf{M}^{-1}$ in place of $\mathbf{S}$:
>
> $$\begin{aligned}
> \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}} f^*(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}})
> &= \tfrac{1}{2}\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}} \mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}}^{\top} \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right)\mathclose{}
> && \text{(constant multiple)}
> \\
> &= \tfrac{1}{2} \mathopen{}\left(2 \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right)\mathclose{}
> && \text{(derivative of a quadratic form)}
> \\
> &= \mathbf{M}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> && \text{(simplify)}
> \\
> &= -\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^*.
> && \text{(definition of } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\lambda}}\vphantom{\lambda}}^* \text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 11 (Moving the line)** In [Example 8](#exm-qp-equality) with a general right side $b$ in place of $5$, $\mathbf{M}^{-1} = \tfrac{2}{25}$ and
>
> $$\begin{aligned}
> f^*(b) &= \tfrac{1}{2} \mathopen{}\left(\tfrac{2}{25}\right)\mathclose{}\,b^2 \\
> &= \tfrac{b^2}{25},
> \end{aligned}$$
>
> so $\frac{d }{d b} f^*(b) = \tfrac{2b}{25}$. At $b = 5$ this derivative is
>
> $$\begin{aligned}
> \tfrac{10}{25} &= 0.4 \\
> &= -\lambda^*:
> \end{aligned}$$
>
> moving the line $3 x_1 + 4 x_2 = b$ outward by a small step $\varepsilon$ in $b$ raises the minimum value by about $0.4\,\varepsilon$.
>
> [Figure 12](#fig-qp-sensitivity) draws the minimum value and its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) where the right side is $5$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > qs_b <- seq(0, 10, length.out = 101)
> > qs_lines <- tibble::tibble(
> >   b = c(qs_b, qs_b),
> >   value = c(qs_b^2 / 25, 1 + 0.4 * (qs_b - 5)),
> >   line = rep(c("Minimum value", "Tangent line"), each = 101)
> > )
> > ggplot2::ggplot(
> >   qs_lines,
> >   ggplot2::aes(x = b, y = value, color = line, linetype = line)
> > ) +
> >   ggplot2::geom_line() +
> >   ggplot2::annotate("point", x = 5, y = 1, size = 3) +
> >   ggplot2::scale_color_manual(values = c("#0072B2", "#D55E00")) +
> >   ggplot2::scale_linetype_manual(values = c("solid", "dashed")) +
> >   ggplot2::labs(
> >     x = "Right side of the constraint, b",
> >     y = "Value",
> >     color = NULL,
> >     linetype = NULL
> >   ) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > qs_b_ax = np.linspace(0, 10, 101)
> > fig, ax = plt.subplots(figsize=(5, 3.5), layout="constrained")
> > ax.plot(qs_b_ax, qs_b_ax**2 / 25, color="#0072B2", label="Minimum value")
> > ax.plot(qs_b_ax, 1 + 0.4 * (qs_b_ax - 5), "--", color="#D55E00",
> >         label="Tangent line")
> > ax.plot(5, 1, "o", color="black")
> > ax.set_xlabel("Right side of the constraint, b")
> > ax.set_ylabel("Value")
> > fig.legend(loc="outside lower center", ncols=2)
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Line graph for b from 0 to 10. The blue curve, b squared over 25, rises from 0 to 4. The vermilion dashed line touches it at the black point where b is 5 and the value is 1. The line crosses 0 at b of 2.5 and reaches 3 at b of 10, below the curve.](optimization-constrained_files/figure-html/qp-sensitivity-fig-r-3.png)](optimization-constrained_files/figure-html/qp-sensitivity-fig-r-3.png "Figure 12: The solid curve is the minimum value in Example 11, as the right side of the constraint changes. The marked point is where the right side is 5. The tangent line there has slope 0.4, which is -\lambda^*.")
> >
> > ## Python
> >
> > [![Line graph for b from 0 to 10. The blue curve, b squared over 25, rises from 0 to 4. The vermilion dashed line touches it at the black point where b is 5 and the value is 1. The line crosses 0 at b of 2.5 and reaches 3 at b of 10, below the curve.](optimization-constrained_files/figure-html/qp-sensitivity-fig-python-1.png)](optimization-constrained_files/figure-html/qp-sensitivity-fig-python-1.png "Figure 12: The solid curve is the minimum value in Example 11, as the right side of the constraint changes. The marked point is where the right side is 5. The tangent line there has slope 0.4, which is -\lambda^*.")
> >
> > Figure 12: The solid curve is the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) value in [Example 11](#exm-qp-sensitivity), as the right side of the constraint changes. The marked [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) is where the right side is $5$. The [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) there has [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) $0.4$, which is $-\lambda^*$.

# Definitions on this page

- [Definition 1 (Feasible set)](#def-feasible-set)
- [Definition 2 (Constraints)](#def-constraints)
- [Definition 3 (Objective function, objective)](#def-objective-function)
- [Definition 4 (Minimizer over a feasible set)](#def-minimizer-over-feasible-set)
- [Definition 5 (Minimization problem)](#def-minimization-problem)
- [Definition 6 (Optimization algorithm)](#def-optimization-algorithm)
- [Definition 7 (Lagrangian)](#def-lagrangian)
- [Definition 8 (Lagrange multipliers)](#def-lagrange-multipliers)
- [Definition 9 (Dual function, Lagrange dual function)](#def-dual-function)
- [Definition 10 (Dual problem, Lagrange dual problem)](#def-dual-problem)
- [Definition 11 (Quadratic program (quadratic programming problem))](#def-quadratic-program)
- [Definition 12 (Sensitivity)](#def-sensitivity)

Back to top

## References

\[1\]

H. Zhou, “Optimization and multivariate calculus.” Lecture notes for Biostat 216, Mathematical Methods for Biostatistics, University of California, Los Angeles, 2024. Accessed: Oct. 05, 2026. \[Online\]. Available: <https://ucla-biostat-216.github.io/2024fall/slides/13-optim/13-optim.html>

\[2\]

Wikipedia contributors, “Feasible region — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Feasible_region>

\[3\]

Wikipedia contributors, “Constraint (mathematics) — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Constraint_(mathematics)>

\[4\]

Wiktionary contributors, “Constraint — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/constraint>

\[5\]

Wikipedia contributors, “Mathematical optimization — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Mathematical_optimization>

\[6\]

Wiktionary contributors, “Objective function — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/objective_function>

\[7\]

Wikipedia contributors, “Lagrange multiplier — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Lagrange_multiplier>

\[8\]

Wiktionary contributors, “Lagrangian — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/Lagrangian>

\[9\]

S. Boyd and L. Vandenberghe, *Convex optimization*. Cambridge University Press, 2004. doi: [10.1017/CBO9780511804441](https://doi.org/10.1017/CBO9780511804441).

\[10\]

Wiktionary contributors, “Lagrange — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/Lagrange>

\[11\]

Wiktionary contributors, “Dual — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/dual>

\[12\]

Wiktionary contributors, “Function — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/function>

\[13\]

Wikipedia contributors, “Duality (optimization) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Dual_problem>

\[14\]

Wikipedia contributors, “Quadratic programming — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Quadratic_programming>
