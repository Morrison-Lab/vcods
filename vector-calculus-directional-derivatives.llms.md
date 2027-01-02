# Directional Derivatives

Code

Published

Last modified: 2027-01-01 18:55:11 (PST)

# 1 The rate of change along a direction

> **NOTE:**
>
> **Definition 1 (Directional derivative)** Let $f : \mathbb{R}^p \to \mathbb{R}$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\in \mathbb{R}^p$ be a [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector). The **directional derivative** of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) [\[1\]](#ref-wikipedia_directional_derivative), [\[2\]](#ref-wiktionary_directional_derivative)
>
> $$D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \stackrel{\text{def}}{=}\lim_{h \to 0} \frac{f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})}{h}
> \tag{1}$$
>
> when it exists. So $D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $0$ of the one-variable [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $h \mapsto f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})$, the [rate](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) at which $f$ [changes](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) as its input leaves $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ in the [direction](vector-calculus-gradients.llms.md#def-direction) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$.

> **NOTE:**
>
> **Example 1 (A directional derivative of** $x_1^2 + 2 x_2^2$) Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2$. Start at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}$, where $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 3$, and move along the [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= {(0.6, 0.8)}^{\top}$. Substitute $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and expand:
>
> $$\begin{aligned}
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})
> &= (1 + 0.6h)^2 + 2 (1 + 0.8h)^2
> \\
> &= 3 + 4.4h + 1.64h^2
> \end{aligned}
> \tag{2}$$
>
> Subtract $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 3$ and divide by $h \ne 0$. The [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) is $4.4 + 1.64h$, which [tends to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) $4.4$ as $h \to 0$. So the [directional derivative](#def-directional-derivative) is $D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 4.4$, the [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of the dashed line in [Figure 1](#fig-directional-derivative).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > step_dd <- seq(-1, 1, by = 0.02)
> > slice_dd <- tibble::tibble(
> >   step = step_dd,
> >   value = (1 + 0.6 * step)^2 + 2 * (1 + 0.8 * step)^2
> > ) |>
> >   labelled::set_variable_labels(
> >     step = "step, h",
> >     value = "function value"
> >   )
> > start_dd <- tibble::tibble(
> >   step = 0,
> >   value = 3
> > )
> > slice_dd |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = step,
> >     y = value
> >   ) +
> >   ggplot2::geom_line(
> >     colour = "#0072B2",
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_abline(
> >     slope = 4.4,
> >     intercept = 3,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(
> >     data = start_dd,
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
> > step_dd = np.linspace(-1, 1, 101)
> > value_dd = (1 + 0.6 * step_dd)**2 + 2 * (1 + 0.8 * step_dd)**2
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > ax.plot(step_dd, value_dd, color="#0072B2", linewidth=2)
> > ax.plot(step_dd, 3 + 4.4 * step_dd, "--", color="black")
> > ax.plot(0, 3, "o", color="black", markersize=8)
> > ax.set_xlabel("step, h")
> > ax.set_ylabel("function value")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the function value against the step, from minus 1 to 1. A blue parabola rises from about 0.2 at step minus 1 to about 9 at step 1. A dashed black line with slope 4.4 touches the parabola at a dot, at step 0 and value 3.](vector-calculus-directional-derivatives_files/figure-html/directional-derivative-r-1.png)](vector-calculus-directional-derivatives_files/figure-html/directional-derivative-r-1.png "Figure 1: The values f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}) of Example 1 (blue curve) against the step h. The dashed line touches the curve at h = 0 (dot), and its slope is the directional derivative 4.4.")
> >
> > ## Python
> >
> > [![Plot of the function value against the step, from minus 1 to 1. A blue parabola rises from about 0.2 at step minus 1 to about 9 at step 1. A dashed black line with slope 4.4 touches the parabola at a dot, at step 0 and value 3.](vector-calculus-directional-derivatives_files/figure-html/directional-derivative-python-1.png)](vector-calculus-directional-derivatives_files/figure-html/directional-derivative-python-1.png "Figure 1: The values f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}) of Example 1 (blue curve) against the step h. The dashed line touches the curve at h = 0 (dot), and its slope is the directional derivative 4.4.")
> >
> > Figure 1: The values $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})$ of [Example 1](#exm-directional-derivative) (blue curve) against the step $h$. The dashed line touches the curve at $h = 0$ (dot), and its [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) is the [directional derivative](#def-directional-derivative) $4.4$.

> **NOTE:**
>
> **Theorem 1 (A directional derivative is the dot product of the direction and the gradient)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have [continuous](vector-calculus-hessian.llms.md#def-continuous-several) [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative). Then for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$ and every [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\in \mathbb{R}^p$, the [directional derivative](#def-directional-derivative) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is the [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ and the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$:
>
> $$D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> \tag{3}$$

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}(h) \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$. Its output $j$ is $x_j + h u_j$, whose [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $u_j$, so $\frac{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}{\partial h}$ is the [row vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-transpose) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{\top}$. The [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) in [Equation 1](#eq-directional-derivative) is the derivative of $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}(h))$ at $h = 0$:
>
> $$\begin{aligned}
> D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= \left.{\frac{\partial }{\partial h} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}(h))}\right|_{h = 0}
> && \text{(definition)}
> \\
> &= \left.{\frac{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}{\partial h} \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}(h))}\right|_{h = 0}
> && \text{(chain rule)}
> \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{\top} \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}(0) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\text{)}
> \end{aligned}
> \tag{4}$$
>
> The second line uses the [vector chain rule](vector-calculus-derivative-rules.llms.md#thm-chain-vec).

> **NOTE:**
>
> **Example 2 (The same directional derivative from the gradient)** The [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of the $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2$ of [Example 1](#exm-directional-derivative) is $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {(2 x_1, 4 x_2)}^{\top}$, which is ${(2, 4)}^{\top}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}$. For $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= {(0.6, 0.8)}^{\top}$,
>
> $$\begin{aligned}
> D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> && \text{(theorem)}
> \\
> &= 0.6 \cdot 2 + 0.8 \cdot 4
> && \text{(substitute)}
> \\
> &= 4.4
> && \text{(add)}
> \end{aligned}
> \tag{5}$$
>
> which agrees with the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit). Each other [direction](vector-calculus-gradients.llms.md#def-direction) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ needs only one more [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) with the same gradient.
>
> [Figure 2](#fig-directional-derivative-plane) draws the two [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) on the [level curves](vector-calculus-gradients.llms.md#def-level-curve) of $f$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > axis_dp <- seq(-3, 3, by = 0.05)
> > plane_dp <- tidyr::expand_grid(
> >   first = axis_dp,
> >   second = axis_dp
> > ) |>
> >   dplyr::mutate(value = first^2 + 2 * second^2) |>
> >   labelled::set_variable_labels(
> >     first = "first coordinate",
> >     second = "second coordinate"
> >   )
> > arrows_dp <- tibble::tribble(
> >   ~vector, ~first_end, ~second_end,
> >   "gradient, scaled to length 2", 1 + 2 / sqrt(5), 1 + 4 / sqrt(5),
> >   "unit vector u", 1.6, 1.8
> > )
> > head_length_dp <- grid::unit(0.1, "inches")
> > head_dp <- ggplot2::arrow(length = head_length_dp)
> > arrow_colours_dp <- c("#009E73", "#0072B2")
> > levels_dp <- c(1, 3, 6, 9)
> > plane_dp |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_contour(
> >     ggplot2::aes(z = value),
> >     breaks = levels_dp, # check-unexplained-choices: allow
> >     colour = "grey50"
> >   ) +
> >   ggplot2::geom_segment(
> >     ggplot2::aes(
> >       x = 1,
> >       y = 1,
> >       xend = first_end,
> >       yend = second_end,
> >       colour = vector
> >     ),
> >     data = arrows_dp,
> >     arrow = head_dp,
> >     linewidth = 1
> >   ) +
> >   ggplot2::scale_colour_manual(values = arrow_colours_dp) +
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
> > axis_dp = np.linspace(-3, 3, 121)
> > first_dp, second_dp = np.meshgrid(axis_dp, axis_dp)
> > value_dp = first_dp**2 + 2 * second_dp**2
> > long_dp = 2 / np.sqrt(20)
> > fig, ax = plt.subplots(figsize=(6, 4.5), layout="constrained")
> > ax.contour(
> >     first_dp, second_dp, value_dp, levels=[1, 3, 6, 9], colors="grey",
> > )
> > ax.quiver(
> >     1, 1, 2 * long_dp, 4 * long_dp, angles="xy", scale_units="xy",
> >     scale=1, color="#009E73", label="gradient, scaled to length 2",
> > )
> > ax.quiver(
> >     1, 1, 0.6, 0.8, angles="xy", scale_units="xy",
> >     scale=1, color="#0072B2", label="unit vector u",
> > )
> > ax.set_aspect("equal")
> > ax.set_xlabel("first coordinate")
> > ax.set_ylabel("second coordinate")
> > fig.legend(loc="outside lower center", ncol=2)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the second coordinate against the first, with four ellipses around the origin. Two arrows start at the point (1, 1), which lies on the ellipse of level 3. A green arrow points up and to the right, across the ellipse at a right angle, to (1.89, 2.79). A shorter blue arrow points to (1.6, 1.8), a little to the right of the green one.](vector-calculus-directional-derivatives_files/figure-html/directional-derivative-plane-r-3.png)](vector-calculus-directional-derivatives_files/figure-html/directional-derivative-plane-r-3.png "Figure 2: The gray curves are the level curves of f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2 for the levels 1, 3, 6, and 9. These levels were chosen so that one of the curves passes through \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}. Both arrows start at \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}. The green arrow is along the gradient \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {(2, 4)}^{\top}, and the blue arrow is \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= {(0.6, 0.8)}^{\top}. They have nearly the same direction, so the directional derivative along \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} is close to the length of the gradient. The directional derivative is 4.4, and the length is \sqrt{20} \approx 4.47.")
> >
> > ## Python
> >
> > [![Plot of the second coordinate against the first, with four ellipses around the origin. Two arrows start at the point (1, 1), which lies on the ellipse of level 3. A green arrow points up and to the right, across the ellipse at a right angle, to (1.89, 2.79). A shorter blue arrow points to (1.6, 1.8), a little to the right of the green one.](vector-calculus-directional-derivatives_files/figure-html/directional-derivative-plane-python-1.png)](vector-calculus-directional-derivatives_files/figure-html/directional-derivative-plane-python-1.png "Figure 2: The gray curves are the level curves of f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2 for the levels 1, 3, 6, and 9. These levels were chosen so that one of the curves passes through \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}. Both arrows start at \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}. The green arrow is along the gradient \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {(2, 4)}^{\top}, and the blue arrow is \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= {(0.6, 0.8)}^{\top}. They have nearly the same direction, so the directional derivative along \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} is close to the length of the gradient. The directional derivative is 4.4, and the length is \sqrt{20} \approx 4.47.")
> >
> > Figure 2: The gray curves are the [level curves](vector-calculus-gradients.llms.md#def-level-curve) of $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2$ for the levels 1, 3, 6, and 9. These levels were chosen so that one of the curves passes through $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}$. Both arrows start at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. The green arrow is along the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {(2, 4)}^{\top}$, and the blue arrow is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= {(0.6, 0.8)}^{\top}$. They have nearly the same [direction](vector-calculus-gradients.llms.md#def-direction), so the [directional derivative](#def-directional-derivative) along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is close to the length of the gradient. The directional derivative is $4.4$, and the length is $\sqrt{20} \approx 4.47$.

# 2 The steepest direction

> **NOTE:**
>
> **Theorem 2 (The gradient points in the direction of steepest increase)**  
>
> Let $f : \mathbb{R}^p \to \mathbb{R}$ have [continuous](vector-calculus-hessian.llms.md#def-continuous-several) [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$ be a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) at which the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is not the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. Among the [directional derivatives](#def-directional-derivative) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, the largest is the one along the gradient, and it equals the [length](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) of the gradient:
>
> $$\max_{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{} = 1} D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathopen{}\left\lVert\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}
> \tag{6}$$
>
> The [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) is attained only at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) / \mathopen{}\left\lVert\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}$.

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ be a [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector). Then
>
> $$\begin{aligned}
> D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> && \text{(}\href{#eq-directional-derivative-gradient}{\text{Equation~3}}\text{)}
> \\
> &\le \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{} \mathopen{}\left\lVert\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}
> && \text{(Cauchy-Schwarz)}
> \\
> &= \mathopen{}\left\lVert\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}
> && \text{(} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{} = 1 \text{)}
> \end{aligned}
> \tag{7}$$
>
> The second line is the [Cauchy-Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz). It is an equality only when $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is a positive multiple of $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$. The only such multiple with length $1$ is $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) / \mathopen{}\left\lVert\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}$.

