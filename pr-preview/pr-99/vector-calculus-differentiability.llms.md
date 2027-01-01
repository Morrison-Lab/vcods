# Differentiability in Several Variables

Code

Published

Last modified: 2027-01-01 13:50:53 (PST)

# 1 Differentiable functions

> **NOTE:**
>
> **Definition 1 (Differentiability at a point in several variables)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have a [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f$ is **differentiable at** $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ if the error of [its linear approximation](vector-calculus-gradients.llms.md#def-linear-approximation-vector) $\hat{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}$ becomes small faster than the step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\in \mathbb{R}^p$ does. That is, for every $\varepsilon> 0$ there is a radius $r > 0$ such that
>
> $$\mathopen{}\left|f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}) - \hat{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}})\right|\mathclose{} \le \varepsilon\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{}
> \tag{1}$$
>
> for every step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\in {B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}$ [\[1\]](#ref-wikipedia_differentiable_function), [\[2\]](#ref-wiktionary_differentiable).

> **NOTE:**
>
> **Example 1 (A quadratic function is differentiable everywhere)** Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2$. Its [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) is $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {(2 x_1, 4 x_2)}^{\top}$. Let $\delta_j$ denote [coordinate](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-coordinates) $j$ of the step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$. The error of [its linear approximation](vector-calculus-gradients.llms.md#def-linear-approximation-vector) is
>
> $$\begin{aligned}
> &\phantom{{}={}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}) - \hat{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}})
> \\
> &= (x_1 + \delta_1)^2 + 2 (x_2 + \delta_2)^2
> \\
> &\quad - \mathopen{}\left(x_1^2 + 2 x_2^2 + 2 x_1 \delta_1 + 4 x_2 \delta_2\right)\mathclose{}
> && \text{(definitions)}
> \\
> &= \delta_1^2 + 2 \delta_2^2
> && \text{(expand)}
> \\
> &\le 2 \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{}^2.
> && \text{(} \delta_1^2 \le 2 \delta_1^2 \text{)}
> \end{aligned}
> \tag{2}$$
>
> For any $\varepsilon> 0$, take $r = \varepsilon/ 2$. For every step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\in {B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}$, the left side of [Equation 1](#eq-differentiable-several) is at most $2 \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{} \le \varepsilon\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{}$. So $f$ is [differentiable at](#def-differentiable-several) every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. [Figure 1](#fig-differentiable-several) shows the case $\varepsilon= 1$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > length_ds <- c(0, 0.75)
> > direction_ds <- c("first axis", "diagonal", "second axis")
> > slope_ds <- c(1, 1.5, 2)
> > slopes_ds <- tibble::tibble(
> >   direction = direction_ds,
> >   slope = slope_ds
> > ) |>
> >   dplyr::mutate(
> >     direction = factor(
> >       direction,
> >       levels = direction_ds
> >     )
> >   )
> > lines_ds <- slopes_ds |>
> >   tidyr::expand_grid(step_length = length_ds) |>
> >   dplyr::mutate(ratio = slope * step_length) |>
> >   labelled::set_variable_labels(
> >     step_length = "length of the step",
> >     ratio = "error divided by length",
> >     direction = "step along the"
> >   )
> > colours_ds <- c("#0072B2", "#009E73", "#D55E00")
> > lines_ds |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = step_length,
> >     y = ratio,
> >     colour = direction,
> >     linetype = direction
> >   ) +
> >   ggplot2::geom_line(linewidth = 1) +
> >   ggplot2::geom_hline(
> >     yintercept = 1,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_vline(
> >     xintercept = 0.5,
> >     linetype = "dotted"
> >   ) +
> >   ggplot2::scale_colour_manual(values = colours_ds) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > length_ds = np.array([0, 0.75])
> > styles_ds = [
> >     ("first axis", 1, "#0072B2", "-"),
> >     ("diagonal", 1.5, "#009E73", "--"),
> >     ("second axis", 2, "#D55E00", "-."),
> > ]
> > fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
> > for name, slope, colour, style in styles_ds:
> >     ax.plot(
> >         length_ds, slope * length_ds,
> >         color=colour, linestyle=style, linewidth=2, label=name)
> > ax.axhline(1, color="black", linestyle="--", linewidth=1)
> > ax.axvline(0.5, color="black", linestyle=":", linewidth=1)
> > ax.set_xlabel("length of the step")
> > ax.set_ylabel("error divided by length")
> > fig.legend(title="step along the", loc="outside lower center", ncols=3);
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Three straight lines that start at the origin and rise with the length of the step: slope 1 for steps along the first axis, 1.5 along the diagonal and 2 along the second axis. A dashed horizontal line at height 1 meets the steepest line at length 0.5.](vector-calculus-differentiability_files/figure-html/differentiable-several-r-1.png)](vector-calculus-differentiability_files/figure-html/differentiable-several-r-1.png "Figure 1: The error of the linear approximation of f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2, divided by the length of the step, for steps along three directions.  For every step shorter than r = 0.5 (dotted line), the result is below \varepsilon= 1 (dashed line).")
> >
> > ## Python
> >
> > [![Three straight lines that start at the origin and rise with the length of the step: slope 1 for steps along the first axis, 1.5 along the diagonal and 2 along the second axis. A dashed horizontal line at height 1 meets the steepest line at length 0.5.](vector-calculus-differentiability_files/figure-html/differentiable-several-python-1.png)](vector-calculus-differentiability_files/figure-html/differentiable-several-python-1.png "Figure 1: The error of the linear approximation of f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2, divided by the length of the step, for steps along three directions.  For every step shorter than r = 0.5 (dotted line), the result is below \varepsilon= 1 (dashed line).")
> >
> > Figure 1: The error of the [linear approximation](vector-calculus-gradients.llms.md#def-linear-approximation-vector) of $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2$, divided by the length of the step, for steps along three [directions](vector-calculus-gradients.llms.md#def-direction). For every step shorter than $r = 0.5$ (dotted line), the result is below $\varepsilon= 1$ (dashed line).

# 2 Partial derivatives are not enough

> **NOTE:**
>
> **Theorem 1 (A function is continuous where it is differentiable)** Let $f : \mathbb{R}^p \to \mathbb{R}$ be [differentiable at](#def-differentiable-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. Then $f$ is [continuous at](vector-calculus-hessian.llms.md#def-continuous-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$: for every positive number $\varepsilon$ there is a positive radius $r$ such that
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}) \in {B_{\varepsilon}\mathopen{}\left(f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right)\mathclose{}}
> \tag{3}$$
>
> for every step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\in {B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Use [Equation 1](#eq-differentiable-several) with $1$ in place of $\varepsilon$. It gives a radius $r_1 > 0$ such that, for every step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\in {B_{r_1}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}$,
>
> $$\begin{aligned}
> &\phantom{{}={}} \mathopen{}\left|f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right|\mathclose{}
> \\
> &\le \mathopen{}\left|f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}) - \hat{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}})\right|\mathclose{} + \mathopen{}\left|\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right|\mathclose{}
> && \text{(split)}
> \\
> &\le \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{} + \mathopen{}\left\lVert\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{}
> && \text{(bound)}
> \\
> &= \mathopen{}\left(1 + \mathopen{}\left\lVert\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}\right)\mathclose{} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{}.
> && \text{(collect)}
> \end{aligned}
> \tag{4}$$
>
> The split is the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-triangle-inequality). The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) on the second term is the [Cauchy-Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz).
>
> Given $\varepsilon> 0$, let $r$ be the smaller of $r_1$ and $\varepsilon/ \mathopen{}\left(1 + \mathopen{}\left\lVert\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}\right)\mathclose{}$. Then the last line is less than $\varepsilon$ for every step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\in {B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 2 (Partial derivatives at a point where the function is not differentiable)** Let $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}) = 0$, and for every other $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2$ let
>
> $$g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \frac{x_1 x_2}{x_1^2 + x_2^2}.
> \tag{5}$$
>
> Both [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ are $0$, because $g$ is $0$ on both axes.
>
> On the diagonal, $g$ has the same value at every other [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space):
>
> $$\begin{aligned}
> g(h, h)
> &= \frac{h^2}{h^2 + h^2}
> && \text{(both coordinates are } h \text{)}
> \\
> &= \frac{1}{2}.
> && \text{(} h \ne 0 \text{)}
> \end{aligned}
> \tag{6}$$
>
> So $g$ stays $1/2$ away from $g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}) = 0$ however short the step is. So $g$ is not [continuous at](vector-calculus-hessian.llms.md#def-continuous-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. [A function is continuous where it is differentiable](#thm-differentiable-continuous), so $g$ is not [differentiable at](#def-differentiable-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. [Figure 2](#fig-partials-not-enough) shows its [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > radius_surf <- c(0.02, 1)
> > angle_surf <- seq(0, 2 * pi, length.out = 121)
> > cosine_surf <- cos(angle_surf)
> > sine_surf <- sin(angle_surf)
> > first_surf <- outer(cosine_surf, radius_surf)
> > second_surf <- outer(sine_surf, radius_surf)
> > # The height depends on the ray alone, so both radii share it.
> > height_ray_surf <- cosine_surf * sine_surf
> > same_surf <- c(1, 1)
> > height_surf <- outer(height_ray_surf, same_surf)
> > rays_surf <- tibble::tribble(
> >   ~ray, ~x1, ~x2, ~x3,
> >   "first axis", -1, 0, 0,
> >   "first axis", 1, 0, 0,
> >   "second axis", 0, -1, 0,
> >   "second axis", 0, 1, 0,
> >   "diagonal", -0.71, -0.71, 0.5,
> >   "diagonal", 0.71, 0.71, 0.5
> > )
> > colours_surf <- c("#D55E00", "#000000", "#000000")
> > stops_surf <- c(0, 1)
> > ends_surf <- c("#CCE0F0", "#0072B2")
> > blue_surf <- list(stops_surf, ends_surf)
> > eye_surf <- list(
> >   x = 2.3,
> >   y = -0.9,
> >   z = 1.4
> > )
> > center_surf <- list(
> >   x = 0,
> >   y = 0,
> >   z = -0.15
> > )
> > camera_surf <- list(
> >   eye = eye_surf,
> >   center = center_surf
> > )
> > xtitle_surf <- list(text = "first coordinate, x1")
> > ytitle_surf <- list(text = "second coordinate, x2")
> > ztitle_surf <- list(text = "function value, g(x)")
> > xaxis_surf <- list(title = xtitle_surf)
> > yaxis_surf <- list(title = ytitle_surf)
> > zaxis_surf <- list(title = ztitle_surf)
> > scene_surf <- list(
> >   aspectmode = "cube",
> >   xaxis = xaxis_surf,
> >   yaxis = yaxis_surf,
> >   zaxis = zaxis_surf,
> >   camera = camera_surf
> > )
> > stroke_surf <- list(width = 7)
> > plotly::plot_ly(colors = colours_surf) |>
> >   plotly::add_surface(
> >     x = first_surf,
> >     y = second_surf,
> >     z = height_surf,
> >     colorscale = blue_surf,
> >     showscale = FALSE,
> >     opacity = 0.8
> >   ) |>
> >   plotly::add_trace(
> >     data = rays_surf,
> >     x = ~x1,
> >     y = ~x2,
> >     z = ~x3,
> >     color = ~ray,
> >     type = "scatter3d",
> >     mode = "lines",
> >     line = stroke_surf
> >   ) |>
> >   plotly::layout(scene = scene_surf)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > radius_surf = np.array([0.02, 1])
> > angle_surf = np.linspace(0, 2 * np.pi, 121)
> > radii_surf, angles_surf = np.meshgrid(radius_surf, angle_surf)
> > first_surf = radii_surf * np.cos(angles_surf)
> > second_surf = radii_surf * np.sin(angles_surf)
> > height_surf = np.cos(angles_surf) * np.sin(angles_surf)
> > fig = plt.figure(figsize=(6, 5))
> > ax = fig.add_subplot(projection="3d")
> > ax.plot_surface(
> >     first_surf, second_surf, height_surf,
> >     color="#0072B2", alpha=0.5, rcount=121, ccount=2)
> > ax.plot([-1, 1], [0, 0], [0, 0], color="black", linewidth=3)
> > ax.plot([0, 0], [-1, 1], [0, 0], color="black", linewidth=3)
> > ax.plot(
> >     [-0.71, 0.71], [-0.71, 0.71], [0.5, 0.5],
> >     color="#D55E00", linewidth=3)
> > ax.view_init(elev=28, azim=-50)
> > ax.set_xlabel("first coordinate, x1")
> > ax.set_ylabel("second coordinate, x2")
> > ax.set_zlabel("function value, g(x)")
> > ax.set_xticks([-1, 0, 1])
> > ax.set_yticks([-1, 0, 1])
> > ax.set_box_aspect(None, zoom=0.85)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Surface plot of x1 x2 / (x1^2 + x2^2) over a disc around the origin. The surface is flat along each ray from the origin, and its height depends on the ray: 0 along both axes, one half along the diagonal and minus one half along the other diagonal. All the heights meet above the origin.](vector-calculus-differentiability_files/figure-html/partials-not-enough-python-1.png)](vector-calculus-differentiability_files/figure-html/partials-not-enough-python-1.png "Figure 2: The graph of the function g in Equation 5. Its height is 0 along both axes (black) and 1/2 along the diagonal (orange). So the heights near the origin do not come close to one number. ")
> >
> > ## Python
> >
> > Figure 2: The [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) of the function $g$ in [Equation 5](#eq-partials-not-enough). Its height is $0$ along both axes (black) and $1/2$ along the diagonal (orange). So the heights near the origin do not come close to one number.

> **NOTE:**
>
> **Theorem 2 (A differentiable function has a directional derivative along every direction)** Let $f : \mathbb{R}^p \to \mathbb{R}$ be [differentiable at](#def-differentiable-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. Then for every [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\in \mathbb{R}^p$, the [directional derivative](vector-calculus-directional-derivatives.llms.md#def-directional-derivative) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ exists, and it is the [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ and the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$:
>
> $$D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> \tag{7}$$

> **NOTE:**
>
> *Proof*. Given a positive number $\varepsilon$, let $r$ be the radius that [Definition 1](#def-differentiable-several) gives for it. The step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}= h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ has length $\mathopen{}\left|h\right|\mathclose{}$. So for every $h \ne 0$ with $\mathopen{}\left|h\right|\mathclose{} < r$,
>
> $$\begin{aligned}
> &\phantom{{}={}} \mathopen{}\left|\frac{f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})}{h} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right|\mathclose{}
> \\
> &= \frac{\mathopen{}\left|f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}) - \hat{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}(h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})\right|\mathclose{}}{\mathopen{}\left|h\right|\mathclose{}}
> && \text{(join)}
> \\
> &\le \frac{\varepsilon\mathopen{}\left|h\right|\mathclose{}}{\mathopen{}\left|h\right|\mathclose{}}
> && \text{(bound)}
> \\
> &= \varepsilon.
> && \text{(} h \ne 0 \text{)}
> \end{aligned}
> \tag{8}$$
>
> The [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) is [Equation 1](#eq-differentiable-several) for the step $h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$. This [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) holds for every positive number $\varepsilon$. So the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) [tends to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ as $h \to 0$.

> **NOTE:**
>
> **Example 3 (A function with partial derivatives and no directional derivative along the diagonal)**  
>
> Take the function $g$ of [Example 2](#exm-partials-not-enough) and the [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= {(1, 1)}^{\top} / \sqrt{2}$. At $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is
>
> $$\frac{g(h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}) - g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}})}{h} = \frac{1/2}{h}
> \tag{9}$$
>
> It grows without [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) as $h \to 0$, so $g$ has no [directional derivative](vector-calculus-directional-derivatives.llms.md#def-directional-derivative) along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. The [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \nabla g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}})$ is $0$. So the formula in [Theorem 2](#thm-differentiable-directional) needs its assumption.

# 3 Continuous partial derivatives are enough

> **NOTE:**
>
> **Theorem 3 (Continuous partial derivatives make a function differentiable)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative) at every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space). Let all $p$ of them be [continuous at](vector-calculus-hessian.llms.md#def-continuous-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. Then $f$ is [differentiable at](#def-differentiable-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$: for every positive number $\varepsilon$ there is a positive radius $r$ such that
>
> $$\mathopen{}\left|f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}) - \hat{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}})\right|\mathclose{} \le \varepsilon\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{}
> \tag{10}$$
>
> for every step $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\in {B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Move from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$ one [coordinate](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-coordinates) at a time. For $j = 0, \ldots, p$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_j$ denote the [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) at which the first $j$ coordinates have moved:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_j \stackrel{\text{def}}{=}{(x_1 + \delta_1, \ldots, x_j + \delta_j, x_{j+1}, \ldots, x_p)}^{\top}
> \tag{11}$$
>
> The path starts at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_0 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and ends at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_p = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$. Only coordinate $j$ [changes](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_{j-1}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_j$. So the mean value theorem [\[3\]](#ref-wikipedia_mean_value_theorem) gives a point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}_j$ on the segment between them with
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_j) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_{j-1}) = \delta_j \, \frac{\partial}{\partial x_j} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}_j)
> \tag{12}$$
>
> Add the $p$ steps, and subtract the [linear approximation](vector-calculus-gradients.llms.md#def-linear-approximation-vector):
>
> $$\begin{aligned}
> &\phantom{{}={}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}) - \hat{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}})
> \\
> &= {\sum_{j=1}^{p} \mathopen{}\left(f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_j) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_{j-1})\right)\mathclose{}} - \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}
> && \text{(add)}
> \\
> &= \sum_{j=1}^{p} \delta_j \mathopen{}\left(\frac{\partial}{\partial x_j} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}_j) - \frac{\partial}{\partial x_j} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right)\mathclose{}
> && \text{(steps)}
> \end{aligned}
> \tag{13}$$
>
> The last line uses [Equation 12](#eq-continuous-partials-one-step) for every step.
>
> Now let $\varepsilon> 0$. The $p$ [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative) are [continuous at](vector-calculus-hessian.llms.md#def-continuous-several) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. So there is a radius $r > 0$ such that, for every $j$ and every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in {B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$,
>
> $$\frac{\partial}{\partial x_j} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \in {B_{\varepsilon/ p}\mathopen{}\left(\frac{\partial}{\partial x_j} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right)\mathclose{}}
> \tag{14}$$
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\in {B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}$. Each coordinate of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}_j - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ lies between $0$ and the same coordinate of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$. So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}_j$ is at least as close to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ as $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$ is. It lies in ${B_{r}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ too. Take [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) in [Equation 13](#eq-continuous-partials-error):
>
> $$\begin{aligned}
> &\phantom{{}={}} \mathopen{}\left|f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}) - \hat{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}})\right|\mathclose{}
> \\
> &\le \sum_{j=1}^{p} \mathopen{}\left|\delta_j\right|\mathclose{} \frac{\varepsilon}{p}
> && \text{(triangle inequality)}
> \\
> &\le \varepsilon\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{}.
> && \text{(} \mathopen{}\left|\delta_j\right|\mathclose{} \le \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\rVert\mathclose{} \text{)}
> \end{aligned}
> \tag{15}$$

