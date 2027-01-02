# When a Minimum Exists

Code

Published

Last modified: 2027-01-01 18:04:29 (PST)

The conditions on the [Optimality Conditions](optimization-optimality.llms.md#sec-optimality-first-order) page say what a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) must look like, if there is one. This page gives conditions under which one exists.

# 1 Interior and boundary

> **NOTE:**
>
> **Definition 1 (Interior point)** Let $K$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of $\mathbb{R}^p$. A point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ of $\mathbb{R}^p$ is an **interior point** of $K$ if some [ball](vector-calculus-hessian.llms.md#def-ball) around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is a [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of $K$ [\[1\]](#ref-wikipedia_interior_topology), [\[2\]](#ref-wiktionary_interior_point):
>
> $${B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} \subseteq K \text{ for some } r > 0 \tag{1}$$

> **NOTE:**
>
> **Definition 2 (Boundary point)** Let $K$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of $\mathbb{R}^p$. A point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ of $\mathbb{R}^p$ is a **boundary point** of $K$ if every [ball](vector-calculus-hessian.llms.md#def-ball) around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ holds a point of $K$ and a point outside $K$ [\[3\]](#ref-wikipedia_boundary_topology).

> **NOTE:**
>
> **Definition 3 (Open set)** A [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of $\mathbb{R}^p$ is **open** if each of its points is an [interior point](#def-interior-point) of it [\[4\]](#ref-wikipedia_open_set), [\[5\]](#ref-wiktionary_open_set).

> **NOTE:**
>
> **Definition 4 (Closed set)** A [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of $\mathbb{R}^p$ is **closed** if it holds all of its [boundary points](#def-boundary-point) [\[6\]](#ref-wikipedia_closed_set), [\[7\]](#ref-wiktionary_closed_set).

> **NOTE:**
>
> **Definition 5 (Bounded set)** A [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $K$ of [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of $\mathbb{R}^p$ is **bounded** if it is a [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of some [ball](vector-calculus-hessian.llms.md#def-ball) around the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector) [\[8\]](#ref-wikipedia_bounded_set), [\[9\]](#ref-wiktionary_bounded):
>
> $$K \subseteq {B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}} \text{ for some } r > 0 \tag{2}$$

> **NOTE:**
>
> **Example 1 (Two discs and a square)** [Figure 1](#fig-open-closed) shows three [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) in the plane:
>
> - The disc $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} < 1\right\}\mathclose{}$ is [open](#def-open-set). Its [boundary points](#def-boundary-point) form the [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) around it, and none of them is in the disc.
> - The disc $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} \le 1\right\}\mathclose{}$ is [closed](#def-closed-set). Its boundary points are the same circle, and all of them are in this disc.
> - The square $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : x_1 \in (0, 1] \text{ and } x_2 \in (0, 1]\right\}\mathclose{}$ is neither open nor closed. It holds its right and top edges, and not its left and bottom edges.
>
> All three are [bounded](#def-bounded-set), since each is a [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of ${B_{2}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}$.
>
> A [closed half-space](https://morrison-lab.github.io/lads/linear-algebra-affine-subspaces.html#def-closed-half-space) such as $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : x_1 \ge 0\right\}\mathclose{}$ is a [closed set](#def-closed-set) that is not bounded.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set_names <- c("open disc", "closed disc", "neither")
> > angles <- seq(
> >   from = 0,
> >   to = 2 * pi,
> >   length.out = 121
> > )
> > circle <- tibble::tibble(angle = angles) |>
> >   dplyr::mutate(
> >     first = cos(angle),
> >     second = sin(angle)
> >   )
> > disc_names <- c("open disc", "closed disc")
> > discs <- circle |>
> >   tidyr::expand_grid(shape = disc_names)
> > square <- tibble::tribble(
> >   ~first, ~second,
> >   0, 0,
> >   1, 0,
> >   1, 1,
> >   0, 1
> > ) |>
> >   dplyr::mutate(shape = "neither")
> > areas <- discs |>
> >   dplyr::bind_rows(square) |>
> >   dplyr::mutate(
> >     shape = factor(
> >       shape,
> >       levels = set_names
> >     )
> >   )
> > square_edges <- tibble::tribble(
> >   ~edge, ~side, ~first, ~second,
> >   "in the set", "a", 1, 0,
> >   "in the set", "a", 1, 1,
> >   "in the set", "a", 0, 1,
> >   "not in the set", "b", 0, 1,
> >   "not in the set", "b", 0, 0,
> >   "not in the set", "b", 1, 0
> > ) |>
> >   dplyr::mutate(shape = "neither")
> > edges <- discs |>
> >   dplyr::mutate(
> >     side = "a",
> >     edge = dplyr::if_else(
> >       condition = shape == "open disc",
> >       true = "not in the set",
> >       false = "in the set"
> >     )
> >   ) |>
> >   dplyr::bind_rows(square_edges) |>
> >   dplyr::mutate(
> >     shape = factor(
> >       shape,
> >       levels = set_names
> >     )
> >   )
> > marked <- tibble::tribble(
> >   ~kind, ~at_first, ~at_second,
> >   "interior point", -0.3, 0,
> >   "boundary point", 1, 0
> > ) |>
> >   dplyr::mutate(
> >     shape = factor(
> >       "closed disc",
> >       levels = set_names
> >     )
> >   )
> > small_balls <- marked |>
> >   tidyr::expand_grid(circle) |>
> >   dplyr::mutate(
> >     first = at_first + 0.3 * first,
> >     second = at_second + 0.3 * second
> >   )
> > kind_colours <- c("#D55E00", "#0072B2")
> > areas |>
> >   labelled::set_variable_labels(
> >     first = "first coordinate",
> >     second = "second coordinate"
> >   ) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_polygon(fill = "grey80") +
> >   ggplot2::geom_path(
> >     data = edges,
> >     mapping = ggplot2::aes(
> >       linetype = edge,
> >       group = side
> >     ),
> >     linewidth = 0.8
> >   ) +
> >   ggplot2::geom_path(
> >     data = small_balls,
> >     mapping = ggplot2::aes(colour = kind)
> >   ) +
> >   ggplot2::geom_point(
> >     data = marked,
> >     mapping = ggplot2::aes(
> >       x = at_first,
> >       y = at_second,
> >       colour = kind
> >     ),
> >     size = 2
> >   ) +
> >   ggplot2::facet_wrap("shape") +
> >   ggplot2::coord_equal() +
> >   ggplot2::scale_colour_manual(
> >     name = NULL,
> >     values = kind_colours
> >   ) +
> >   ggplot2::scale_linetype_discrete(name = NULL) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > angles = np.linspace(0, 2 * np.pi, 121)
> > across = np.cos(angles)
> > up = np.sin(angles)
> > marked = [
> >     ("interior point", -0.3, "#0072B2"),
> >     ("boundary point", 1, "#D55E00"),
> > ]
> > fig, axes = plt.subplots(
> >     1, 3, figsize=(7, 3.5), sharex=True, sharey=True,
> >     layout="constrained")
> > open_ax, closed_ax, neither_ax = axes
> > open_ax.set_title("open disc")
> > closed_ax.set_title("closed disc")
> > neither_ax.set_title("neither")
> > for ax in (open_ax, closed_ax):
> >     ax.fill(across, up, color="0.8")
> > neither_ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color="0.8")
> > open_ax.plot(across, up, color="black", linestyle="--")
> > closed_ax.plot(across, up, color="black", label="edge in the set")
> > neither_ax.plot([1, 1, 0], [0, 1, 1], color="black")
> > neither_ax.plot(
> >     [0, 0, 1], [1, 0, 0],
> >     color="black", linestyle="--", label="edge not in the set")
> > for name, centre, colour in marked:
> >     closed_ax.plot(
> >         centre + 0.3 * across, 0.3 * up, color=colour, linewidth=1)
> >     closed_ax.plot(
> >         centre, 0, color=colour, marker="o", linestyle="none", label=name)
> > for ax in axes:
> >     ax.set_aspect("equal")
> > closed_ax.set_xlabel("first coordinate")
> > open_ax.set_ylabel("second coordinate")
> > fig.legend(loc="outside lower center", ncols=2);
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Three shaded sets in the plane. The open disc has a dashed edge, the closed disc has a solid edge, and the square has solid right and top edges and dashed left and bottom edges. In the closed disc, a small circle around a point near the centre stays inside the disc, and a small circle around a point on the edge lies partly outside.](optimization-existence_files/figure-html/open-closed-r-1.png)](optimization-existence_files/figure-html/open-closed-r-1.png "Figure 1: An open disc, a closed disc, and a square that is neither. A solid edge is in the set, and a dashed edge is not. In the closed disc, a small ball around the interior point stays inside, and every ball around the boundary point goes outside.")
> >
> > ## Python
> >
> > [![Three shaded sets in the plane. The open disc has a dashed edge, the closed disc has a solid edge, and the square has solid right and top edges and dashed left and bottom edges. In the closed disc, a small circle around a point near the centre stays inside the disc, and a small circle around a point on the edge lies partly outside.](optimization-existence_files/figure-html/open-closed-python-1.png)](optimization-existence_files/figure-html/open-closed-python-1.png "Figure 1: An open disc, a closed disc, and a square that is neither. A solid edge is in the set, and a dashed edge is not. In the closed disc, a small ball around the interior point stays inside, and every ball around the boundary point goes outside.")
> >
> > Figure 1: An [open](#def-open-set) disc, a [closed](#def-closed-set) disc, and a square that is neither. A solid edge is in the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set), and a dashed edge is not. In the closed disc, a small [ball](vector-calculus-hessian.llms.md#def-ball) around the [interior point](#def-interior-point) stays inside, and every ball around the [boundary point](#def-boundary-point) goes outside.

> **NOTE:**
>
> **Theorem 1 (Continuity makes the set where f is at most c closed)** Let the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : \mathbb{R}^p \to \mathbb{R}$ be [continuous at](vector-calculus-hessian.llms.md#def-continuous-several) every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space), and let $c$ be a number. Then this [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) is [closed](#def-closed-set):
>
> $$\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p : f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \le c\right\}\mathclose{} \tag{3}$$

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ be a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) outside the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set). Then $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) > c$. Take $\varepsilon= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - c$ in [the definition of continuity](vector-calculus-hessian.llms.md#def-continuous-several). It gives a [ball](vector-calculus-hessian.llms.md#def-ball) ${B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ whose points $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ all satisfy
>
> $$\begin{aligned}
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) &> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - \varepsilon
> \\
> &= c.
> \end{aligned}
> \tag{4}$$
>
> So this ball holds no point of the set, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is not a [boundary point](#def-boundary-point) of it. Every boundary point is therefore in the set.

> **NOTE:**
>
> **Example 2 (A disc and a half-space)**  
>
> Both [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) below are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^2$:
>
> - $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{}$ and $c = 1$ give the disc $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} \le 1\right\}\mathclose{}$.
> - $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = -x_1$ and $c = 0$ give the [half-space](https://morrison-lab.github.io/lads/linear-algebra-affine-subspaces.html#def-closed-half-space) $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : x_1 \ge 0\right\}\mathclose{}$.
>
> So both [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) are [closed](#def-closed-set).

# 2 The extreme value theorem

> **NOTE:**
>
> **Theorem 2 (Extreme value theorem: a continuous function on a closed and bounded set has a minimum)** Let $K$ be a [closed](#def-closed-set) and [bounded set](#def-bounded-set) of [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of $\mathbb{R}^p$ that is not [empty](https://morrison-lab.github.io/mcs/chapters/sets.html#def-empty-set). Let the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : \mathbb{R}^p \to \mathbb{R}$ be [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $K$. Then $f$ has a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ over $K$:
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \text{ for every } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in K \tag{5}$$
>
> The same result for $-f$ gives a [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) [\[10\]](#ref-wikipedia_extreme_value_theorem), [\[11\]](#ref-wiktionary_extreme_value_theorem).

> **NOTE:**
>
> *Proof*. Say that a part $A$ of $K$ *reaches as low as* a part $B$ if for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in B$ there is a $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\in A$ with $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$.
>
> **Halving.** Split a part of $K$ into two pieces. At least one piece reaches as low as the other. Otherwise, each piece would hold a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) whose value is below every value on the other piece. Each of those two values would then be below the other. No pair of numbers has that property. The piece that reaches as low as the other also reaches as low as the whole part.
>
> **Shrinking boxes.** Since $K$ is [bounded](#def-bounded-set), a box holds it. Cut the box in half at the middle of its longest side, and keep a half whose piece of $K$ reaches as low as the other piece. Then cut the kept half in the same way, and so on. Each piece reaches as low as the piece before it. So every kept box holds a piece that reaches as low as $K$, so no piece is [empty](https://morrison-lab.github.io/mcs/chapters/sets.html#def-empty-set).
>
> **The point they shrink to.** Look at one [coordinate](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-coordinates). The left ends of the boxes never decrease, and no left end is above any right end. By [the completeness of the real numbers](https://morrison-lab.github.io/mds/algebra-convexity.html#thm-completeness), the left ends have a [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum). It lies between the two ends of every box. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ be the point with these suprema as its coordinates. It is in every box. The sides of the boxes shrink to $0$, so every [ball](vector-calculus-hessian.llms.md#def-ball) around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ contains one of the boxes.
>
> **The point is in** $K$. Every ball around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ contains a box, and so a point of $K$. If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ were outside $K$, it would be a [boundary point](#def-boundary-point) of $K$. A [closed set](#def-closed-set) holds its boundary points. So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is in $K$.
>
> **The point is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer).** Suppose that some $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in K$ had $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) < f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)$. Since $f$ is [continuous at](vector-calculus-hessian.llms.md#def-continuous-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$, some ball around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ would hold no $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\in K$ with $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$. That ball contains a box, and the piece of $K$ in the box reaches as low as $K$. So some $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\in K$ in the ball has $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$, a [contradiction](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html#def-contradiction).

> **NOTE:**
>
> **Example 3 (A product on a disc)** Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1 x_2$ on the disc $K = \mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} \le 1\right\}\mathclose{}$. The disc is [closed](#def-closed-set) and [bounded](#def-bounded-set), and $f$ is [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) it. So [a global minimizer exists](#thm-extreme-value). We can then find it by ruling out the other [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space):
>
> - A [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) at an [interior point](#def-interior-point) of $K$ would be [a stationary point](optimization-optimality.llms.md#thm-first-order-condition). The [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) ${(x_2, x_1)}^{\top}$ is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ only at the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector). The value there is $0$, and the value at $(0.6, -0.6)$ is $-0.36$.
> - So a minimizer is a [boundary point](#def-boundary-point), with $x_1^2 + x_2^2 = 1$. For such a point, $(x_1 + x_2)^2 = 1 + 2 x_1 x_2$. A square is never negative. So $x_1 x_2$ is at least $-1/2$.
>
> The value is $-1/2$ when $x_1 = -x_2$. Two points of the boundary [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) satisfy this equation:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* = \pm \frac{1}{\sqrt{2}} (1, -1) \tag{6}$$
>
> [Figure 2](#fig-product-boundary) shows the values of $f$ on the boundary.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > degrees_pb <- seq(
> >   from = 0,
> >   to = 360,
> >   by = 3
> > )
> > around <- tibble::tibble(degrees = degrees_pb) |>
> >   dplyr::mutate(
> >     radians = degrees * pi / 180,
> >     height = cos(radians) * sin(radians)
> >   ) |>
> >   labelled::set_variable_labels(
> >     degrees = "angle of the point on the circle (degrees)",
> >     height = "value of the function"
> >   )
> > minimizer_degrees <- c(135, 315)
> > lowest_pb <- around |>
> >   dplyr::filter(degrees %in% minimizer_degrees)
> > around |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = degrees,
> >     y = height
> >   ) +
> >   ggplot2::geom_line(
> >     colour = "#0072B2",
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_point(
> >     data = lowest_pb,
> >     colour = "#D55E00",
> >     size = 3
> >   )
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > degrees_pb = np.arange(0, 361, 3)
> > radians_pb = np.radians(degrees_pb)
> > height_pb = np.cos(radians_pb) * np.sin(radians_pb)
> > lowest_pb = np.isin(degrees_pb, [135, 315])
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > ax.plot(degrees_pb, height_pb, color="#0072B2", linewidth=2)
> > ax.plot(
> >     degrees_pb[lowest_pb], height_pb[lowest_pb],
> >     color="#D55E00", marker="o", markersize=8, linestyle="none")
> > ax.set_xlabel("angle of the point on the circle (degrees)")
> > ax.set_ylabel("value of the function");
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A wave over angles from 0 to 360 degrees. It starts at zero, rises to 0.5, and falls to -0.5, twice. Dots mark the two lowest points, at 135 and 315 degrees.](optimization-existence_files/figure-html/product-boundary-r-3.png)](optimization-existence_files/figure-html/product-boundary-r-3.png "Figure 2: The function f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1 x_2 on the circle of radius 1 around the origin. The dots mark its two global minimizers over the disc.")
> >
> > ## Python
> >
> > [![A wave over angles from 0 to 360 degrees. It starts at zero, rises to 0.5, and falls to -0.5, twice. Dots mark the two lowest points, at 135 and 315 degrees.](optimization-existence_files/figure-html/product-boundary-python-1.png)](optimization-existence_files/figure-html/product-boundary-python-1.png "Figure 2: The function f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1 x_2 on the circle of radius 1 around the origin. The dots mark its two global minimizers over the disc.")
> >
> > Figure 2: The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1 x_2$ on the [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) of radius $1$ around the origin. The dots mark its two [global minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) over the disc.

> **NOTE:**
>
> **Example 4 (Each condition is needed)** [Figure 3](#fig-no-minimum) shows three [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) without a [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum). Each breaks one condition of [Theorem 2](#thm-extreme-value):
>
> - **The set is not [closed](#def-closed-set).** On $(0, 1]$, $f(x) = x$ takes values as near $0$ as we like, and never $0$.
> - **The set is not [bounded](#def-bounded-set).** On $[0, \infty)$, $f(x) = {\operatorname{exp}\mathopen{}\left\{-x\right\}\mathclose{}}$ falls toward $0$ and never reaches it.
> - **The function is not [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) the set.** On $[0, 1]$, let $f(x) = x$ for $x > 0$ and $f(0) = 1$. The values again come near $0$ and never reach it.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > broken <- c("not closed", "not bounded", "not continuous")
> > inputs <- seq(
> >   from = 0,
> >   to = 1,
> >   length.out = 101
> > )
> > curves <- tidyr::expand_grid(
> >   condition = broken,
> >   share = inputs
> > ) |>
> >   dplyr::mutate(
> >     input = dplyr::if_else(
> >       condition = condition == "not bounded",
> >       true = 5 * share,
> >       false = share
> >     ),
> >     height = dplyr::if_else(
> >       condition = condition == "not bounded",
> >       true = exp(-input),
> >       false = input
> >     ),
> >     condition = factor(
> >       condition,
> >       levels = broken
> >     )
> >   ) |>
> >   labelled::set_variable_labels(
> >     input = "input",
> >     height = "value of the function"
> >   )
> > ends <- tibble::tribble(
> >   ~condition, ~input, ~height, ~fill,
> >   "not closed", 0, 0, "white",
> >   "not continuous", 0, 0, "white",
> >   "not continuous", 0, 1, "#0072B2"
> > ) |>
> >   dplyr::mutate(
> >     condition = factor(
> >       condition,
> >       levels = broken
> >     )
> >   )
> > curves |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = input,
> >     y = height
> >   ) +
> >   ggplot2::geom_line(
> >     colour = "#0072B2",
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_point(
> >     data = ends,
> >     mapping = ggplot2::aes(fill = fill),
> >     colour = "#0072B2",
> >     shape = 21,
> >     size = 3
> >   ) +
> >   ggplot2::scale_fill_identity() +
> >   ggplot2::facet_wrap(
> >     "condition",
> >     scales = "free_x"
> >   )
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > short = np.linspace(0, 1, 101)
> > long = np.linspace(0, 5, 101)
> > decay = np.exp(-long)
> > fig, axes = plt.subplots(
> >     1, 3, figsize=(7, 3), sharey=True, layout="constrained")
> > open_ax, long_ax, jump_ax = axes
> > open_ax.plot(short, short, color="#0072B2", linewidth=2)
> > long_ax.plot(long, decay, color="#0072B2", linewidth=2)
> > jump_ax.plot(short, short, color="#0072B2", linewidth=2)
> > for ax in (open_ax, jump_ax):
> >     ax.plot(
> >         0, 0, marker="o", markersize=8, linestyle="none",
> >         color="#0072B2", markerfacecolor="white")
> > jump_ax.plot(
> >     0, 1, marker="o", markersize=8, linestyle="none", color="#0072B2")
> > open_ax.set_title("not closed")
> > long_ax.set_title("not bounded")
> > jump_ax.set_title("not continuous");
> > fig.supxlabel("input")
> > fig.supylabel("value of the function")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Three curves. Left, a line rises from an open circle at the origin. Middle, a curve falls toward zero from height 1 without reaching it. Right, a line rises from an open circle at the origin, and a filled point sits at height 1 above it.](optimization-existence_files/figure-html/no-minimum-r-3.png)](optimization-existence_files/figure-html/no-minimum-r-3.png "Figure 3: Three functions whose values come near 0 and never reach it. A hollow dot marks a point that is not on the graph. Left: the set (0, 1] is not closed. Middle: the set [0, \infty) is not bounded, and only part of it is drawn. Right: the function jumps at 0.")
> >
> > ## Python
> >
> > [![Three curves. Left, a line rises from an open circle at the origin. Middle, a curve falls toward zero from height 1 without reaching it. Right, a line rises from an open circle at the origin, and a filled point sits at height 1 above it.](optimization-existence_files/figure-html/no-minimum-python-1.png)](optimization-existence_files/figure-html/no-minimum-python-1.png "Figure 3: Three functions whose values come near 0 and never reach it. A hollow dot marks a point that is not on the graph. Left: the set (0, 1] is not closed. Middle: the set [0, \infty) is not bounded, and only part of it is drawn. Right: the function jumps at 0.")
> >
> > Figure 3: Three [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) whose values come near $0$ and never reach it. A hollow dot marks a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) that is not on the [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph). Left: the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $(0, 1]$ is not [closed](#def-closed-set). Middle: the set $[0, \infty)$ is not [bounded](#def-bounded-set), and only part of it is drawn. Right: the function jumps at $0$.

# 3 Minima over the whole space

> **NOTE:**
>
> **Definition 6 (Coercive function)** A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : \mathbb{R}^p \to \mathbb{R}$ is **coercive** if for every number $c$ there is a radius $r > 0$ such that $f$ is above $c$ outside the [ball](vector-calculus-hessian.llms.md#def-ball) ${B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}$ [\[12\]](#ref-wikipedia_coercive_function):
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) > c \text{ for every } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p \text{ with } \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} \ge r \tag{7}$$

> **NOTE:**
>
> **Example 5 (A squared norm grows in every direction)**  
>
> The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{}}^2$ is [coercive](#def-coercive). For a number $c > 0$, take any $r > \sqrt{c}$. Then $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) > c$ whenever $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} \ge r$.
>
> On $\mathbb{R}^2$, the function $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2$ is not coercive. It is $0$ at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= (0, x_2)$, however large $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{}$ is.

> **NOTE:**
>
> **Theorem 3 (A continuous and coercive function has a minimum)** Let the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : \mathbb{R}^p \to \mathbb{R}$ be [coercive](#def-coercive) and [continuous at](vector-calculus-hessian.llms.md#def-continuous-several) every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space). Then $f$ has a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ over $\mathbb{R}^p$:
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \text{ for every } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p \tag{8}$$

> **NOTE:**
>
> *Proof*. Let $c = f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}})$, and let $K = \mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p : f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \le c\right\}\mathclose{}$.
>
> - $K$ holds the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector).
> - $K$ is [closed](#def-closed-set), because [f is continuous](#thm-sublevel-closed).
> - $K$ is [bounded](#def-bounded-set). Since $f$ is [coercive](#def-coercive), there is a radius $r$ with $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) > c$ for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ outside ${B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}$. So $K$ lies in that [ball](vector-calculus-hessian.llms.md#def-ball).
>
> So $f$ has a global minimizer $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ over $K$. For a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ outside $K$:
>
> $$\begin{aligned}
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) &\le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}})
> && (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\in K)
> \\
> &= c
> && \text{(definition of } c \text{)}
> \\
> &< f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> && (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\notin K)
> \end{aligned}
> \tag{9}$$
>
> So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is a global minimizer over all of $\mathbb{R}^p$.

> **NOTE:**
>
> **Example 6 (A penalty that creates a minimum)** Let $f(w) = {\operatorname{log}\mathopen{}\left\{1 + {\operatorname{exp}\mathopen{}\left\{-w\right\}\mathclose{}}\right\}\mathclose{}}$. Its values are above $0$ and fall toward $0$ as $w$ grows. So $f$ has no [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum). It is not [coercive](#def-coercive).
>
> Now add a penalty on large inputs:
>
> $$g(w) = {\operatorname{log}\mathopen{}\left\{1 + {\operatorname{exp}\mathopen{}\left\{-w\right\}\mathclose{}}\right\}\mathclose{}} + 0.1 w^2 \tag{10}$$
>
> The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is positive. So $g(w) > 0.1 w^2$. For any number $c > 0$, $g(w) > c$ whenever $\mathopen{}\left|w\right|\mathclose{} \ge \sqrt{10 c}$. So $g$ is coercive, and [it has a minimum](#thm-coercive-minimum). [Figure 4](#fig-coercive) shows both [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > inputs_co <- seq(
> >   from = -3,
> >   to = 8,
> >   length.out = 221
> > )
> > curves_co <- tibble::tibble(input = inputs_co) |>
> >   dplyr::mutate(
> >     `without penalty` = log1p(exp(-input)),
> >     `with penalty` = `without penalty` + 0.1 * input^2
> >   ) |>
> >   tidyr::pivot_longer(
> >     cols = !input,
> >     names_to = "version",
> >     values_to = "height"
> >   ) |>
> >   labelled::set_variable_labels(
> >     input = "input",
> >     height = "value of the function"
> >   )
> > lowest_co <- curves_co |>
> >   dplyr::filter(version == "with penalty") |>
> >   dplyr::slice_min(height)
> > colours_co <- c("#D55E00", "#0072B2")
> > curves_co |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = input,
> >     y = height,
> >     colour = version
> >   ) +
> >   ggplot2::geom_line(
> >     mapping = ggplot2::aes(linetype = version),
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_point(
> >     data = lowest_co,
> >     size = 3,
> >     show.legend = FALSE
> >   ) +
> >   ggplot2::scale_colour_manual(
> >     name = NULL,
> >     values = colours_co
> >   ) +
> >   ggplot2::scale_linetype_discrete(name = NULL) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > inputs_co = np.linspace(-3, 8, 221)
> > decay_co = np.exp(-inputs_co)
> > plain_co = np.log1p(decay_co)
> > penalized_co = plain_co + 0.1 * inputs_co**2
> > lowest_co = penalized_co.argmin()
> > fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
> > ax.plot(
> >     inputs_co, penalized_co,
> >     color="#D55E00", linewidth=2, label="with penalty")
> > ax.plot(
> >     inputs_co, plain_co, color="#0072B2", linestyle="--",
> >     linewidth=2, label="without penalty")
> > ax.plot(
> >     inputs_co[lowest_co], penalized_co[lowest_co],
> >     color="#D55E00", marker="o", markersize=8)
> > ax.set_xlabel("input")
> > ax.set_ylabel("value of the function")
> > fig.legend(loc="outside lower center", ncols=2);
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Two curves over inputs from -3 to 8. The dashed one falls toward zero and never turns up. The solid one, with the penalty, falls, reaches its lowest point between 1 and 2, and then rises.](optimization-existence_files/figure-html/coercive-r-3.png)](optimization-existence_files/figure-html/coercive-r-3.png "Figure 4: The function {\operatorname{log}\mathopen{}\left\{1 + {\operatorname{exp}\mathopen{}\left\{-w\right\}\mathclose{}}\right\}\mathclose{}} falls forever, and adding 0.1 w^2 makes it coercive. The dot marks the minimum of the sum.")
> >
> > ## Python
> >
> > [![Two curves over inputs from -3 to 8. The dashed one falls toward zero and never turns up. The solid one, with the penalty, falls, reaches its lowest point between 1 and 2, and then rises.](optimization-existence_files/figure-html/coercive-python-1.png)](optimization-existence_files/figure-html/coercive-python-1.png "Figure 4: The function {\operatorname{log}\mathopen{}\left\{1 + {\operatorname{exp}\mathopen{}\left\{-w\right\}\mathclose{}}\right\}\mathclose{}} falls forever, and adding 0.1 w^2 makes it coercive. The dot marks the minimum of the sum.")
> >
> > Figure 4: The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) ${\operatorname{log}\mathopen{}\left\{1 + {\operatorname{exp}\mathopen{}\left\{-w\right\}\mathclose{}}\right\}\mathclose{}}$ falls forever, and adding $0.1 w^2$ makes it [coercive](#def-coercive). The dot marks the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) of the sum.

# Definitions on this page

- [Definition 1 (Interior point)](#def-interior-point)
- [Definition 2 (Boundary point)](#def-boundary-point)
- [Definition 3 (Open set)](#def-open-set)
- [Definition 4 (Closed set)](#def-closed-set)
- [Definition 5 (Bounded set)](#def-bounded-set)
- [Definition 6 (Coercive function)](#def-coercive)

Back to top

## References

\[1\]

Wikipedia contributors, “Interior (topology) — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Interior_(topology)>

\[2\]

Wiktionary contributors, “Interior point — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/interior_point>

\[3\]

Wikipedia contributors, “Boundary (topology) — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Boundary_(topology)>

\[4\]

Wikipedia contributors, “Open set — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Open_set>

\[5\]

Wiktionary contributors, “Open set — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/open_set>

\[6\]

Wikipedia contributors, “Closed set — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Closed_set>

\[7\]

Wiktionary contributors, “Closed set — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/closed_set>

\[8\]

Wikipedia contributors, “Bounded set — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Bounded_set>

\[9\]

Wiktionary contributors, “Bounded — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/bounded>

\[10\]

Wikipedia contributors, “Extreme value theorem — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Extreme_value_theorem>

\[11\]

Wiktionary contributors, “Extreme value theorem — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/extreme_value_theorem>

\[12\]

Wikipedia contributors, “Coercive function — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Coercive_function>
