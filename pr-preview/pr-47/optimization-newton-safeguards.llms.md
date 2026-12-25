# Safeguards for Newton’s Method

Code

Published

Last modified: 2026-12-25 12:54:14 (PST)

> **NOTE:**
>
> Two remedies for the failures of [Newton’s method](optimization-newton.llms.md#def-newton-method) are to shorten the [Newton step](optimization-newton.llms.md#def-newton-step) and to replace the [Hessian](vector-calculus-hessian.llms.md#def-hessian). Both are in Zhou [\[1\]](#ref-zhou2024optim). The definitions follow Section 9.5 of Boyd and Vandenberghe [\[2\]](#ref-boyd2004convex) and Section 3.4 of Nocedal and Wright [\[3\]](#ref-nocedal2006numerical). The proofs, examples, and figures were written for this page.

[Newton’s method](optimization-newton.llms.md#def-newton-method) can fail in two ways when it starts far from a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer):

- the step goes downhill but is too long, so the function increases;
- the [Hessian](vector-calculus-hessian.llms.md#def-hessian) is not [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), so the step can go uphill or toward a [saddle point](optimization-optimality.llms.md#def-saddle-point).

Each failure has a remedy on this page. The two work together: a [shift](#def-shifted-newton-step) makes the step go downhill, and [backtracking](optimization-step-length.llms.md#def-backtracking-line-search) along that step then makes sure that the function decreases [\[3, Sec. 3.4\]](#ref-nocedal2006numerical).

# 1 A Newton step that is too long

> **NOTE:**
>
> **Theorem 1 (With a positive definite Hessian, the Newton step is a descent direction)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ be the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, and let it be nonzero, let its [Hessian](vector-calculus-hessian.llms.md#def-hessian) $\mathbf{H}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ be [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}= -{\mathbf{H}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ be the [Newton step](optimization-newton.llms.md#def-newton-step). Then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$ is a [descent direction](optimization-gradient-descent.llms.md#def-descent-direction):
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}} < 0 \tag{1}$$

> **NOTE:**
>
> *Proof*. The [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of a [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#thm-pd-inverse), so
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}
> &= -{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} {\mathbf{H}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}
> && \text{(definition of } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\text{)}
> \\
> &< 0
> && \text{(} {\mathbf{H}^{-1}} \text{ is positive definite and } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\neq \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\text{)}
> \end{aligned}
> \tag{2}$$

> **NOTE:**
>
> **Example 1 (A Newton step can go downhill at first and still increase the function)** Let ${f\mathopen{}\left(x\right)\mathclose{}} = \sqrt{1 + x^2}$, whose [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) is $0$. Its first two [derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) are $f'(x) = x/ \sqrt{1 + x^2}$ and $f''(x) = 1 / \mathopen{}\left(1 + x^2\right)\mathclose{}^{3/2}$. The second is positive at every $x$, so by [Theorem 1](#thm-newton-step-descent) the [Newton step](optimization-newton.llms.md#def-newton-step) from anywhere except $0$ is a [descent direction](optimization-gradient-descent.llms.md#def-descent-direction). The next [iterate](optimization-newton.llms.md#def-iterate) is
>
> $$\begin{aligned}
> {{x}^{(t+ 1)}}
> &= x- \frac{f'(x)}{f''(x)}
> && \text{(Newton's method at } x= {{x}^{(t)}} \text{)}
> \\
> &= x- x\mathopen{}\left(1 + x^2\right)\mathclose{}
> && \text{(divide the two powers of } 1 + x^2 \text{)}
> \\
> &= x- x- x^3
> && \text{(distribute)}
> \\
> &= -x^3
> && \text{(cancel } x\text{)}
> \end{aligned}
> \tag{3}$$
>
> From ${{x}^{(0)}} = 2$ the iterates are $-8, 512, \ldots$, and $f$ rises from $\sqrt{5} \approx 2.24$ to $\sqrt{65} \approx 8.06$ on the first step. [Figure 1](#fig-newton-overshoot) shows why: $f$ curves little at $2$ and much more near $0$. The [quadratic approximation](optimization-newton.llms.md#def-quadratic-model) at $2$ keeps the small curvature, so it goes on falling past $0$, where $f$ turns up.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > overshoot_start <- 2
> > overshoot_value <- sqrt(5)
> > overshoot_slope <- 2 / sqrt(5)
> > overshoot_curvature <- 5^(-3 / 2)
> > overshoot_names <- c("Function", "Quadratic approximation")
> > overshoot_colors <- c("#0072B2", "#D55E00")
> > overshoot_x <- seq(-9, 4, length.out = 301)
> >
> > overshoot_curves <- tibble::tibble(x = overshoot_x) |>
> >   dplyr::mutate(
> >     change = x - overshoot_start,
> >     Function = sqrt(1 + x^2),
> >     "Quadratic approximation" = overshoot_value + overshoot_slope * change +
> >       0.5 * overshoot_curvature * change^2
> >   ) |>
> >   tidyr::pivot_longer(
> >     cols = tidyselect::all_of(overshoot_names),
> >     names_to = "curve",
> >     values_to = "value"
> >   ) |>
> >   labelled::set_variable_labels(
> >     x = "Variable, x",
> >     value = "Value",
> >     curve = "Curve"
> >   )
> >
> > overshoot_points <- tibble::tribble(
> >   ~x, ~value_squared,
> >   2, 5,
> >   -8, 65
> > ) |>
> >   dplyr::mutate(value = sqrt(value_squared))
> >
> > overshoot_curves |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x, y = value) +
> >   ggplot2::geom_line(
> >     ggplot2::aes(color = curve, linetype = curve)
> >   ) +
> >   ggplot2::geom_point(data = overshoot_points, size = 3) +
> >   ggplot2::scale_color_manual(values = overshoot_colors) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > overshoot_x = np.linspace(-9, 4, 301)
> > overshoot_change = overshoot_x - 2
> > overshoot_model = (
> >     np.sqrt(5)
> >     + 2 / np.sqrt(5) * overshoot_change
> >     + 0.5 * 5 ** (-3 / 2) * overshoot_change**2
> > )
> > overshoot_function = np.sqrt(1 + overshoot_x**2)
> > overshoot_ends = np.array([2, -8])
> > overshoot_end_values = np.sqrt(1 + overshoot_ends**2)
> > fig, ax = plt.subplots(layout="constrained")
> > ax.plot(overshoot_x, overshoot_function, color="#0072B2",
> >         label="Function")
> > ax.plot(overshoot_x, overshoot_model, "--", color="#D55E00",
> >         label="Quadratic approximation")
> > ax.plot(overshoot_ends, overshoot_end_values, "o", color="black")
> > ax.set_xlabel("Variable, x")
> > ax.set_ylabel("Value")
> > fig.legend(loc="outside lower center", ncols=2)
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![The function square root of 1 plus x squared, a smooth V shape with its minimum at 0, in blue, and its quadratic approximation at x equal to 2, a wide dashed vermilion parabola. The approximation touches the function at 2 and is lowest at -8, where the function is about 8.06. Points mark the start at 2 and the function's value at -8, which is higher.](optimization-newton-safeguards_files/figure-html/newton-overshoot-r-1.png)](optimization-newton-safeguards_files/figure-html/newton-overshoot-r-1.png "Figure 1: The function \sqrt{1 + x^2} and its quadratic approximation at x= 2, with the points before and after one Newton step")
> >
> > ## Python
> >
> > [![The function square root of 1 plus x squared, a smooth V shape with its minimum at 0, in blue, and its quadratic approximation at x equal to 2, a wide dashed vermilion parabola. The approximation touches the function at 2 and is lowest at -8, where the function is about 8.06. Points mark the start at 2 and the function's value at -8, which is higher.](optimization-newton-safeguards_files/figure-html/newton-overshoot-python-1.png)](optimization-newton-safeguards_files/figure-html/newton-overshoot-python-1.png "Figure 1: The function \sqrt{1 + x^2} and its quadratic approximation at x= 2, with the points before and after one Newton step")
> >
> > Figure 1: The function $\sqrt{1 + x^2}$ and its [quadratic approximation](optimization-newton.llms.md#def-quadratic-model) at $x= 2$, with the [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) before and after one [Newton step](optimization-newton.llms.md#def-newton-step)

# 2 Shortening the step

> **NOTE:**
>
> **Definition 1 (Damped Newton’s method)** Let $c_1\in (0, 1/2)$, let $\beta\in (0, 1)$ be a shrink factor, and let the [iterate](optimization-newton.llms.md#def-iterate) ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}$ have a [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) [Hessian](vector-calculus-hessian.llms.md#def-hessian), [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$, and [Newton step](optimization-newton.llms.md#def-newton-step) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$. **Damped Newton’s method** is [Newton’s method](optimization-newton.llms.md#def-newton-method) with the [length](optimization-gradient-descent.llms.md#def-gradient-descent) of each step chosen by [backtracking line search](optimization-step-length.llms.md#def-backtracking-line-search) from $1$ along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$ [\[2, Sec. 9.5\]](#ref-boyd2004convex):
>
> $$\begin{aligned}
> {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+ 1)}} &\stackrel{\text{def}}{=}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} + {{s}^{(t)}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}},
> \\
> \text{where } {{s}^{(t)}} &\stackrel{\text{def}}{=}\max \mathopen{}\left\{s\in \mathopen{}\left\{1, \beta, \beta^2, \ldots\right\}\mathclose{} :
> {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} + s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right)\mathclose{}} \leq {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} + c_1s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\}\mathclose{}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> *Remark 1* (The line search follows the Newton step). [Backtracking line search](optimization-step-length.llms.md#def-backtracking-line-search) is defined for steps along $-\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$. [Damped Newton’s method](#def-damped-newton-method) searches along the [Newton step](optimization-newton.llms.md#def-newton-step) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$ instead. So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$ takes the place of $-\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2$ in the [Armijo condition](optimization-step-length.llms.md#def-armijo-condition).

> **NOTE:**
>
> **Example 2 (Damping repairs the step that was too long)** Take ${f\mathopen{}\left(x\right)\mathclose{}} = \sqrt{1 + x^2}$ and ${{x}^{(0)}} = 2$ from [Example 1](#exm-newton-overshoot), with $c_1= 1/4$ and $\beta= 1/2$. The [Newton step](optimization-newton.llms.md#def-newton-step) is $-10$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $f'(2) = 2 / \sqrt{5}$. The condition on the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$ is therefore
>
> $${f\mathopen{}\left(2 - 10 s\right)\mathclose{}} \leq \sqrt{5} - \frac{5 s}{\sqrt{5}} \tag{5}$$
>
> [Table 1](#tbl-damped-newton) shows the three step lengths that are tried, and [Figure 2](#fig-damped-newton) shows where each one leads. The third is accepted, so ${{x}^{(1)}} = -1/2$. From there the full step, to $-(-1/2)^3 = 1/8$, is accepted at once, and the [iterates](optimization-newton.llms.md#def-iterate) approach the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $0$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > damped_trials <- tibble::tibble(step_length = 2^(0:-2)) |>
> >   dplyr::mutate(
> >     x = 2 - 10 * step_length,
> >     value = sqrt(1 + x^2),
> >     largest_accepted = sqrt(5) - 5 * step_length / sqrt(5),
> >     accepted = dplyr::if_else(value <= largest_accepted, "yes", "no")
> >   )
> > damped_trials |>
> >   dplyr::rename(
> >     "Step length" = step_length,
> >     "New point" = x,
> >     "Function there" = value,
> >     "Largest accepted value" = largest_accepted,
> >     "Accepted" = accepted
> >   ) |>
> >   knitr::kable(format = "pipe", digits = 3)
> > ```
> >
> > | Step length | New point | Function there | Largest accepted value | Accepted |
> > |------------:|----------:|---------------:|-----------------------:|:---------|
> > |        1.00 |      -8.0 |          8.062 |                  0.000 | no       |
> > |        0.50 |      -3.0 |          3.162 |                  1.118 | no       |
> > |        0.25 |      -0.5 |          1.118 |                  1.677 | yes      |
> >
> > Table 1: The [step lengths](optimization-gradient-descent.llms.md#def-gradient-descent) tried by [damped Newton’s method](#def-damped-newton-method) on $\sqrt{1 + x^2}$ from $x= 2$
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > damped_curve <- tibble::tibble(x = overshoot_x) |>
> >   dplyr::mutate(value = sqrt(1 + x^2)) |>
> >   labelled::set_variable_labels(x = "Variable, x", value = "Value")
> > damped_labels <- damped_trials |>
> >   dplyr::mutate(label = paste("step length", step_length))
> > damped_start <- tibble::tibble(x = 2) |>
> >   dplyr::mutate(value = sqrt(1 + x^2))
> >
> > damped_curve |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x, y = value) +
> >   ggplot2::geom_line(color = "#0072B2") +
> >   ggplot2::geom_point(data = damped_start, size = 3) +
> >   ggplot2::geom_point(
> >     data = damped_labels, color = "#D55E00", shape = 17, size = 3
> >   ) +
> >   ggplot2::geom_text(
> >     data = damped_labels,
> >     ggplot2::aes(label = label),
> >     hjust = 0, nudge_x = 0.3, nudge_y = 0.3
> >   )
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > damped_x = np.linspace(-9, 4, 301)
> > damped_lengths = np.array([1, 0.5, 0.25])
> > damped_points = 2 - 10 * damped_lengths
> > damped_function = np.sqrt(1 + damped_x**2)
> > damped_start_value = np.sqrt(5)
> > damped_values = np.sqrt(1 + damped_points**2)
> > damped_trials = zip(damped_lengths, damped_points, damped_values)
> > fig, ax = plt.subplots(layout="constrained")
> > ax.plot(damped_x, damped_function, color="#0072B2")
> > ax.plot(2, damped_start_value, "o", color="black")
> > ax.plot(damped_points, damped_values, "^", color="#D55E00")
> > for length, point, value in damped_trials:
> >     ax.annotate(f"step length {length:g}", (point, value),
> >                 xytext=(8, 8), textcoords="offset points")
> > ax.set_xlabel("Variable, x")
> > ax.set_ylabel("Value")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![The function square root of 1 plus x squared, a smooth V shape with its minimum at 0. A black point marks the start at x equal to 2. Three triangles mark the points reached with step lengths 1, one half and one quarter, at x equal to -8, -3 and -0.5. The first two are higher than the start, and the third is lower.](optimization-newton-safeguards_files/figure-html/damped-newton-r-1.png)](optimization-newton-safeguards_files/figure-html/damped-newton-r-1.png "Figure 2: The points that damped Newton’s method tries from x= 2 on \sqrt{1 + x^2}")
> >
> > ## Python
> >
> > [![The function square root of 1 plus x squared, a smooth V shape with its minimum at 0. A black point marks the start at x equal to 2. Three triangles mark the points reached with step lengths 1, one half and one quarter, at x equal to -8, -3 and -0.5. The first two are higher than the start, and the third is lower.](optimization-newton-safeguards_files/figure-html/damped-newton-python-1.png)](optimization-newton-safeguards_files/figure-html/damped-newton-python-1.png "Figure 2: The points that damped Newton’s method tries from x= 2 on \sqrt{1 + x^2}")
> >
> > Figure 2: The [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) that [damped Newton’s method](#def-damped-newton-method) tries from $x= 2$ on $\sqrt{1 + x^2}$

> **NOTE:**
>
> **Theorem 2 (Damped Newton’s method decreases the function at every step)** Let $f$ have [second partial derivatives](vector-calculus-hessian.llms.md#def-second-partial-derivative) that are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^{p}$, and let the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ at ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}$ be nonzero and the [Hessian](vector-calculus-hessian.llms.md#def-hessian) there be [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). Then some [step length](optimization-gradient-descent.llms.md#def-gradient-descent) in $1, \beta, \beta^2, \ldots$ meets the condition in [Equation 4](#eq-damped-newton), and the step of [damped Newton’s method](#def-damped-newton-method) decreases $f$:
>
> $${f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+ 1)}}\right)\mathclose{}} < {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} \tag{6}$$

> **NOTE:**
>
> *Proof*. Let $h(s) \stackrel{\text{def}}{=}{f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} + s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right)\mathclose{}}$. By the [vector chain rule](vector-calculus-derivative-rules.llms.md#thm-chain-vec), $h'(0) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$, which is negative by [Theorem 1](#thm-newton-step-descent). Since $c_1< 1$, $c_1h'(0) > h'(0)$. The [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $(h(s) - h(0)) / s$ tends to $h'(0)$ as $s\to 0$, so there is a $\bar{s} > 0$ such that for every $s\in (0, \bar{s})$
>
> $$\frac{h(s) - h(0)}{s} < c_1h'(0) \tag{7}$$
>
> Since $s> 0$, that is the condition in [Equation 4](#eq-damped-newton). Because $\beta\in (0, 1)$, some [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of $\beta$ is less than $\bar{s}$, so the search ends. For the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) that it returns,
>
> $$\begin{aligned}
> {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+ 1)}}\right)\mathclose{}}
> &\leq {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} + c_1{{s}^{(t)}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}
> && \text{(the condition holds)}
> \\
> &< {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}}
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}} < 0 \text{)}
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> **Definition 2 (Newton decrement)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ be the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, and let its [Hessian](vector-calculus-hessian.llms.md#def-hessian) $\mathbf{H}$ there be [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). The **Newton decrement** of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is [\[2, Sec. 9.5\]](#ref-boyd2004convex)
>
> $$\nu(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \stackrel{\text{def}}{=}\sqrt{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} {\mathbf{H}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}} \tag{9}$$

> **NOTE:**
>
> **Example 3 (The Newton decrement of a function of one variable)** For ${f\mathopen{}\left(x\right)\mathclose{}} = \sqrt{1 + x^2}$ ([Example 1](#exm-newton-overshoot)), the squared [Newton decrement](#def-newton-decrement) is
>
> $$\begin{aligned}
> \nu(x)^2
> &= \frac{{\mathopen{}\left(f'(x)\right)\mathclose{}}^{2}}{f''(x)}
> && \text{(}\href{#def-newton-decrement}{\text{Definition~2}}\text{, one variable)}
> \\
> &= x^2 \sqrt{1 + x^2}
> && \text{(substitute the derivatives)}
> \end{aligned}
> \tag{10}$$
>
> so $\nu(1/2) = 0.53$ and $\nu(2) = 2.99$.

> **NOTE:**
>
> **Theorem 3 (Half the squared Newton decrement is the decrease that the quadratic approximation predicts)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ and $\mathbf{H}$ be the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) and [Hessian](vector-calculus-hessian.llms.md#def-hessian) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, let $\mathbf{H}$ be [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), let $q$ be the [quadratic approximation](optimization-newton.llms.md#def-quadratic-model) there, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$ be the [Newton step](optimization-newton.llms.md#def-newton-step), and let $\nu(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ be the [Newton decrement](#def-newton-decrement). Then the approximation decreases by $\nu(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2 / 2$ from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ to the end of the Newton step:
>
> $${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} - {q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right)\mathclose{}} = \frac{\nu(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2}{2} \tag{11}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} - {q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right)\mathclose{}}
> &= -\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}} - \frac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}
> && \text{(definition of } q\text{)}
> \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} {\mathbf{H}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} - \frac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}= -{\mathbf{H}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\text{)}
> \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} {\mathbf{H}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} + \frac{1}{2} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}
> && \text{(} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}= -\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\text{)}
> \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} {\mathbf{H}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} - \frac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} {\mathbf{H}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}= -{\mathbf{H}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\text{)}
> \\
> &= \frac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} {\mathbf{H}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}
> && \text{(subtract)}
> \\
> &= \frac{\nu(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2}{2}
> && \text{(}\href{#def-newton-decrement}{\text{Definition~2}}\text{)}
> \end{aligned}
> \tag{12}$$

> **NOTE:**
>
> **Example 4 (The predicted decrease is accurate only near the minimizer)** The function ${f\mathopen{}\left(x\right)\mathclose{}} = \sqrt{1 + x^2}$ ([Example 3](#exm-newton-decrement)) is smallest at its [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $0$, where it is $1$. At $x= 1/2$, half the squared [Newton decrement](#def-newton-decrement) is $0.14$, near the decrease that is left, ${f\mathopen{}\left(1/2\right)\mathclose{}} - {f\mathopen{}\left(0\right)\mathclose{}} = 0.12$. At $x= 2$ it is $4.47$, far from the $1.24$ that is left, because the [quadratic approximation](optimization-newton.llms.md#def-quadratic-model) is poor there. The approximation is accurate near a minimizer, so there a small decrement signals that little decrease is left, and Boyd and Vandenberghe [\[2\]](#ref-boyd2004convex) use it as the stopping rule.

# 3 Shifting the Hessian

> **NOTE:**
>
> **Definition 3 (Shifted Newton step)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ and $\mathbf{H}$ be the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) and [Hessian](vector-calculus-hessian.llms.md#def-hessian) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^{p}$, and let $\tau \geq 0$ make $\mathbf{H} + \tau \mathbf{I}_{p}$ [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). The **shifted Newton step** at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with shift $\tau$ is [\[3, Sec. 3.4\]](#ref-nocedal2006numerical)
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}_\tau \stackrel{\text{def}}{=}-{\mathopen{}\left(\mathbf{H} + \tau \mathbf{I}_{p}\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \tag{13}$$

> **NOTE:**
>
> **Example 5 (Newton’s method finds a saddle point, and the shifted step finds a minimizer)** Let ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \frac{x_1^4}{4} - \frac{x_1^2}{2} + \frac{x_2^2}{2}$. Differentiating once and twice gives the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) and the [Hessian](vector-calculus-hessian.llms.md#def-hessian):
>
> $$\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \begin{bmatrix} x_1^3 - x_1 \\ x_2 \end{bmatrix},
> \quad
> \mathbf{H}_{f}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \begin{bmatrix} 3 x_1^2 - 1 & 0 \\ 0 & 1 \end{bmatrix}
> \tag{14}$$
>
> [Completing the square](https://en.wikipedia.org/wiki/Completing_the_square) gives ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \frac{(x_1^2 - 1)^2}{4} + \frac{x_2^2}{2} - \frac{1}{4}$, so $f$ has [minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) at $(1, 0)$ and $(-1, 0)$. It has a [saddle point](optimization-optimality.llms.md#def-saddle-point) at $(0, 0)$, where the gradient is zero and the Hessian has one negative and one positive [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue). Start both methods at $(0.3, 1)$, where the smallest [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of $\mathbf{H}$ is $3 (0.3)^2 - 1 = -0.73$. For the [shifted step](#def-shifted-newton-step), use the smallest $\tau \geq 0$ that makes every eigenvalue of $\mathbf{H} + \tau \mathbf{I}_2$ at least $1/2$:
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > smallest_eigenvalue <- 0.5
> > iterates <- tibble::tribble(
> >   ~method, ~iteration, ~x1, ~x2,
> >   "Newton", 0, 0.3, 1,
> >   "Shifted Newton", 0, 0.3, 1
> > )
> >
> > for (step in 1:4) {
> >   next_iterates <- iterates |>
> >     dplyr::filter(iteration == step - 1) |>
> >     dplyr::mutate(
> >       iteration = step,
> >       curvature = 3 * x1^2 - 1,
> >       needed_shift = pmax(0, smallest_eigenvalue - pmin(curvature, 1)),
> >       shift = dplyr::if_else(method == "Newton", 0, needed_shift),
> >       x1 = x1 - (x1^3 - x1) / (curvature + shift),
> >       x2 = x2 - x2 / (1 + shift)
> >     ) |>
> >     dplyr::select("method", "iteration", "x1", "x2", "shift")
> >   iterates <- dplyr::bind_rows(iterates, next_iterates)
> > }
> >
> > iterates <- iterates |>
> >   dplyr::mutate(value = x1^4 / 4 - x1^2 / 2 + x2^2 / 2) |>
> >   labelled::set_variable_labels(
> >     x1 = "First coordinate",
> >     x2 = "Second coordinate",
> >     method = "Method"
> >   )
> >
> > iterates |>
> >   dplyr::arrange(method, iteration) |>
> >   dplyr::mutate(
> >     shift_label = sprintf("%.2f", shift),
> >     shift = dplyr::if_else(iteration == 0, "", shift_label)
> >   ) |>
> >   dplyr::select(
> >     Method = method,
> >     Step = iteration,
> >     Shift = shift,
> >     "First coordinate" = x1,
> >     "Second coordinate" = x2,
> >     Value = value
> >   ) |>
> >   knitr::kable(format = "pipe", digits = 3, align = "lrrrrr")
> > ```
> >
> > | Method         | Step | Shift | First coordinate | Second coordinate |  Value |
> > |:---------------|-----:|------:|-----------------:|------------------:|-------:|
> > | Newton         |    0 |       |            0.300 |             1.000 |  0.457 |
> > | Newton         |    1 |  0.00 |           -0.074 |             0.000 | -0.003 |
> > | Newton         |    2 |  0.00 |            0.001 |             0.000 |  0.000 |
> > | Newton         |    3 |  0.00 |            0.000 |             0.000 |  0.000 |
> > | Newton         |    4 |  0.00 |            0.000 |             0.000 |  0.000 |
> > | Shifted Newton |    0 |       |            0.300 |             1.000 |  0.457 |
> > | Shifted Newton |    1 |  1.23 |            0.846 |             0.552 | -0.078 |
> > | Shifted Newton |    2 |  0.00 |            1.056 |             0.000 | -0.247 |
> > | Shifted Newton |    3 |  0.00 |            1.004 |             0.000 | -0.250 |
> > | Shifted Newton |    4 |  0.00 |            1.000 |             0.000 | -0.250 |
> >
> > Table 2: The first four steps of [Newton’s method](optimization-newton.llms.md#def-newton-method) and of the [shifted Newton steps](#def-shifted-newton-step) from $(0.3, 1)$
>
> [Table 2](#tbl-shifted-newton) shows the first four steps. The [shift](#def-shifted-newton-step) is positive only on the first step, and after that the two methods take the same kind of step. [Newton’s method](optimization-newton.llms.md#def-newton-method) approaches the saddle point, and the shifted steps approach the minimizer $(1, 0)$ ([Figure 3](#fig-shifted-newton) and [Figure 4](#fig-shifted-newton-3d)).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > saddle_x1 <- seq(-1.5, 1.5, length.out = 121)
> > saddle_x2 <- seq(-0.5, 1.2, length.out = 101)
> > saddle_surface <- tidyr::expand_grid(x1 = saddle_x1, x2 = saddle_x2) |>
> >   dplyr::mutate(value = x1^4 / 4 - x1^2 / 2 + x2^2 / 2)
> > path_colors <- c("#0072B2", "#D55E00")
> > method_aes <- ggplot2::aes(color = method, linetype = method, shape = method)
> > saddle_surface |>
> >   labelled::set_variable_labels(
> >     x1 = "First coordinate",
> >     x2 = "Second coordinate"
> >   ) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x1, y = x2) +
> >   ggplot2::geom_contour(ggplot2::aes(z = value), color = "grey70", bins = 20) +
> >   ggplot2::geom_path(data = iterates, method_aes) +
> >   ggplot2::geom_point(data = iterates, method_aes, size = 2) +
> >   ggplot2::scale_color_manual(values = path_colors) +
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
> > saddle_first = np.linspace(-1.5, 1.5, 121)
> > saddle_second = np.linspace(-0.5, 1.2, 101)
> > saddle_x1, saddle_x2 = np.meshgrid(saddle_first, saddle_second)
> > saddle_value = saddle_x1**4 / 4 - saddle_x1**2 / 2 + saddle_x2**2 / 2
> > paths = {}
> > for method, floor in [("Newton", None), ("Shifted Newton", 0.5)]:
> >     x1, x2 = 0.3, 1.0
> >     path = [(x1, x2)]
> >     for step in range(4):
> >         curvature = 3 * x1**2 - 1
> >         shift = 0 if floor is None else max(0, floor - min(curvature, 1))
> >         x1 = x1 - (x1**3 - x1) / (curvature + shift)
> >         x2 = x2 - x2 / (1 + shift)
> >         path.append((x1, x2))
> >     paths[method] = np.array(path)
> >
> > fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
> > ax.contour(saddle_x1, saddle_x2, saddle_value, levels=20, colors="0.7",
> >            negative_linestyles="solid")
> > ax.plot(*paths["Newton"].T, "o-", color="#0072B2", label="Newton")
> > ax.plot(*paths["Shifted Newton"].T, "^--", color="#D55E00",
> >         label="Shifted Newton")
> > ax.set_aspect("equal")
> > ax.set_xlabel("First coordinate")
> > ax.set_ylabel("Second coordinate")
> > fig.legend(loc="outside lower center", ncols=2)
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Contour plot of a function with two low regions, around (1, 0) and (-1, 0), and a saddle point at the origin. Two paths start at (0.3, 1). The blue path of Newton's method goes down and slightly left to the saddle point. The dashed vermilion path of the shifted steps goes right to about (0.85, 0.55) and then to the minimizer at (1, 0).](optimization-newton-safeguards_files/figure-html/shifted-newton-paths-r-1.png)](optimization-newton-safeguards_files/figure-html/shifted-newton-paths-r-1.png "Figure 3: Level curves of the function in Example 5, with the iterates of Newton’s method and of the shifted Newton steps. We chose 20 bins of values for the curves: enough to show both valleys, and few enough to leave the paths readable.")
> >
> > ## Python
> >
> > [![Contour plot of a function with two low regions, around (1, 0) and (-1, 0), and a saddle point at the origin. Two paths start at (0.3, 1). The blue path of Newton's method goes down and slightly left to the saddle point. The dashed vermilion path of the shifted steps goes right to about (0.85, 0.55) and then to the minimizer at (1, 0).](optimization-newton-safeguards_files/figure-html/shifted-newton-paths-python-1.png)](optimization-newton-safeguards_files/figure-html/shifted-newton-paths-python-1.png "Figure 3: Level curves of the function in Example 5, with the iterates of Newton’s method and of the shifted Newton steps. We chose 20 bins of values for the curves: enough to show both valleys, and few enough to leave the paths readable.")
> >
> > Figure 3: [Level curves](vector-calculus-gradients.llms.md#def-level-set) of the function in [Example 5](#exm-shifted-newton), with the [iterates](optimization-newton.llms.md#def-iterate) of [Newton’s method](optimization-newton.llms.md#def-newton-method) and of the [shifted Newton steps](#def-shifted-newton-step). We chose 20 bins of values for the curves: enough to show both valleys, and few enough to leave the paths readable.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > saddle_rows <- length(saddle_x2)
> > saddle_matrix <- matrix(saddle_surface$value, nrow = saddle_rows)
> > saddle_stops <- c(0, 1)
> > saddle_greys <- c("#E5E5E5", "#808080")
> > saddle_scale <- list(saddle_stops, saddle_greys)
> > saddle_eye <- list(x = 0.7, y = -2.4, z = 1.1)
> > saddle_camera <- list(eye = saddle_eye)
> > first_axis <- list(title = "First coordinate")
> > second_axis <- list(title = "Second coordinate")
> > value_axis <- list(title = "Value")
> > saddle_scene <- list(
> >   xaxis = first_axis,
> >   yaxis = second_axis,
> >   zaxis = value_axis,
> >   camera = saddle_camera,
> >   aspectmode = "cube"
> > )
> > saddle_legend <- list(orientation = "h")
> > path_dashes <- c("solid", "dash")
> >
> > saddle_widget <- plotly::plot_ly(colors = path_colors, height = 480) |>
> >   plotly::add_surface(
> >     x = saddle_x1,
> >     y = saddle_x2,
> >     z = saddle_matrix,
> >     colorscale = saddle_scale,
> >     showscale = FALSE,
> >     opacity = 0.7
> >   ) |>
> >   plotly::add_trace(
> >     data = iterates,
> >     x = ~x1,
> >     y = ~x2,
> >     z = ~value,
> >     color = ~method,
> >     linetype = ~method,
> >     linetypes = path_dashes,
> >     type = "scatter3d",
> >     mode = "lines+markers"
> >   ) |>
> >   plotly::layout(scene = saddle_scene, legend = saddle_legend)
> > saddle_alt <- knitr::opts_current$get("fig.alt")
> > htmltools::div(role = "img", "aria-label" = saddle_alt, saddle_widget)
> > ```
> >
> > Figure 4: The [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) of the function in [Example 5](#exm-shifted-newton), with the [iterates](optimization-newton.llms.md#def-iterate) in [Figure 3](#fig-shifted-newton) on it

> **NOTE:**
>
> **Theorem 4 (A large enough shift turns the Newton step into a descent direction)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ and $\mathbf{H}$ be the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) and [Hessian](vector-calculus-hessian.llms.md#def-hessian) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^{p}$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ be nonzero, let $\mathbf{H}$ be [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) with smallest [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $\lambda_{\min}$, and let the [shift](#def-shifted-newton-step) $\tau$ be nonnegative and greater than the negative of that eigenvalue, $\tau > -\lambda_{\min}$. Then $\mathbf{H} + \tau \mathbf{I}_{p}$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and the [shifted Newton step](#def-shifted-newton-step) is a [descent direction](optimization-gradient-descent.llms.md#def-descent-direction):
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}_\tau < 0 \tag{15}$$

> **NOTE:**
>
> *Proof*. Each [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $\lambda$ of $\mathbf{H}$ [gives the eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-diagonalization.html#thm-eigen-shift-power) $\lambda+ \tau$ of $\mathbf{H} + \tau \mathbf{I}_{p}$, with the same [eigenvector](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector), and the eigenvectors in the [eigendecomposition](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigendecomposition) of $\mathbf{H}$ give all of them. Every one is positive:
>
> $$\begin{aligned}
> \lambda+ \tau
> &\geq \lambda_{\min} + \tau
> && \text{(} \lambda_{\min} \text{ is the smallest)}
> \\
> &> 0
> && \text{(} \tau > -\lambda_{\min} \text{)}
> \end{aligned}
> \tag{16}$$
>
> A [symmetric matrix](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) whose eigenvalues are all positive is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#thm-definite-eigenvalues), and so is its [inverse](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#thm-pd-inverse). Therefore
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}_\tau
> &= -{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} {\mathopen{}\left(\mathbf{H} + \tau \mathbf{I}_{p}\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}
> && \text{(}\href{#def-shifted-newton-step}{\text{Definition~3}}\text{)}
> \\
> &< 0
> && \text{(the inverse is positive definite and } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\neq \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\text{)}
> \end{aligned}
> \tag{17}$$

# 4 Further reading

- Boyd and Vandenberghe [\[2\]](#ref-boyd2004convex), Section 9.5, proves that [damped Newton’s method](#def-damped-newton-method) [converges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) when the [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of the [Hessian](vector-calculus-hessian.llms.md#def-hessian) stay above a positive number and the Hessian does not change too fast.
- Nocedal and Wright [\[3\]](#ref-nocedal2006numerical), Section 3.4, compares ways to modify the [Hessian](vector-calculus-hessian.llms.md#def-hessian), including the [shift](#def-shifted-newton-step) used here.
- [Quasi-Newton methods](optimization-quasi-newton.llms.md) replace the Hessian altogether, with a [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) built from [gradients](vector-calculus-gradients.llms.md#def-vector-derivative).

# Definitions on this page

- [Definition 1 (Damped Newton’s method)](#def-damped-newton-method)
- [Definition 2 (Newton decrement)](#def-newton-decrement)
- [Definition 3 (Shifted Newton step)](#def-shifted-newton-step)

Back to top

## References

\[1\]

H. Zhou, “Optimization and multivariate calculus.” Lecture notes for Biostat 216, Mathematical Methods for Biostatistics, University of California, Los Angeles, 2024. Accessed: Oct. 05, 2026. \[Online\]. Available: <https://ucla-biostat-216.github.io/2024fall/slides/13-optim/13-optim.html>

\[2\]

S. Boyd and L. Vandenberghe, *Convex optimization*. Cambridge University Press, 2004. doi: [10.1017/CBO9780511804441](https://doi.org/10.1017/CBO9780511804441).

\[3\]

J. Nocedal and S. J. Wright, *Numerical optimization*, 2nd ed. in Springer series in operations research and financial engineering. Springer, 2006. doi: [10.1007/978-0-387-40065-5](https://doi.org/10.1007/978-0-387-40065-5).