> **NOTE:**
>
> **Corollary 1 (The negative gradient points in the direction of steepest decrease)** Let $f$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ be as in [Theorem 2](#thm-gradient-steepest). The smallest [directional derivative](#def-directional-derivative) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is the one along the negative [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $-\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$:
>
> $$\min_{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{} = 1} D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = -\mathopen{}\left\lVert\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}
> \tag{8}$$

> **NOTE:**
>
> *Proof*. The [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $-f$ is $-\nabla f$, and the [directional derivative](#def-directional-derivative) of $-f$ along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is $-D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$. The [theorem on steepest increase](#thm-gradient-steepest), applied to $-f$, says that $-D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is largest, with value $\mathopen{}\left\lVert\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}$, along $-\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$. There $D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is smallest.

> **NOTE:**
>
> **Example 3 (Every directional derivative at one point)** Take the $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2$ of [Example 1](#exm-directional-derivative) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}$, where $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {(2, 4)}^{\top}$. A [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector) at [angle](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-angle) $\theta$ from the $x_1$ axis is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= {(\cos \theta, \sin \theta)}^{\top}$, so the [directional derivative](#def-directional-derivative) along it is
>
> $$D_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 2 \cos \theta + 4 \sin \theta
> \tag{9}$$
>
> [Figure 3](#fig-gradient-steepest) draws it for every angle:
>
> - Along the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative), at about $63^\circ$, it is largest: $\mathopen{}\left\lVert{(2, 4)}^{\top}\right\rVert\mathclose{} = \sqrt{20} \approx 4.47$.
> - Against the gradient, at about $243^\circ$, it is smallest: $-\sqrt{20}$.
> - At a right angle to the gradient, at about $153^\circ$ and $333^\circ$, it is $0$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > along_gs <- atan2(
> >   y = 4,
> >   x = 2
> > )
> > longest_gs <- sqrt(20)
> > marks_gs <- tibble::tribble(
> >   ~direction, ~radians, ~rate,
> >   "along the gradient", along_gs, longest_gs,
> >   "against the gradient", along_gs + pi, -longest_gs
> > ) |>
> >   dplyr::mutate(angle = radians * 180 / pi)
> > angles_gs <- seq(0, 360, by = 2)
> > waves_gs <- tibble::tibble(
> >   angle = angles_gs,
> >   radians = angle * pi / 180,
> >   rate = 2 * cos(radians) + 4 * sin(radians)
> > ) |>
> >   labelled::set_variable_labels(
> >     angle = "angle of the direction (degrees)",
> >     rate = "directional derivative"
> >   )
> > mark_colours_gs <- c("#D55E00", "#009E73")
> > mark_shapes_gs <- c(17, 16)
> > waves_gs |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = angle,
> >     y = rate
> >   ) +
> >   ggplot2::geom_hline(
> >     yintercept = 0,
> >     colour = "grey40"
> >   ) +
> >   ggplot2::geom_line(
> >     colour = "#0072B2",
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_point(
> >     ggplot2::aes(
> >       colour = direction,
> >       shape = direction
> >     ),
> >     data = marks_gs,
> >     size = 3
> >   ) +
> >   ggplot2::scale_colour_manual(values = mark_colours_gs) +
> >   ggplot2::scale_shape_manual(values = mark_shapes_gs) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > angle_gs = np.linspace(0, 360, 361)
> > radians_gs = np.radians(angle_gs)
> > rate_gs = 2 * np.cos(radians_gs) + 4 * np.sin(radians_gs)
> > top_radians_gs = np.arctan2(4, 2)
> > top_gs = np.degrees(top_radians_gs)
> > size_gs = np.sqrt(20)
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > ax.axhline(0, color="dimgrey")
> > ax.plot(angle_gs, rate_gs, color="#0072B2", linewidth=2)
> > ax.plot(
> >     top_gs + 180, -size_gs, "^", color="#D55E00", markersize=8,
> >     label="against the gradient",
> > )
> > ax.plot(
> >     top_gs, size_gs, "o", color="#009E73", markersize=8,
> >     label="along the gradient",
> > )
> > ax.set_xlabel("angle of the direction (degrees)")
> > ax.set_ylabel("directional derivative")
> > fig.legend(loc="outside lower center", ncol=2)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the directional derivative against the angle of the direction, from 0 to 360 degrees. A blue wave starts at 2, rises to about 4.5 near 63 degrees, crosses 0 near 153 degrees, falls to about minus 4.5 near 243 degrees, and crosses 0 again near 333 degrees. A green dot marks the top, and a vermilion triangle marks the bottom.](vector-calculus-directional-derivatives_files/figure-html/gradient-steepest-r-3.png)](vector-calculus-directional-derivatives_files/figure-html/gradient-steepest-r-3.png "Figure 3: The directional derivatives of Example 3 at one point, against the angle of the direction. The largest is along the gradient (green dot), and the smallest is against it (vermilion triangle).")
> >
> > ## Python
> >
> > [![Plot of the directional derivative against the angle of the direction, from 0 to 360 degrees. A blue wave starts at 2, rises to about 4.5 near 63 degrees, crosses 0 near 153 degrees, falls to about minus 4.5 near 243 degrees, and crosses 0 again near 333 degrees. A green dot marks the top, and a vermilion triangle marks the bottom.](vector-calculus-directional-derivatives_files/figure-html/gradient-steepest-python-1.png)](vector-calculus-directional-derivatives_files/figure-html/gradient-steepest-python-1.png "Figure 3: The directional derivatives of Example 3 at one point, against the angle of the direction. The largest is along the gradient (green dot), and the smallest is against it (vermilion triangle).")
> >
> > Figure 3: The [directional derivatives](#def-directional-derivative) of [Example 3](#exm-gradient-steepest) at one [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space), against the [angle](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-angle) of the [direction](vector-calculus-gradients.llms.md#def-direction). The largest is along the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) (green dot), and the smallest is against it (vermilion triangle).

# 3 The gradient at every point

> **NOTE:**
>
> **Definition 2 (Vector field)** Let $D \subseteq \mathbb{R}^p$. A **vector field** on $D$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} : D \to \mathbb{R}^p$ [\[3\]](#ref-wikipedia_vector_field), [\[4\]](#ref-wiktionary_vector_field). It gives each [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in D$ one [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ with $p$ entries.

> **NOTE:**
>
> **Example 4 (The gradient field of** $x_1^2 + 2 x_2^2$) Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2$. Its [gradient](vector-calculus-gradients.llms.md#def-vector-derivative)
>
> $$\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {(2 x_1, 4 x_2)}^{\top} \tag{10}$$
>
> is a [vector field](#def-vector-field) on $\mathbb{R}^2$: it gives each [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the plane its own [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector). In [Figure 4](#fig-gradient-field), every arrow crosses the [level curve](vector-calculus-gradients.llms.md#def-level-curve) through its start at a [right angle](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-angle). Along any ray from the origin, the arrows get longer.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > axis_gf <- seq(-3, 3, by = 0.05)
> > plane_gf <- tidyr::expand_grid(
> >   first = axis_gf,
> >   second = axis_gf
> > ) |>
> >   dplyr::mutate(value = first^2 + 2 * second^2) |>
> >   labelled::set_variable_labels(
> >     first = "first coordinate",
> >     second = "second coordinate"
> >   )
> > # One tenth of the gradient (2 first, 4 second) at each grid point.
> > field_gf <- tidyr::expand_grid(
> >   first = -2:2,
> >   second = -2:2
> > ) |>
> >   dplyr::mutate(
> >     first_end = first + 0.1 * 2 * first,
> >     second_end = second + 0.1 * 4 * second,
> >     is_origin = first == 0 & second == 0
> >   )
> > arrows_gf <- dplyr::filter(field_gf, !is_origin)
> > origin_gf <- dplyr::filter(field_gf, is_origin)
> > head_length_gf <- grid::unit(0.08, "inches")
> > head_gf <- ggplot2::arrow(length = head_length_gf)
> > levels_gf <- c(1, 4, 9)
> > plane_gf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_contour(
> >     ggplot2::aes(z = value),
> >     breaks = levels_gf, # check-unexplained-choices: allow
> >     colour = "grey50"
> >   ) +
> >   ggplot2::geom_segment(
> >     ggplot2::aes(
> >       xend = first_end,
> >       yend = second_end
> >     ),
> >     data = arrows_gf,
> >     arrow = head_gf,
> >     colour = "#009E73",
> >     linewidth = 0.8
> >   ) +
> >   ggplot2::geom_point(
> >     data = origin_gf,
> >     colour = "#009E73"
> >   ) +
> >   ggplot2::coord_equal()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > axis_gf = np.linspace(-3, 3, 121)
> > first_gf, second_gf = np.meshgrid(axis_gf, axis_gf)
> > value_gf = first_gf**2 + 2 * second_gf**2
> > whole_gf = np.arange(-2, 3)
> > start_first, start_second = np.meshgrid(whole_gf, whole_gf)
> > fig, ax = plt.subplots(figsize=(6, 5), layout="constrained")
> > ax.contour(
> >     first_gf, second_gf, value_gf, levels=[1, 4, 9], colors="grey",
> > )
> > # One tenth of the gradient (2 first, 4 second) at each grid point.
> > ax.quiver(
> >     start_first, start_second, 2 * start_first, 4 * start_second,
> >     angles="xy", scale_units="xy", scale=10, color="#009E73",
> > )
> > ax.plot(0, 0, marker="o", color="#009E73")
> > ax.set_aspect("equal")
> > ax.set_xlabel("first coordinate")
> > ax.set_ylabel("second coordinate")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Three ellipses around the origin, wider than they are tall, with an arrow at each point whose coordinates are whole numbers from -2 to 2. Every arrow points away from the origin, at a right angle to the ellipse through its start. They grow with the distance from the origin, fastest in the vertical direction. The origin itself has a dot and no arrow.](vector-calculus-directional-derivatives_files/figure-html/gradient-field-r-3.png)](vector-calculus-directional-derivatives_files/figure-html/gradient-field-r-3.png "Figure 4: The gradient of f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2 at 25 points, over the level curves of f for the levels 1, 4, and 9. Each arrow starts at its point. It is drawn at one tenth of its length, so that the arrows do not overlap. At the origin the gradient is zero (dot).")
> >
> > ## Python
> >
> > [![Three ellipses around the origin, wider than they are tall, with an arrow at each point whose coordinates are whole numbers from -2 to 2. Every arrow points away from the origin, at a right angle to the ellipse through its start. They grow with the distance from the origin, fastest in the vertical direction. The origin itself has a dot and no arrow.](vector-calculus-directional-derivatives_files/figure-html/gradient-field-python-1.png)](vector-calculus-directional-derivatives_files/figure-html/gradient-field-python-1.png "Figure 4: The gradient of f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2 at 25 points, over the level curves of f for the levels 1, 4, and 9. Each arrow starts at its point. It is drawn at one tenth of its length, so that the arrows do not overlap. At the origin the gradient is zero (dot).")
> >
> > Figure 4: The [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + 2 x_2^2$ at 25 [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space), over the [level curves](vector-calculus-gradients.llms.md#def-level-curve) of $f$ for the levels 1, 4, and 9. Each arrow starts at its point. It is drawn at one tenth of its length, so that the arrows do not overlap. At the origin the gradient is zero (dot).

# Definitions on this page

- [Definition 1 (Directional derivative)](#def-directional-derivative)
- [Definition 2 (Vector field)](#def-vector-field)

Back to top

## References

\[1\]

Wikipedia contributors, “Directional derivative — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Directional_derivative>

\[2\]

Wiktionary contributors, “Directional derivative — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/directional_derivative>

\[3\]

Wikipedia contributors, “Vector field — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Vector_field>

\[4\]

Wiktionary contributors, “Vector field — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/vector_field>
