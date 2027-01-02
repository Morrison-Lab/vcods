# Contraction Mappings

Code

Published

Last modified: 2027-01-01 18:36:45 (PST)

# 1 Functions that shrink every distance

> **NOTE:**
>
> **Definition 1 (Contraction mapping)** Let $g : \mathbb{R}^p \to \mathbb{R}^p$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), and let $\rho$ be a number with $0 \le \rho$ and $\rho< 1$. If $g$ multiplies every distance between two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) by at most $\rho$, then $g$ is a **contraction mapping** with factor $\rho$ [\[1\]](#ref-wikipedia_contraction_mapping):
>
> $$\mathopen{}\left\lVert g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right\rVert\mathclose{} \le \rho\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}
> \quad \text{for every } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (The temperatures of two rooms that share a wall)** Each hour, a room keeps half of its temperature and takes three tenths of the other room’s temperature. Heating and the air outside add $2$ degrees to the first room and $5$ to the second:
>
> $$g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}
> \tag{2}$$
>
> The [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) holds the two fractions, and the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) holds the added degrees:
>
> $$\mathbf{A} = \begin{bmatrix} 0.5 & 0.3 \\ 0.3 & 0.5 \end{bmatrix},
> \quad
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} = \begin{bmatrix} 2 \\ 5 \end{bmatrix}
> \tag{3}$$
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ be the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) of two states. One hour later the difference is $\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$. Its squared length is
>
> $${\mathopen{}\left\lVert\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\right\rVert\mathclose{}}^2 = 0.34\,(z_1^2 + z_2^2) + 0.6\,z_1 z_2.
> \tag{4}$$
>
> Since $2 z_1 z_2 \le z_1^2 + z_2^2$, the last [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) is at most $0.3\,(z_1^2 + z_2^2)$:
>
> $${\mathopen{}\left\lVert\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\right\rVert\mathclose{}}^2 \le 0.64 {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\right\rVert\mathclose{}}^2
> \tag{5}$$
>
> So $g$ is a [contraction mapping](#def-contraction-mapping) with factor $\sqrt{0.64} = 0.8$. [Figure 1](#fig-contraction-rooms) shows a [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) of states after one, two, and three hours.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > angles <- seq(
> >   from = 0,
> >   to = 2 * pi,
> >   length.out = 121
> > )
> > start_states <- tibble::tibble(
> >   first = 14 + 8 * cos(angles),
> >   second = 18 + 8 * sin(angles)
> > )
> > state_rows <- purrr::accumulate(
> >   .x = 1:3,
> >   .f = \(states, hour) {
> >     dplyr::mutate(
> >       states,
> >       past_first = first,
> >       first = 0.5 * first + 0.3 * second + 2,
> >       second = 0.3 * past_first + 0.5 * second + 5
> >     )
> >   },
> >   .init = start_states,
> >   .simplify = FALSE
> > ) |>
> >   purrr::list_rbind(names_to = "step") |>
> >   dplyr::mutate(hour = factor(step - 1)) |>
> >   labelled::set_variable_labels(
> >     first = "First room, degrees",
> >     second = "Second room, degrees",
> >     hour = "Hours"
> >   )
> > balance <- tibble::tibble(
> >   first = 15.625,
> >   second = 19.375
> > )
> > hour_colours <- c("#009E73", "#CC3377", "#0072B2", "black")
> > state_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_path(
> >     mapping = ggplot2::aes(
> >       colour = hour,
> >       linetype = hour
> >     )
> >   ) +
> >   ggplot2::geom_point(data = balance) +
> >   ggplot2::scale_colour_manual(values = hour_colours) +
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
> > mixing = np.array([[0.5, 0.3], [0.3, 0.5]])
> > added_heat = np.array([[2], [5]])
> > angles = np.linspace(0, 2 * np.pi, 121)
> > first_room = 14 + 8 * np.cos(angles)
> > second_room = 18 + 8 * np.sin(angles)
> > states = np.array([first_room, second_room])
> > hour_styles = [
> >     ("-", "#009E73"),
> >     (":", "#CC3377"),
> >     ("--", "#0072B2"),
> >     ("-.", "black"),
> > ]
> >
> > fig, ax = plt.subplots(figsize=(5.5, 5), layout="constrained")
> > for hour, (line_style, colour) in enumerate(hour_styles):
> >     ax.plot(
> >         states[0],
> >         states[1],
> >         linestyle=line_style,
> >         color=colour,
> >         label=hour,
> >     )
> >     states = mixing @ states + added_heat
> > ax.plot(15.625, 19.375, "ko")
> > ax.set_xlabel("First room, degrees")
> > ax.set_ylabel("Second room, degrees")
> > ax.set_aspect("equal")
> > fig.legend(loc="outside lower center", ncols=4, title="Hours")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A circle of starting states and the three ellipses that it becomes after 1, 2 and 3 hours. Each ellipse lies inside the one before. They become narrow along the line of equal temperatures and close in on a dot near 15.6 and 19.4 degrees.](contraction-mappings_files/figure-html/contraction-rooms-r-1.png)](contraction-mappings_files/figure-html/contraction-rooms-r-1.png "Figure 1: A circle of starting temperatures, and where the states on it are after each of three hours. The dot is the fixed point.")
> >
> > ## Python
> >
> > [![A circle of starting states and the three ellipses that it becomes after 1, 2 and 3 hours. Each ellipse lies inside the one before. They become narrow along the line of equal temperatures and close in on a dot near 15.6 and 19.4 degrees.](contraction-mappings_files/figure-html/contraction-rooms-python-1.png)](contraction-mappings_files/figure-html/contraction-rooms-python-1.png "Figure 1: A circle of starting temperatures, and where the states on it are after each of three hours. The dot is the fixed point.")
> >
> > Figure 1: A [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) of starting temperatures, and where the states on it are after each of three hours. The dot is the [fixed point](discrete-dynamical-systems.llms.md#def-fixed-point).

# 2 Exactly one fixed point

> **NOTE:**
>
> **Theorem 1 (A contraction mapping has exactly one fixed point, and every orbit converges to it)** Let $g : \mathbb{R}^p \to \mathbb{R}^p$ be a [contraction mapping](#def-contraction-mapping) with factor $\rho$. Then $g$ has exactly one [fixed point](discrete-dynamical-systems.llms.md#def-fixed-point) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$. Every [orbit](discrete-dynamical-systems.llms.md#def-orbit) [converges](optimization-newton.llms.md#def-vector-sequence-limit) to it, and the distance to it is multiplied by at most $\rho$ at every step [\[2\]](#ref-wikipedia_banach_fixed_point):
>
> $$\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right\rVert\mathclose{} \le \rho^{k} \mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right\rVert\mathclose{}
> \tag{6}$$

> **NOTE:**
>
> *Proof*. **At most one [fixed point](discrete-dynamical-systems.llms.md#def-fixed-point).** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}^*$ both be fixed points. Applying $g$ leaves both where they are. So [Equation 1](#eq-contraction-mapping) says that
>
> $$\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}^*\right\rVert\mathclose{} \le \rho\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}^*\right\rVert\mathclose{}.
> \tag{7}$$
>
> Since $\rho< 1$, this distance is $0$.
>
> **At least one fixed point.** Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathopen{}\left\lVert g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{}$, the distance that one step covers.
>
> - $f$ is [continuous](vector-calculus-hessian.llms.md#def-continuous-several). By the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-triangle-inequality), $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ and $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$ differ by at most $\mathopen{}\left\lVert g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right\rVert\mathclose{} + \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}$. This sum is at most $(1 + \rho) \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}$.
> - $f$ is [coercive](optimization-existence.llms.md#def-coercive). By the same inequality, $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is at least $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} - \mathopen{}\left\lVert g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}$. Also, $\mathopen{}\left\lVert g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}$ is at most $\mathopen{}\left\lVert g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}})\right\rVert\mathclose{} + \rho\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{}$. So $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is at least $(1 - \rho) \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{} - \mathopen{}\left\lVert g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}})\right\rVert\mathclose{}$, which grows [without bound](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-diverges-to-infinity) as $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{}$ grows.
>
> So $f$ has a global minimizer $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$. The step that starts at $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)$ covers at most $\rho$ times the distance of the step that starts at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$:
>
> $$f\mathopen{}\left(g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)\right)\mathclose{} \le \rho f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)
> \tag{8}$$
>
> But no step is shorter than the one that starts at the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer). So $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)$ is at most $\rho$ times itself. Since $\rho< 1$, this distance is $0$. So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is a fixed point.
>
> **Every [orbit](discrete-dynamical-systems.llms.md#def-orbit) [converges](optimization-newton.llms.md#def-vector-sequence-limit).** Applying $g$ leaves $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ where it is. So [Equation 1](#eq-contraction-mapping) says that each step multiplies the distance to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ by at most $\rho$. By [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), $k$ steps multiply it by at most $\rho^{k}$. These [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) go to zero.

> **NOTE:**
>
> **Example 2 (The temperatures at which two rooms settle)** The two rooms of [Example 1](#exm-contraction-rooms) have one [fixed point](discrete-dynamical-systems.llms.md#def-fixed-point), which solves $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* = \begin{bmatrix} 15.625 \\ 19.375 \end{bmatrix}
> \tag{9}$$
>
> [The rooms settle at these temperatures from every start](#thm-contraction-fixed-point). [Figure 2](#fig-contraction-orbits) follows three starts. No distance is above the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $0.8^{k}$ times the distance at the start. Starting from $25$ and $10$ degrees, the rooms settle much faster than the bound says. Their [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ has opposite signs in the two rooms, and most of it evens out in the first hour.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > start_states <- tibble::tribble(
> >   ~start, ~first, ~second,
> >   "10 and 10", 10, 10,
> >   "20 and 30", 20, 30,
> >   "25 and 10", 25, 10
> > )
> > distance_rows <- purrr::accumulate(
> >   .x = 1:10,
> >   .f = \(states, hour) {
> >     dplyr::mutate(
> >       states,
> >       past_first = first,
> >       first = 0.5 * first + 0.3 * second + 2,
> >       second = 0.3 * past_first + 0.5 * second + 5
> >     )
> >   },
> >   .init = start_states,
> >   .simplify = FALSE
> > ) |>
> >   purrr::list_rbind(names_to = "step") |>
> >   dplyr::mutate(
> >     hour = step - 1,
> >     distance = sqrt((first - 15.625)^2 + (second - 19.375)^2),
> >     share = distance / dplyr::first(distance),
> >     bound = 0.8^hour,
> >     .by = start
> >   ) |>
> >   labelled::set_variable_labels(
> >     hour = "Hours",
> >     share = "Distance, as a share of the start",
> >     bound = "Distance, as a share of the start",
> >     start = "Start, degrees"
> >   )
> > start_colours <- c("#009E73", "#CC3377", "#0072B2")
> > distance_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = hour,
> >     y = share,
> >     colour = start,
> >     shape = start
> >   ) +
> >   ggplot2::geom_line(
> >     mapping = ggplot2::aes(y = bound),
> >     colour = "black",
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point() +
> >   ggplot2::scale_colour_manual(values = start_colours) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > mixing = np.array([[0.5, 0.3], [0.3, 0.5]])
> > fixed_point = np.array([15.625, 19.375])
> > start_styles = {
> >     "10 and 10": ([10, 10], "o", "#009E73"),
> >     "20 and 30": ([20, 30], "^", "#CC3377"),
> >     "25 and 10": ([25, 10], "s", "#0072B2"),
> > }
> > hours = np.arange(11)
> >
> > fig, ax = plt.subplots(figsize=(6.5, 4), layout="constrained")
> > ax.plot(hours, 0.8**hours, color="black", linestyle="--")
> > for name, (start, marker, colour) in start_styles.items():
> >     gap = start - fixed_point
> >     gaps = [np.linalg.matrix_power(mixing, t) @ gap for t in hours]
> >     distances = np.linalg.norm(gaps, axis=1)
> >     shares = distances / distances[0]
> >     ax.plot(hours, shares, marker=marker, color=colour, label=name)
> > ax.set_xlabel("Hours")
> > ax.set_ylabel("Distance, as a share of the start")
> > fig.legend(loc="outside lower center", ncols=3, title="Start, degrees")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Four falling curves over hours 0 to 10, all starting at 1. The dashed curve, 0.8 to the power of the hour, is the highest. The starts 10 and 10, and 20 and 30, lie a little below it. The start 25 and 10 falls to 0.2 after one hour and is near 0 after three.](contraction-mappings_files/figure-html/contraction-orbits-r-3.png)](contraction-mappings_files/figure-html/contraction-orbits-r-3.png "Figure 2: The distance from the temperatures of two rooms to the temperatures at which they settle, for three starts. The dashed curve is the largest distance that the factor 0.8 allows.")
> >
> > ## Python
> >
> > [![Four falling curves over hours 0 to 10, all starting at 1. The dashed curve, 0.8 to the power of the hour, is the highest. The starts 10 and 10, and 20 and 30, lie a little below it. The start 25 and 10 falls to 0.2 after one hour and is near 0 after three.](contraction-mappings_files/figure-html/contraction-orbits-python-1.png)](contraction-mappings_files/figure-html/contraction-orbits-python-1.png "Figure 2: The distance from the temperatures of two rooms to the temperatures at which they settle, for three starts. The dashed curve is the largest distance that the factor 0.8 allows.")
> >
> > Figure 2: The distance from the temperatures of two rooms to the temperatures at which they settle, for three starts. The dashed curve is the largest distance that the factor $0.8$ allows.