> **NOTE:**
>
> **Example 4 (The counterexample is differentiable at every other point)**  
>
> Take the function $g$ of [Example 2](#exm-partials-not-enough). For $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, the [quotient](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) rule gives
>
> $$\frac{\partial}{\partial x_1} g(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \frac{x_2 \mathopen{}\left(x_2^2 - x_1^2\right)\mathclose{}}{\mathopen{}\left(x_1^2 + x_2^2\right)\mathclose{}^2}
> \tag{16}$$
>
> The other [partial derivative](vector-calculus-gradients.llms.md#def-partial-derivative) has the same form, with $x_1$ and $x_2$ swapped. Both are [continuous at](vector-calculus-hessian.llms.md#def-continuous-several) every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. So $g$ is [differentiable at](#def-differentiable-several) every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) except $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$.
>
> At $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, [Theorem 3](#thm-continuous-partials-differentiable) does not apply. On the second axis, $\frac{\partial}{\partial x_1} g(0, x_2) = 1 / x_2$, which grows without [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) as $x_2 \to 0$.

# Definitions on this page

- [Definition 1 (Differentiability at a point in several variables)](#def-differentiable-several)

Back to top

## References

\[1\]

Wikipedia contributors, “Differentiable function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Differentiable_function>

\[2\]

Wiktionary contributors, “Differentiable — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/differentiable>

\[3\]

Wikipedia contributors, “Mean value theorem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Mean_value_theorem>