> **NOTE:**
>
> **Example 3 (A factor of one is not enough)** Two [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) show why the factor of a [contraction mapping](#def-contraction-mapping) has to be less than one:
>
> - **A [translation](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#def-translation):** $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$ with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} \ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ keeps every distance the same. It moves every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space). So it has no [fixed point](discrete-dynamical-systems.llms.md#def-fixed-point).
> - **A quarter turn:** $g(x_1, x_2) = (-x_2, x_1)$ also keeps every distance the same. Its only fixed point is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. The [orbit](discrete-dynamical-systems.llms.md#def-orbit) of $(1, 0)$ goes to $(0, 1)$, $(-1, 0)$, $(0, -1)$, and back to $(1, 0)$. So it does not [converge](optimization-newton.llms.md#def-vector-sequence-limit).

# 3 Error after the last step

> **NOTE:**
>
> **Corollary 1 (The distance left is at most a multiple of the last step)** Let $g$ be a [contraction mapping](#def-contraction-mapping) with factor $\rho$. [Theorem 1](#thm-contraction-fixed-point) gives it exactly one [fixed point](discrete-dynamical-systems.llms.md#def-fixed-point), $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$. The distance from a state to the fixed point is at most $\frac{\rho}{1 - \rho}$ times the length of the step that led there:
>
> $$\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right\rVert\mathclose{}
> \le \frac{\rho}{1 - \rho} \mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k)}} - {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k- 1)}}\right\rVert\mathclose{}
> \tag{10}$$

> **NOTE:**
>
> *Proof*. Let $d$ be the distance from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k)}}$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$, and let $s$ be the length of the last step. Go from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k)}}$ to the next state, and from there to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$. By [Equation 1](#eq-contraction-mapping), the first part is at most $\rho s$, and the second is at most $\rho d$. By the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-triangle-inequality),
>
> $$d \le \rho s + \rho d.
> \tag{11}$$
>
> So $(1 - \rho) d$ is at most $\rho s$. Dividing by $1 - \rho$ gives the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).

> **NOTE:**
>
> **Example 4 (Two rooms that are close to settling)** For the rooms of [Example 1](#exm-contraction-rooms), the factor is $0.8$. So [the distance that remains is at most](#cor-contraction-stopping) $\frac{0.8}{0.2} = 4$ times the last [change](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference). Start both rooms at $10$ degrees. The tenth hour changes the state by about $0.285$ degrees. So the state is at most $1.139$ degrees from the [fixed point](discrete-dynamical-systems.llms.md#def-fixed-point). The distance is in fact $1.139$ degrees, to three decimals. The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) needs no knowledge of the fixed point.

# Definitions on this page

- [Definition 1 (Contraction mapping)](#def-contraction-mapping)

# References

\[1\]

Wikipedia contributors, “Contraction mapping — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Contraction_mapping>

\[2\]

Wikipedia contributors, “Banach fixed-point theorem — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Banach_fixed-point_theorem>

Back to top
