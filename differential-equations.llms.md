# Differential Equations and Stability

Code

Published

Last modified: 2026-12-24 07:36:42 (PST)

# 1 Describing change with a differential equation

> **NOTE:**
>
> **Exercise 1 (Check a formula against a rate of change)** Let $x(t) = 3 {\operatorname{exp}\mathopen{}\left\{-2t\right\}\mathclose{}}$ for $t \ge 0$.
>
> Show that at every time $t$ the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $x$ is $-2$ times its value.

> **NOTE:**
>
> *Solution 1* (Check a formula against a rate of change).
>
> $$\begin{aligned}
> \frac{d x(t)}{d t}
> &= -2 \cdot 3 {\operatorname{exp}\mathopen{}\left\{-2t\right\}\mathclose{}}
> && \text{(derivative of an exponential)}
> \\
> &= -2\,x(t)
> && \text{(definition of } x(t) \text{)}
> \end{aligned}
> \tag{1}$$

> **NOTE:**
>
> **Definition 1 (Autonomous differential equation)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}: \mathbb{R}^{p} \to \mathbb{R}^{p}$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). An **autonomous differential equation** for an unknown function $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ of time $t$ is an equation
>
> $$\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)\right)\mathclose{}
> \tag{2}$$
>
> [\[1\]](#ref-wikipedia_autonomous_system).

> **NOTE:**
>
> **Definition 2 (Solution of a differential equation)** A **solution** of the [differential equation](#def-differential-equation) $\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)\right)\mathclose{}$ is a [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) curve that satisfies the equation at every time from $0$ on:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}: [0, \infty) \to \mathbb{R}^{p},
> \qquad
> \frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)\right)\mathclose{}
> \quad \text{for every } t \ge 0.
> \tag{3}$$
>
> It starts at the [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(0)$.

> **NOTE:**
>
> **Definition 3 (Logistic equation)**  
>
> Let $x(t)$ be the size of a population at time $t$, as a [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of the size that its surroundings can sustain. The **logistic equation** is the [differential equation](#def-differential-equation)
>
> $$\frac{d x(t)}{d t} = x(t)\,\mathopen{}\left\{1 - x(t)\right\}\mathclose{}
> \tag{4}$$
>
> [\[2\]](#ref-wikipedia_logistic_function).

> **NOTE:**
>
> **Example 1 (Growth that slows as a population fills its space)**  
>
> The [logistic equation](#def-logistic-equation) has a [solution](#def-ode-solution) that starts at any $x_0 \ge 0$:
>
> $$x(t) = \frac{x_0}{x_0 + (1 - x_0) {\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}}.
> \tag{5}$$
>
> Its [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) is $x_0 \mathopen{}\left\{1 - {\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}\right\}\mathclose{} + {\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}$, which is positive at every time $t \ge 0$. At $t = 0$ the right side is $x_0 / \mathopen{}\left\{x_0 + (1 - x_0)\right\}\mathclose{} = x_0$. To check the [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate), differentiate with the [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule):
>
> $$\begin{aligned}
> \frac{d x(t)}{d t}
> &= \frac{x_0 (1 - x_0) {\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}}{\mathopen{}\left\{x_0 + (1 - x_0) {\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}\right\}\mathclose{}^2}
> && \text{(chain rule)}
> \\
> &= x(t) \cdot \frac{(1 - x_0) {\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}}{x_0 + (1 - x_0) {\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}}
> && \text{(}\href{#eq-logistic-solution}{\text{Equation~5}}\text{)}
> \\
> &= x(t)\,\mathopen{}\left\{1 - x(t)\right\}\mathclose{}
> && \text{(subtract }\href{#eq-logistic-solution}{\text{Equation~5}}\text{ from } 1 \text{)}
> \end{aligned}
> \tag{6}$$
>
> No other solution starts at $x_0$ [\[3\]](#ref-wikipedia_picard_lindelof).

> **NOTE:**
>
> **Example 2 (Some starting points have no solution)**  
>
> The [differential equation](#def-differential-equation) $\frac{d x(t)}{d t} = x(t)^2$ has no [solution](#def-ode-solution) that starts at $1$. Suppose, for a [contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction), that $x$ is one. Its [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) is never negative, so $x(t) \ge 1$ at every time $t$. Its [reciprocal](https://morrison-lab.github.io/mcs/chapters/sets.html#def-reciprocal) then has [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $-1$:
>
> $$\begin{aligned}
> \frac{d }{d t} \frac{1}{x(t)}
> &= -\frac{1}{x(t)^2} \frac{d x(t)}{d t}
> && \text{(chain rule)}
> \\
> &= -1.
> && \text{(differential equation)}
> \end{aligned}
> \tag{7}$$
>
> So $1 / x(t) = 1 - t$, which is $0$ at time $1$. But a reciprocal is never $0$.

# 2 Following a solution with Euler’s method

> **NOTE:**
>
> **Exercise 2 (Predict half a time unit ahead)**  
>
> A population follows the [logistic equation](#def-logistic-equation), and it starts at $x(0) = 0.1$.
>
> What does the [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) to $x$ at $t = 0$ predict for $x(0.5)$?

> **NOTE:**
>
> *Solution 2* (Predict half a time unit ahead).
>
> The [logistic equation](#def-logistic-equation) gives the [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) from the current size:
>
> $$0.1\,(1 - 0.1) = 0.09.
> \tag{8}$$
>
> So the [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) predicts
>
> $$x(0.5) \approx 0.1 + 0.5 \cdot 0.09 = 0.145.
> \tag{9}$$

> **NOTE:**
>
> **Definition 4 (Euler’s method)**  
>
> Let $\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)\right)\mathclose{}$ be a [differential equation](#def-differential-equation), let ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$ be a starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space), and let $s> 0$. **Euler’s method** with time step $s$ computes, for $k= 0, 1, 2, \ldots$,
>
> $${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k+ 1)}} \stackrel{\text{def}}{=}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k)}} + s\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k)}}\right)\mathclose{}
> \tag{10}$$
>
> [\[4\]](#ref-wikipedia_euler_method).

> **NOTE:**
>
> **Example 3 (Euler’s method on the logistic equation)** Each [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k)}}$ of [Euler’s method](#def-euler-method) approximates the [solution](#def-ode-solution) at time $ks$.
>
> [Figure 1](#fig-euler-method) follows the [logistic equation](#def-logistic-equation) from $x(0) = 0.1$ to time $8$, with time steps $s= 2$ and $s= 0.5$. At time $4$, [Equation 5](#eq-logistic-solution) gives the exact value
>
> $$x(4) = \frac{0.1}{0.1 + 0.9 {\operatorname{exp}\mathopen{}\left\{-4\right\}\mathclose{}}} \approx 0.858.
> \tag{11}$$
>
> Euler’s method gives $0.683$ with $s= 2$ and $0.845$ with $s= 0.5$: the shorter time step stays closer to the solution. The longer one also passes $1$ by time $6$, which the solution from $x(0) = 0.1$ never does.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > eu_steps_pf <- c(0.5, 2)
> > eu_runs_pf <- purrr::map(eu_steps_pf, \(step) {
> >   count <- 8 / step
> >   indices <- seq_len(count)
> >   size <- purrr::accumulate(
> >     indices,
> >     \(previous, index) previous + step * previous * (1 - previous),
> >     .init = 0.1
> >   )
> >   times <- step * (0:count)
> >   name <- paste("Step", step)
> >   tibble::tibble(time = times, size = size, method = name)
> > })
> > eu_runs_pf <- purrr::list_rbind(eu_runs_pf)
> > eu_names_pf <- c("Exact", "Step 0.5", "Step 2")
> > eu_colours_pf <- c("black", "#0072B2", "#D55E00")
> > eu_shapes_pf <- c(NA, 16, 17)
> > eu_time_pf <- seq(0, 8, by = 0.05)
> > eu_exact_pf <- tibble::tibble(
> >   time = eu_time_pf,
> >   size = 0.1 / (0.1 + 0.9 * exp(-time)),
> >   method = "Exact"
> > )
> > eu_data_pf <- dplyr::bind_rows(eu_exact_pf, eu_runs_pf)
> > eu_data_pf$method <- factor(eu_data_pf$method, levels = eu_names_pf)
> > eu_data_pf <- labelled::set_variable_labels(
> >   eu_data_pf,
> >   time = "Time",
> >   size = "Population (fraction of sustainable size)",
> >   method = "Method"
> > )
> > eu_data_pf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = time, y = size, colour = method, shape = method) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point(na.rm = TRUE) +
> >   ggplot2::scale_colour_manual(values = eu_colours_pf) +
> >   ggplot2::scale_shape_manual(values = eu_shapes_pf) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> >
> > def eu_run_pf(step):
> >     time = np.arange(0.0, 8 + step, step)
> >     size = np.empty_like(time)
> >     size[0] = 0.1
> >     count = len(time)
> >     for k in range(1, count):
> >         previous = size[k - 1]
> >         size[k] = previous + step * previous * (1 - previous)
> >     return time, size
> >
> >
> > eu_time_pf = np.linspace(0, 8, 161)
> > eu_exact_pf = 0.1 / (0.1 + 0.9 * np.exp(-eu_time_pf))
> > eu_styles_pf = [(0.5, "#0072B2", "o"), (2, "#D55E00", "^")]
> > fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
> > ax.plot(eu_time_pf, eu_exact_pf, color="black", label="Exact")
> > for step, color, marker in eu_styles_pf:
> >     time, size = eu_run_pf(step)
> >     ax.plot(time, size, color=color, marker=marker, label=f"Step {step}")
> > ax.set_xlabel("Time")
> > ax.set_ylabel("Population (fraction of sustainable size)")
> > ax.legend(title="Method")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Line plot of population against time from 0 to 8. A black S-shaped curve, the exact solution, rises from 0.1 to nearly 1. Blue dots joined by lines, for a time step of 0.5, run just below the curve until time 4, and just above it afterward. Orange triangles joined by lines, for a time step of 2, run below the curve until time 4, rise above 1 at time 6, and drop back to 0.86 at time 8.](differential-equations_files/figure-html/euler-method-plot-r-1.png)](differential-equations_files/figure-html/euler-method-plot-r-1.png "Figure 1: The logistic equation from x(0) = 0.1: the exact solution, and Euler’s method with two time steps.")
> >
> > ## Python
> >
> > [![Line plot of population against time from 0 to 8. A black S-shaped curve, the exact solution, rises from 0.1 to nearly 1. Blue dots joined by lines, for a time step of 0.5, run just below the curve until time 4, and just above it afterward. Orange triangles joined by lines, for a time step of 2, run below the curve until time 4, rise above 1 at time 6, and drop back to 0.86 at time 8.](differential-equations_files/figure-html/euler-method-plot-python-1.png)](differential-equations_files/figure-html/euler-method-plot-python-1.png "Figure 1: The logistic equation from x(0) = 0.1: the exact solution, and Euler’s method with two time steps.")
> >
> > Figure 1: The [logistic equation](#def-logistic-equation) from $x(0) = 0.1$: the exact [solution](#def-ode-solution), and [Euler’s method](#def-euler-method) with two time steps.

> **NOTE:**
>
> *Remark 1* (Gradient descent is Euler’s method for the gradient flow). [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$ updates ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k+ 1)}} = {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k)}} - s\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(k)}}\right)\mathclose{}$. This update is [Euler’s method](#def-euler-method) with time step $s$ for the [gradient flow](optimization-gradient-descent.llms.md#def-gradient-flow) equation, whose right-hand side is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{} = -\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}$.

# 3 Finding equilibria and testing their stability

> **NOTE:**
>
> **Exercise 3 (Find the sizes where a population stops changing)** In the [logistic equation](#def-logistic-equation), a population of size $x \ge 0$ has [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) $x\,(1 - x)$.
>
> What is the sign of the rate of change at each size $x \ge 0$?

> **NOTE:**
>
> *Solution 3* (Find the sizes where a population stops changing). The [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) $x\,(1 - x)$ is a product, so its sign comes from its two factors.
>
> - At $x = 0$ and at $x = 1$ one factor is zero, so the population stays the same.
> - For $x \in (0, 1)$ both factors are positive, so the population grows.
> - For $x > 1$ the second factor is negative, so the population shrinks.

> **NOTE:**
>
> **Definition 5 (Equilibrium)**  
>
> An **equilibrium** of the [differential equation](#def-differential-equation) $\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)\right)\mathclose{}$ is a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* \in \mathbb{R}^{p}$ where the [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) is zero,
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right)\mathclose{} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}
> \tag{12}$$
>
> [\[5\]](#ref-wikipedia_equilibrium_point).

> **NOTE:**
>
> **Example 4 (Equilibria of the logistic equation)** By [Exercise 3](#exr-logistic-rest), the [equilibria](#def-equilibrium) of the [logistic equation](#def-logistic-equation) are $0$ and $1$. A population that starts at either one stays there. [Figure 2](#fig-stability-one-variable) marks both, and shows which way a population between or outside them moves.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > st_size_pf <- seq(-0.3, 1.4, by = 0.01)
> > st_curve_pf <- tibble::tibble(size = st_size_pf, rate = size * (1 - size))
> > st_curve_pf <- labelled::set_variable_labels(
> >   st_curve_pf,
> >   size = "Size x",
> >   rate = "Rate of change g(x)"
> > )
> > st_from_pf <- c(-0.05, 0.3, 0.55, 1.3)
> > st_to_pf <- c(-0.25, 0.45, 0.7, 1.1)
> > st_arrows_pf <- tibble::tibble(from = st_from_pf, to = st_to_pf)
> > st_fills_pf <- c("white", "black")
> > st_points_pf <- tibble::tibble(size = 0:1, rate = 0)
> > st_head_pf <- grid::unit(0.1, "inches")
> > st_arrow_pf <- grid::arrow(length = st_head_pf)
> > st_curve_pf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = size, y = rate) +
> >   ggplot2::geom_hline(yintercept = 0) +
> >   ggplot2::geom_line(colour = "#0072B2") +
> >   ggplot2::geom_segment(
> >     data = st_arrows_pf,
> >     mapping = ggplot2::aes(x = from, xend = to, y = 0, yend = 0),
> >     arrow = st_arrow_pf,
> >     colour = "#D55E00",
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_point(
> >     data = st_points_pf,
> >     shape = 21,
> >     size = 4,
> >     fill = st_fills_pf
> >   )
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > st_size_pf = np.linspace(-0.3, 1.4, 171)
> > st_rate_pf = st_size_pf * (1 - st_size_pf)
> > st_arrows_pf = [(-0.05, -0.25), (0.3, 0.45), (0.55, 0.7), (1.3, 1.1)]
> > fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
> > ax.axhline(0, color="black", linewidth=0.8)
> > ax.plot(st_size_pf, st_rate_pf, color="#0072B2")
> > st_style_pf = {"arrowstyle": "->", "color": "#D55E00", "linewidth": 2}
> > for start, end in st_arrows_pf:
> >     ax.annotate("", xy=(end, 0), xytext=(start, 0), arrowprops=st_style_pf)
> > for size, fill in [(0, "white"), (1, "black")]:
> >     ax.plot(size, 0, "o", color="black", markerfacecolor=fill, markersize=9)
> > ax.set_xlabel("Size x")
> > ax.set_ylabel("Rate of change g(x)")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A downward parabola of rate of change against size, from -0.3 to 1.4. It crosses zero at size 0, marked with an open circle, and at size 1, marked with a filled circle. Arrows on the horizontal axis point left below 0, right between 0 and 1, and left above 1.](differential-equations_files/figure-html/stability-one-variable-plot-r-3.png)](differential-equations_files/figure-html/stability-one-variable-plot-r-3.png "Figure 2: The rate of change in the logistic equation. The arrows show which way a solution moves: away from 0 (open circle), and toward 1 (filled circle).")
> >
> > ## Python
> >
> > [![A downward parabola of rate of change against size, from -0.3 to 1.4. It crosses zero at size 0, marked with an open circle, and at size 1, marked with a filled circle. Arrows on the horizontal axis point left below 0, right between 0 and 1, and left above 1.](differential-equations_files/figure-html/stability-one-variable-plot-python-1.png)](differential-equations_files/figure-html/stability-one-variable-plot-python-1.png "Figure 2: The rate of change in the logistic equation. The arrows show which way a solution moves: away from 0 (open circle), and toward 1 (filled circle).")
> >
> > Figure 2: The [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) in the [logistic equation](#def-logistic-equation). The arrows show which way a [solution](#def-ode-solution) moves: away from $0$ (open [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle)), and toward $1$ (filled circle).

> **NOTE:**
>
> **Definition 6 (Stable equilibrium)** An [equilibrium](#def-equilibrium) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ of a [differential equation](#def-differential-equation) is **stable** if for every radius $\varepsilon> 0$ there is a radius $\delta> 0$ such that a [solution](#def-ode-solution) starts at every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the [ball](vector-calculus-hessian.llms.md#def-ball) ${B_{\delta}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right)\mathclose{}}$, and every solution $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ that starts there satisfies, at every time $t \ge 0$,
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) \in {B_{\varepsilon}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right)\mathclose{}}
> \tag{13}$$
>
> [\[6\]](#ref-wikipedia_lyapunov_stability).

> **NOTE:**
>
> **Example 5 (A population leaves zero)**  
>
> The [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) in [Equation 5](#eq-logistic-solution) goes to $x_0$ as $t$ grows, so that [solution](#def-ode-solution) goes to $1$ from every $x_0 > 0$. Therefore the [equilibrium](#def-equilibrium) $0$ of the [logistic equation](#def-logistic-equation) is not [stable](#def-stable-equilibrium). However small the starting radius $\delta\in (0, 1)$ is, that solution goes to $1$ from $x_0 = \delta/ 2$, so it does not stay within $\varepsilon= 1/2$ of $0$.

> **NOTE:**
>
> **Definition 7 (Asymptotically stable equilibrium)** An [equilibrium](#def-equilibrium) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ of a [differential equation](#def-differential-equation) is **asymptotically stable** if it is [stable](#def-stable-equilibrium) and there is a radius $\delta> 0$ such that every [solution](#def-ode-solution) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ that starts in the [ball](vector-calculus-hessian.llms.md#def-ball) ${B_{\delta}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right)\mathclose{}}$ satisfies
>
> $$\lim_{t \to \infty} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*
> \tag{14}$$
>
> [\[6\]](#ref-wikipedia_lyapunov_stability).

> **NOTE:**
>
> **Example 6 (A quantity that decays to zero)**  
>
> Zero is an [equilibrium](#def-equilibrium) of the [differential equation](#def-differential-equation) $\frac{d x(t)}{d t} = -2\,x(t)$. For any [solution](#def-ode-solution) $x$, the product ${\operatorname{exp}\mathopen{}\left\{2t\right\}\mathclose{}} x(t)$ is [constant](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant):
>
> $$\begin{aligned}
> \frac{d }{d t} \mathopen{}\left\{{\operatorname{exp}\mathopen{}\left\{2t\right\}\mathclose{}} x(t)\right\}\mathclose{}
> &= {\operatorname{exp}\mathopen{}\left\{2t\right\}\mathclose{}} \mathopen{}\left\{2\,x(t) + \frac{d x(t)}{d t}\right\}\mathclose{}
> && \text{(product rule)}
> \\
> &= 0.
> && \text{(differential equation)}
> \end{aligned}
> \tag{15}$$
>
> So the solution that starts at $x_0$ is
>
> $$x(t) = x_0 {\operatorname{exp}\mathopen{}\left\{-2t\right\}\mathclose{}}.
> \tag{16}$$
>
> The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $x_0 {\operatorname{exp}\mathopen{}\left\{-2t\right\}\mathclose{}}$ is $-2 x_0 {\operatorname{exp}\mathopen{}\left\{-2t\right\}\mathclose{}}$, which is $-2\,x(t)$, so it is a solution for every $x_0$.
>
> It is never farther from $0$ than $x_0$ is, so $0$ is [stable](#def-stable-equilibrium), with $\delta= \varepsilon$. It also goes to $0$ as $t$ grows, so $0$ is [asymptotically stable](#def-asymptotically-stable-equilibrium).

> **NOTE:**
>
> **Exercise 4 (Read stability from a derivative)**  
>
> In the [logistic equation](#def-logistic-equation), a population of size $x$ has [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) $g(x) = x\,(1 - x)$. Near an [equilibrium](#def-equilibrium) $x^*$, the [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) to $g$ gives $g(x) \approx g'(x^*)\,(x - x^*)$.
>
> What does the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(x^*)$ at each equilibrium say about which way a nearby population moves?

> **NOTE:**
>
> *Solution 4* (Read stability from a derivative). Since $g(x) = x - x^2$, its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is
>
> $$g'(x) = 1 - 2x.
> \tag{17}$$
>
> - Near $0$, $g'(0) = 1$, so $g(x) \approx x$. This [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) is positive above $0$ and negative below it, so the population moves away from $0$ on both sides.
> - Near $1$, $g'(1) = -1$, so $g(x) \approx -(x - 1)$. This rate of change is negative above $1$ and positive below it, so the population moves toward $1$ from both sides.

> **NOTE:**
>
> **Lemma 1 (A curve is within an exponentially shrinking distance of zero when its squared length falls in proportion to itself)**  
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}: [0, \infty) \to \mathbb{R}^{p}$ be a [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) curve whose starting [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(0)\right\rVert\mathclose{}$ is less than a positive number $r$, and let $m$ be a positive number. Suppose that at every time $t$ when the length of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)$ is at most $r$, the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the length falls at least in [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to itself:
>
> $$\frac{d }{d t} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)\right\rVert\mathclose{}}^2 \le -2 m {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)\right\rVert\mathclose{}}^2.
> \tag{18}$$
>
> Then the length of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)$ is at most an exponentially shrinking multiple of its starting length:
>
> $$\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)\right\rVert\mathclose{} \le {\operatorname{exp}\mathopen{}\left\{-m t\right\}\mathclose{}} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(0)\right\rVert\mathclose{}
> \quad \text{for every } t \ge 0.
> \tag{19}$$

> **NOTE:**
>
> *Proof*. **The curve stays within** $r$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. Suppose, for a [contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction), that the [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)$ reaches $r$. A [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) curve is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), so there is a first time $T$ when the length equals $r$. Up to time $T$ the length is at most $r$, so by [Equation 18](#eq-distance-decay-rate) the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is never positive, and the length does not increase. Therefore $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(T)\right\rVert\mathclose{}$ is at most $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(0)\right\rVert\mathclose{}$, which is less than $r$. But the length equals $r$ at time $T$. So it stays below $r$ at every time.
>
> **The length shrinks exponentially.** So [Equation 18](#eq-distance-decay-rate) holds at every time $t \ge 0$. Multiply the squared length by ${\operatorname{exp}\mathopen{}\left\{2mt\right\}\mathclose{}}$. The derivative of the result is never positive, so the result does not increase:
>
> $$\begin{aligned}
> \frac{d }{d t} \mathopen{}\left\{{\operatorname{exp}\mathopen{}\left\{2mt\right\}\mathclose{}} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)\right\rVert\mathclose{}}^2\right\}\mathclose{}
> &= {\operatorname{exp}\mathopen{}\left\{2mt\right\}\mathclose{}} \mathopen{}\left\{2m {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)\right\rVert\mathclose{}}^2 + \frac{d }{d t} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)\right\rVert\mathclose{}}^2\right\}\mathclose{}
> && \text{(product rule)}
> \\
> &\le 0
> && \text{(}\href{#eq-distance-decay-rate}{\text{Equation~18}}\text{)}
> \end{aligned}
> \tag{20}$$
>
> So its value at time $t$ is at most its value at time $0$:
>
> $${\operatorname{exp}\mathopen{}\left\{2mt\right\}\mathclose{}} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)\right\rVert\mathclose{}}^2 \le {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(0)\right\rVert\mathclose{}}^2.
> \tag{21}$$
>
> Dividing by ${\operatorname{exp}\mathopen{}\left\{2mt\right\}\mathclose{}}$ and taking [square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) gives [Equation 19](#eq-distance-decay).

> **NOTE:**
>
> **Theorem 1 (An equilibrium in one variable is asymptotically stable when the derivative there is negative)**  
>
> Let $x^*$ be an [equilibrium](#def-equilibrium) of $\frac{d x(t)}{d t} = g\mathopen{}\left(x(t)\right)\mathclose{}$, where $g : \mathbb{R}\to \mathbb{R}$ is [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $x^*$. Suppose that a [solution](#def-ode-solution) starts at every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) close enough to $x^*$. If the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(x^*)$ is negative, then $x^*$ is [asymptotically stable](#def-asymptotically-stable-equilibrium): every solution $x$ that starts close enough to $x^*$ satisfies
>
> $$\lim_{t \to \infty} x(t) = x^*.
> \tag{22}$$

> **NOTE:**
>
> *Proof*. Let $u(t) \stackrel{\text{def}}{=}x(t) - x^*$ for a [solution](#def-ode-solution) $x$. Its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) changes at the [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate)
>
> $$\begin{aligned}
> \frac{d }{d t} u(t)^2
> &= 2\,u(t) \frac{d u(t)}{d t}
> && \text{(chain rule)}
> \\
> &= 2\,u(t)\,g\mathopen{}\left(x^* + u(t)\right)\mathclose{}.
> && \text{(differential equation)}
> \end{aligned}
> \tag{23}$$
>
> Since $g(x^*) = 0$, the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $g$ at $x^*$ is
>
> $$g'(x^*) = \lim_{u \to 0} \frac{g(x^* + u)}{u}.
> \tag{24}$$
>
> Let $m \stackrel{\text{def}}{=}-g'(x^*) / 2$, a positive number. The [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) is $-2m$, which is below $-m$, so there is a radius $r > 0$ such that a solution starts at every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) closer than $r$ to $x^*$, and, for every nonzero $u \in [-r, r]$,
>
> $$\frac{g(x^* + u)}{u} \le -m.
> \tag{25}$$
>
> So at every time when $u(t) \in [-r, r]$, where both sides are $0$ if $u(t) = 0$,
>
> $$\begin{aligned}
> \frac{d }{d t} u(t)^2
> &= 2\,u(t)\,g\mathopen{}\left(x^* + u(t)\right)\mathclose{}
> && \text{(}\href{#eq-stability-one-variable-square}{\text{Equation~23}}\text{)}
> \\
> &\le -2m\,u(t)^2.
> && \text{(multiply }\href{#eq-stability-one-variable-ratio}{\text{Equation~25}}\text{ by } 2u(t)^2 \text{)}
> \end{aligned}
> \tag{26}$$
>
> By [Lemma 1](#lem-distance-decay), every such solution that starts closer than $r$ to $x^*$ then satisfies
>
> $$\mathopen{}\left|u(t)\right|\mathclose{} \le {\operatorname{exp}\mathopen{}\left\{-mt\right\}\mathclose{}} \mathopen{}\left|u(0)\right|\mathclose{}.
> \tag{27}$$
>
> So $x^*$ is [stable](#def-stable-equilibrium): for a radius $\varepsilon> 0$, take $\delta= \min\mathopen{}\left\{\varepsilon, r\right\}\mathclose{}$. The right side of [Equation 27](#eq-stability-one-variable-bound) also goes to $0$ as $t$ grows, so $x^*$ is [asymptotically stable](#def-asymptotically-stable-equilibrium).

> **NOTE:**
>
> **Theorem 2 (No other solution is near an equilibrium in one variable forever when the derivative there is positive)** Let $x^*$ be an [equilibrium](#def-equilibrium) of $\frac{d x(t)}{d t} = g\mathopen{}\left(x(t)\right)\mathclose{}$, where $g : \mathbb{R}\to \mathbb{R}$ is [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $x^*$. If the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(x^*)$ is positive, then there is a radius $r > 0$ such that every [solution](#def-ode-solution) $x$ with $x(0) \ne x^*$ is farther than $r$ from $x^*$ at some time $t$:
>
> $$\mathopen{}\left|x(t) - x^*\right|\mathclose{} > r.
> \tag{28}$$

> **NOTE:**
>
> *Proof*. Let $m \stackrel{\text{def}}{=}g'(x^*) / 2$, a positive number. Since $g(x^*) = 0$, the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $g(x^* + u) / u$ goes to $g'(x^*) = 2m$ as $u$ goes to $0$. So there is a radius $r > 0$ such that, for every nonzero $u \in [-r, r]$,
>
> $$\frac{g(x^* + u)}{u} \ge m.
> \tag{29}$$
>
> Let $x$ be a [solution](#def-ode-solution) that starts at another [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space), and let $u(t) \stackrel{\text{def}}{=}x(t) - x^*$. Suppose, for a [contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction), that $u(t) \in [-r, r]$ at every time $t \ge 0$. Then its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) grows at least in [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to itself, where both sides of the last step are $0$ if $u(t) = 0$:
>
> $$\begin{aligned}
> \frac{d }{d t} u(t)^2
> &= 2\,u(t) \frac{d u(t)}{d t}
> && \text{(chain rule)}
> \\
> &= 2\,u(t)\,g\mathopen{}\left(x^* + u(t)\right)\mathclose{}
> && \text{(differential equation)}
> \\
> &\ge 2m\,u(t)^2.
> && \text{(multiply }\href{#eq-instability-one-variable-ratio}{\text{Equation~29}}\text{ by } 2u(t)^2 \text{)}
> \end{aligned}
> \tag{30}$$
>
> So the product ${\operatorname{exp}\mathopen{}\left\{-2mt\right\}\mathclose{}} u(t)^2$ does not decrease:
>
> $$\begin{aligned}
> \frac{d }{d t} \mathopen{}\left\{{\operatorname{exp}\mathopen{}\left\{-2mt\right\}\mathclose{}} u(t)^2\right\}\mathclose{}
> &= {\operatorname{exp}\mathopen{}\left\{-2mt\right\}\mathclose{}} \mathopen{}\left\{\frac{d }{d t} u(t)^2 - 2m\,u(t)^2\right\}\mathclose{}
> && \text{(product rule)}
> \\
> &\ge 0.
> && \text{(}\href{#eq-instability-one-variable-growth}{\text{Equation~30}}\text{)}
> \end{aligned}
> \tag{31}$$
>
> Its value at time $t$ is therefore at least its value at time $0$:
>
> $$u(t)^2 \ge {\operatorname{exp}\mathopen{}\left\{2mt\right\}\mathclose{}} u(0)^2.
> \tag{32}$$
>
> Since $u(0) \ne 0$, the right side grows past $r^2$, which contradicts $u(t) \in [-r, r]$.

> **NOTE:**
>
> **Example 7 (The logistic equation has one stable equilibrium)** By [Exercise 4](#exr-logistic-slopes), the [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) $g(x) = x\,(1 - x)$ has [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $1$ at $0$ and $-1$ at $1$. A [solution](#def-ode-solution) starts at every nonnegative size, by [Example 1](#exm-logistic-equation), and the derivative is negative at $1$, so by [Theorem 1](#thm-stability-one-variable) the [equilibrium](#def-equilibrium) $1$ of the [logistic equation](#def-logistic-equation) is [asymptotically stable](#def-asymptotically-stable-equilibrium). It is positive at $0$, so by [Theorem 2](#thm-instability-one-variable) there is a radius $r > 0$ such that every solution that starts at a size other than $0$ is farther than $r$ from $0$ at some time. The arrows in [Figure 2](#fig-stability-one-variable) show the same motion.

# 4 Solving linear systems with eigenvectors

> **NOTE:**
>
> **Exercise 5 (Solve a system one eigenvector at a time)** Let $\mathbf{A}= \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$, which has [eigenvectors](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1 = {\mathopen{}\left(1, 1\right)\mathclose{}}^{\top}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_2 = {\mathopen{}\left(1, -1\right)\mathclose{}}^{\top}$.
>
> For the [differential equation](#def-differential-equation) $\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)$, which [solution](#def-ode-solution) starts at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(0) = {\mathopen{}\left(2, 0\right)\mathclose{}}^{\top}$?

> **NOTE:**
>
> *Solution 5* (Solve a system one eigenvector at a time).
>
> - $\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1 = {\mathopen{}\left(-1, -1\right)\mathclose{}}^{\top} = -\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1$, so the [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1$ is $-1$. The curve ${\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1$ then has [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) $-{\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1 = \mathbf{A}\mathopen{}\left\{{\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1\right\}\mathclose{}$, so it is a [solution](#def-ode-solution).
> - $\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_2 = {\mathopen{}\left(-3, 3\right)\mathclose{}}^{\top} = -3 \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_2$, so the eigenvalue of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_2$ is $-3$. In the same way, ${\operatorname{exp}\mathopen{}\left\{-3t\right\}\mathclose{}}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_2$ is a solution.
>
> The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of these two curves is a solution too, because the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of a sum is the sum of the derivatives, and $\mathbf{A}$ times a sum is the sum of the products. Since ${\mathopen{}\left(2, 0\right)\mathclose{}}^{\top} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_2$, one solution from there is
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) = {\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1 + {\operatorname{exp}\mathopen{}\left\{-3t\right\}\mathclose{}}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_2.
> \tag{33}$$

> **NOTE:**
>
> **Definition 8 (Linear dynamical system)**  
>
> Let $\mathbf{A}$ be a $p\times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix). A **linear dynamical system** is a [differential equation](#def-differential-equation) whose [rate](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) is $\mathbf{A}$ times the current [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) [\[7\]](#ref-wikipedia_linear_dynamical_system):
>
> $$\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)
> \tag{34}$$

> **NOTE:**
>
> **Theorem 3 (With a basis of real eigenvectors, the solution of a linear dynamical system is a sum of eigenvectors, each multiplied by an exponential of its eigenvalue)**  
>
> Let $\mathbf{A}$ be a $p\times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent) [real](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) [eigenvectors](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{p}$ and [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $\lambda_1, \ldots, \lambda_{p}$. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(0) = \sum_{i=1}^pc_{i} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}$ be a starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space). The [linear dynamical system](#def-linear-dynamical-system) $\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)$ has exactly one [solution](#def-ode-solution) that starts there. It is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the starting terms, each multiplied by the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of its eigenvalue times $t$:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) = \sum_{i=1}^pc_{i}\,{\operatorname{exp}\mathopen{}\left\{\lambda_{i} t\right\}\mathclose{}}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}.
> \tag{35}$$

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ be a [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) curve in $\mathbb{R}^{p}$. The $p$ [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent) [eigenvectors](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) form a [basis](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-basis) of $\mathbb{R}^{p}$, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) = \sum_{i=1}^py_{i}(t)\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}$ for unique differentiable [coordinates](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-coordinates) $y_{i}(t)$. The two sides of the [differential equation](#def-differential-equation) are then
>
> $$\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \sum_{i=1}^p\frac{d y_{i}(t)}{d t}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}
> \tag{36}$$
>
> and
>
> $$\begin{aligned}
> \mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)
> &= \mathbf{A}\sum_{i=1}^py_{i}(t)\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}
> && \text{(expand } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) \text{)}
> \\
> &= \sum_{i=1}^py_{i}(t)\,\mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}
> && \text{(linearity)}
> \\
> &= \sum_{i=1}^p\lambda_{i}\,y_{i}(t)\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}.
> && \text{(eigenvectors)}
> \end{aligned}
> \tag{37}$$
>
> These coordinates are unique, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is a [solution](#def-ode-solution) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) for every $i$
>
> $$\frac{d y_{i}(t)}{d t} = \lambda_{i}\,y_{i}(t).
> \tag{38}$$
>
> The function $y_{i}(t) = c_{i}\,{\operatorname{exp}\mathopen{}\left\{\lambda_{i} t\right\}\mathclose{}}$ satisfies [Equation 38](#eq-linear-system-coordinate) and starts at $c_{i}$. No other function does both, because [Equation 38](#eq-linear-system-coordinate) makes the product ${\operatorname{exp}\mathopen{}\left\{-\lambda_{i} t\right\}\mathclose{}}\,y_{i}(t)$ [constant](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant):
>
> $$\begin{aligned}
> \frac{d }{d t} \mathopen{}\left\{{\operatorname{exp}\mathopen{}\left\{-\lambda_{i} t\right\}\mathclose{}} y_{i}(t)\right\}\mathclose{}
> &= {\operatorname{exp}\mathopen{}\left\{-\lambda_{i} t\right\}\mathclose{}} \frac{d y_{i}(t)}{d t} + y_{i}(t) \frac{d }{d t} {\operatorname{exp}\mathopen{}\left\{-\lambda_{i} t\right\}\mathclose{}}
> && \text{(product rule)}
> \\
> &= {\operatorname{exp}\mathopen{}\left\{-\lambda_{i} t\right\}\mathclose{}} \frac{d y_{i}(t)}{d t} - \lambda_{i} {\operatorname{exp}\mathopen{}\left\{-\lambda_{i} t\right\}\mathclose{}} y_{i}(t)
> && \text{(chain rule)}
> \\
> &= {\operatorname{exp}\mathopen{}\left\{-\lambda_{i} t\right\}\mathclose{}} \mathopen{}\left\{\frac{d y_{i}(t)}{d t} - \lambda_{i} y_{i}(t)\right\}\mathclose{}
> && \text{(factor)}
> \\
> &= 0
> && \text{(}\href{#eq-linear-system-coordinate}{\text{Equation~38}}\text{)}
> \end{aligned}
> \tag{39}$$
>
> A constant product keeps its starting value:
>
> $${\operatorname{exp}\mathopen{}\left\{-\lambda_{i} t\right\}\mathclose{}}\,y_{i}(t) = y_{i}(0) = c_{i}.
> \tag{40}$$
>
> Solving for the coordinate gives the function above, so it is the only one.

> **NOTE:**
>
> **Theorem 4 (With a basis of real eigenvectors, zero is asymptotically stable exactly when every eigenvalue is negative)** Let $\mathbf{A}$ be a $p\times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent) [real](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) [eigenvectors](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{p}$ and [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $\lambda_1, \ldots, \lambda_{p}$. The [equilibrium](#def-equilibrium) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ of the [linear dynamical system](#def-linear-dynamical-system) $\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \mathbf{A}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)$ is [asymptotically stable](#def-asymptotically-stable-equilibrium) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) every eigenvalue is negative. When they all are, every [solution](#def-ode-solution) goes to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, wherever it starts:
>
> $$\lim_{t \to \infty} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}.
> \tag{41}$$

> **NOTE:**
>
> *Proof*. **Negative [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue).** Suppose that every $\lambda_{i}$ is negative. Let $\mathbf{P}$ be the [invertible matrix](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-invertible-matrix) with [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{p}$. The [coordinates](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-coordinates) of the starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) form the [vector](https://morrison-lab.github.io/lads/#def-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}= {\mathopen{}\left(\mathbf{P}\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(0)$. Let $K$ be the largest [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) among the [rows of](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) ${\mathopen{}\left(\mathbf{P}\right)\mathclose{}}^{-1}$. Each $c_{i}$ is the [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) of one of them with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(0)$, so by the [Cauchy–Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz), for every $i$,
>
> $$\mathopen{}\left|c_{i}\right|\mathclose{} \le K \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(0)\right\rVert\mathclose{}.
> \tag{42}$$
>
> By [Theorem 3](#thm-linear-system-solution), a [solution](#def-ode-solution) starts at every point. Its length satisfies
>
> $$\begin{aligned}
> \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)\right\rVert\mathclose{}
> &= \mathopen{}\left\lVert\sum_{i=1}^pc_{i}\,{\operatorname{exp}\mathopen{}\left\{\lambda_{i} t\right\}\mathclose{}}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}\right\rVert\mathclose{}
> && \text{(}\href{#eq-linear-system-solution}{\text{Equation~35}}\text{)}
> \\
> &\le \sum_{i=1}^p\mathopen{}\left\lVert c_{i}\,{\operatorname{exp}\mathopen{}\left\{\lambda_{i} t\right\}\mathclose{}}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}\right\rVert\mathclose{}
> && \text{(triangle inequality)}
> \\
> &= \sum_{i=1}^p\mathopen{}\left|c_{i}\right|\mathclose{}\,{\operatorname{exp}\mathopen{}\left\{\lambda_{i} t\right\}\mathclose{}}\,\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}\right\rVert\mathclose{}
> && \text{(length of a scalar multiple)}
> \\
> &\le K \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(0)\right\rVert\mathclose{} \sum_{i=1}^p{\operatorname{exp}\mathopen{}\left\{\lambda_{i} t\right\}\mathclose{}}\,\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}\right\rVert\mathclose{}.
> && \text{(}\href{#eq-linear-stability-coordinate}{\text{Equation~42}}\text{)}
> \end{aligned}
> \tag{43}$$
>
> Each ${\operatorname{exp}\mathopen{}\left\{\lambda_{i} t\right\}\mathclose{}}$ goes to $0$ as $t$ grows, so every solution goes to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. Each is also at most $1$, so $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)\right\rVert\mathclose{} \le M \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(0)\right\rVert\mathclose{}$ with $M \stackrel{\text{def}}{=}K \sum_{i=1}^p\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}\right\rVert\mathclose{}$. So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ is [stable](#def-stable-equilibrium): for a radius $\varepsilon> 0$, take $\delta= \varepsilon/ M$.
>
> **An eigenvalue that is not negative.** Suppose that $\lambda_{i} \ge 0$ for some $i$, and let $c > 0$. By [Theorem 3](#thm-linear-system-solution), the solution from $c \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}$ is $c\,{\operatorname{exp}\mathopen{}\left\{\lambda_{i} t\right\}\mathclose{}}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}$. Its length is at least $c \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_{i}\right\rVert\mathclose{}$ at every $t \ge 0$, so it does not go to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. Since $c$ can be as small as we like, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ is not [asymptotically stable](#def-asymptotically-stable-equilibrium).

> **NOTE:**
>
> **Example 8 (One system settles and one escapes)** By [Solution 5](#sol-linear-system), $\begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$ has [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $-1$ and $-3$. Both are negative, so by [Theorem 4](#thm-linear-stability) every [solution](#def-ode-solution) goes to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$.
>
> The [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ has the same [eigenvectors](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector). The eigenvalue is $3$ for ${\mathopen{}\left(1, 1\right)\mathclose{}}^{\top}$ and $-1$ for ${\mathopen{}\left(1, -1\right)\mathclose{}}^{\top}$. One is positive, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ is not [asymptotically stable](#def-asymptotically-stable-equilibrium). Only the curves that start on the line through $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and ${\mathopen{}\left(1, -1\right)\mathclose{}}^{\top}$ go to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. [Figure 3](#fig-linear-stability) draws both systems.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > ls_angles_pf <- (0:11) * pi / 6 + pi / 12
> > ls_systems_pf <- tibble::tribble(
> >   ~system, ~rate_up, ~rate_down,
> >   "Eigenvalues -1 and -3", -1, -3,
> >   "Eigenvalues 3 and -1", 3, -1
> > )
> > ls_time_pf <- seq(0, 4, by = 0.01)
> > ls_paths_pf <- ls_systems_pf |>
> >   tidyr::expand_grid(angle = ls_angles_pf) |>
> >   tidyr::expand_grid(time = ls_time_pf) |>
> >   dplyr::mutate(
> >     up = (cos(angle) + sin(angle)) * exp(rate_up * time),
> >     down = (cos(angle) - sin(angle)) * exp(rate_down * time),
> >     x1 = (up + down) / 2,
> >     x2 = (up - down) / 2
> >   ) |>
> >   dplyr::filter(abs(x1) <= 1.5, abs(x2) <= 1.5)
> > ls_paths_pf <- labelled::set_variable_labels(
> >   ls_paths_pf,
> >   x1 = "First coordinate",
> >   x2 = "Second coordinate"
> > )
> > ls_head_pf <- grid::unit(0.08, "inches")
> > ls_arrow_pf <- grid::arrow(length = ls_head_pf, type = "closed")
> > ls_starts_pf <- dplyr::filter(ls_paths_pf, time == 0)
> > ls_paths_pf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x1, y = x2, group = angle) +
> >   ggplot2::geom_path(colour = "#0072B2", arrow = ls_arrow_pf) +
> >   ggplot2::geom_point(data = ls_starts_pf, colour = "#D55E00") +
> >   ggplot2::facet_wrap(ggplot2::vars(system)) +
> >   ggplot2::coord_equal()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > ls_angles_pf = np.arange(12) * np.pi / 6 + np.pi / 12
> > ls_systems_pf = [
> >     ("Eigenvalues -1 and -3", -1, -3),
> >     ("Eigenvalues 3 and -1", 3, -1),
> > ]
> > ls_time_pf = np.linspace(0, 4, 401)
> > ls_style_pf = {"arrowstyle": "-|>", "color": "#0072B2"}
> > fig, axes = plt.subplots(1, 2, figsize=(7, 4), layout="constrained")
> > ls_panels_pf = zip(axes, ls_systems_pf)
> > for ax, (system, rate_up, rate_down) in ls_panels_pf:
> >     for angle in ls_angles_pf:
> >         cosine, sine = np.cos(angle), np.sin(angle)
> >         up = (cosine + sine) * np.exp(rate_up * ls_time_pf)
> >         down = (cosine - sine) * np.exp(rate_down * ls_time_pf)
> >         path = np.array([up + down, up - down]) / 2
> >         reach = np.abs(path).max(axis=0)
> >         path = path[:, reach <= 1.5]
> >         ax.plot(*path, color="#0072B2")
> >         ax.annotate(
> >             "", xy=path[:, -1], xytext=path[:, -2], arrowprops=ls_style_pf
> >         )
> >         ax.plot(*path[:, 0], "o", color="#D55E00", markersize=4)
> >     ax.set_title(system)
> >     ax.set_xlabel("First coordinate")
> >     ax.set_ylabel("Second coordinate")
> >     ax.set_aspect("equal")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Two panels of paths from the same twelve starting points on a circle. In the left panel, for eigenvalues -1 and -3, every path ends at the origin, and most bend toward the rising diagonal on the way. In the right panel, for eigenvalues 3 and -1, the two paths that start on the falling diagonal end at the origin, and the other ten leave the picture, along the rising diagonal or bending toward its direction.](differential-equations_files/figure-html/linear-stability-plot-r-3.png)](differential-equations_files/figure-html/linear-stability-plot-r-3.png "Figure 3: Paths of two linear dynamical systems with the same eigenvectors, from twelve starting points (dots) on a circle. When both eigenvalues are negative, every path ends at \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}. When one is positive, the paths leave along its eigenvector or bend toward its direction, except the two that start on the line of the other eigenvector.")
> >
> > ## Python
> >
> > [![Two panels of paths from the same twelve starting points on a circle. In the left panel, for eigenvalues -1 and -3, every path ends at the origin, and most bend toward the rising diagonal on the way. In the right panel, for eigenvalues 3 and -1, the two paths that start on the falling diagonal end at the origin, and the other ten leave the picture, along the rising diagonal or bending toward its direction.](differential-equations_files/figure-html/linear-stability-plot-python-1.png)](differential-equations_files/figure-html/linear-stability-plot-python-1.png "Figure 3: Paths of two linear dynamical systems with the same eigenvectors, from twelve starting points (dots) on a circle. When both eigenvalues are negative, every path ends at \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}. When one is positive, the paths leave along its eigenvector or bend toward its direction, except the two that start on the line of the other eigenvector.")
> >
> > Figure 3: Paths of two [linear dynamical systems](#def-linear-dynamical-system) with the same [eigenvectors](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector), from twelve starting [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) (dots) on a [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle). When both [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) are negative, every path ends at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. When one is positive, the paths leave along its eigenvector or bend toward its [direction](vector-calculus-gradients.llms.md#def-direction), except the two that start on the line of the other eigenvector.

# 5 Testing stability with the Jacobian matrix

> **NOTE:**
>
> **Exercise 6 (Find the equilibria of a gradient flow)**  
>
> Let ${f\mathopen{}\left(x_1, x_2\right)\mathclose{}} = \tfrac{1}{4} {\mathopen{}\left(x_1^2 - 1\right)\mathclose{}}^{2} + \tfrac{1}{2} x_2^2$.
>
> Find every [equilibrium](#def-equilibrium) of the [gradient flow](optimization-gradient-descent.llms.md#def-gradient-flow) of $f$.

> **NOTE:**
>
> *Solution 6* (Find the equilibria of a gradient flow).
>
> Differentiating in each coordinate gives the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative)
>
> $$\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \begin{bmatrix} x_1^3 - x_1 \\ x_2 \end{bmatrix}.
> \tag{44}$$
>
> The [gradient flow](optimization-gradient-descent.llms.md#def-gradient-flow) stops where this gradient is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$:
>
> - $x_2 = 0$, and
> - $x_1^3 - x_1 = x_1 (x_1 - 1)(x_1 + 1) = 0$.
>
> So the [equilibria](#def-equilibrium) are ${\mathopen{}\left(-1, 0\right)\mathclose{}}^{\top}$, ${\mathopen{}\left(0, 0\right)\mathclose{}}^{\top}$, and ${\mathopen{}\left(1, 0\right)\mathclose{}}^{\top}$.

> **NOTE:**
>
> **Theorem 5 (An equilibrium is asymptotically stable when its Jacobian matrix is symmetric with negative eigenvalues)**  
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}: \mathbb{R}^{p} \to \mathbb{R}^{p}$ have [continuous](vector-calculus-hessian.llms.md#def-continuous-several) [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ be an [equilibrium](#def-equilibrium) of $\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)\right)\mathclose{}$. If the [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) $\mathbf{J}$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) and every [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of $\mathbf{J}$ is negative, then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is [asymptotically stable](#def-asymptotically-stable-equilibrium): every [solution](#def-ode-solution) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ that starts close enough to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ satisfies
>
> $$\lim_{t \to \infty} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*.
> \tag{45}$$

> **NOTE:**
>
> *Proof*. Let ${\lambda_{\max}}< 0$ be the largest [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of $\mathbf{J}$, let $m \stackrel{\text{def}}{=}-{\lambda_{\max}}/ 2$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}) \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right)\mathclose{} - \mathbf{J} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$.
>
> **The remainder is small near** $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$. The [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ are [continuous](vector-calculus-hessian.llms.md#def-continuous-several), so $\mathbf{J} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ approximates the change in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$: the difference is small compared with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ [\[8\]](#ref-rudin1976principles), theorem 9.21. Since $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right)\mathclose{} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, that difference is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})$, and the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})\right\rVert\mathclose{} / \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}$ goes to $0$ as $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ goes to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. So there is a radius $r > 0$ such that, for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ of [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) at most $r$,
>
> $$\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})\right\rVert\mathclose{} \le m \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}.
> \tag{46}$$
>
> **The distance to** $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ shrinks. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ be a [solution](#def-ode-solution), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t) \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$. The smallest eigenvalue of $-\mathbf{J}$ is $-{\lambda_{\max}}$, so by [Lemma 1 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#lem-qf-eigen-bound) every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ satisfies
>
> $${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{\top} \mathbf{J} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \le {\lambda_{\max}}{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2.
> \tag{47}$$
>
> At every time when $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}(t)\right\rVert\mathclose{} \le r$, leaving out the [argument](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) $t$,
>
> $$\begin{aligned}
> \frac{d }{d t} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2
> &= 2\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}{d t}
> && \text{(chain rule)}
> \\
> &= 2\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right)\mathclose{}
> && \text{(differential equation)}
> \\
> &= 2\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \mathopen{}\left\{\mathbf{J} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})\right\}\mathclose{}
> && \text{(definition of } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}\text{)}
> \\
> &= 2\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{\top} \mathbf{J} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} + 2\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})
> && \text{(distribute)}
> \\
> &\le 2 {\lambda_{\max}}{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2 + 2\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})
> && \text{(}\href{#eq-linearized-stability-quadratic}{\text{Equation~47}}\text{)}
> \\
> &\le 2 {\lambda_{\max}}{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2 + 2 \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})\right\rVert\mathclose{}
> && \text{(Cauchy-Schwarz)}
> \\
> &\le 2 {\lambda_{\max}}{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2 + 2 m {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2
> && \text{(}\href{#eq-linearized-stability-remainder}{\text{Equation~46}}\text{)}
> \\
> &= -4 m {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2 + 2 m {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2
> && \text{(} {\lambda_{\max}}= -2m \text{)}
> \\
> &= -2 m {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2.
> && \text{(add)}
> \end{aligned}
> \tag{48}$$
>
> By [Lemma 1](#lem-distance-decay), every such solution that starts closer than $r$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ then satisfies
>
> $$\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right\rVert\mathclose{} \le {\operatorname{exp}\mathopen{}\left\{-mt\right\}\mathclose{}} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(0) - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right\rVert\mathclose{}.
> \tag{49}$$
>
> **A solution starts at every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) closer than** $r$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$. Since the partial derivatives of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ are continuous, a curve that satisfies the [differential equation](#def-differential-equation) starts at every point, and it can stop existing at some time only if it is not [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) before that time [\[9\]](#ref-wikipedia_ordinary_differential_equation). The proof of [Lemma 1](#lem-distance-decay) up to a time $t$ uses the curve only up to that time, so [Equation 49](#eq-linearized-stability-bound) holds at every time that the curve reaches, and a curve that starts closer than $r$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ stays within $r$ of it. Therefore it never stops, and it is a solution.
>
> **The point** $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is [asymptotically stable](#def-asymptotically-stable-equilibrium). For a radius $\varepsilon> 0$, take $\delta= \min\mathopen{}\left\{\varepsilon, r\right\}\mathclose{}$, so that $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is [stable](#def-stable-equilibrium). The right side of [Equation 49](#eq-linearized-stability-bound) also goes to $0$ as $t$ grows, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is asymptotically stable.

> **NOTE:**
>
> *Remark 2* (A Jacobian matrix that is not symmetric). The conclusion of [Theorem 5](#thm-linearized-stability) also holds for a [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) that is not [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix), when every [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue), [complex](https://morrison-lab.github.io/lads/linear-algebra-complex.html#def-complex-eigenvalue) ones included, has a negative [real part](https://morrison-lab.github.io/mds/algebra-complex.html#def-real-part) [\[6\]](#ref-wikipedia_lyapunov_stability).

> **NOTE:**
>
> **Corollary 1 (A point with zero gradient and a positive definite Hessian is asymptotically stable for gradient flow)** Let $f: \mathbb{R}^{p} \to \mathbb{R}$ have [continuous](vector-calculus-hessian.llms.md#def-continuous-several) [second partial derivatives](vector-calculus-hessian.llms.md#def-second-partial-derivative). If the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and the [Hessian](vector-calculus-hessian.llms.md#def-hessian) ${\mathbf{H}_{f}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right)\mathclose{}}$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is an [asymptotically stable equilibrium](#def-asymptotically-stable-equilibrium) of the [gradient flow](optimization-gradient-descent.llms.md#def-gradient-flow) of $f$: every flow $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ that starts close enough to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ satisfies
>
> $$\lim_{t \to \infty} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*.
> \tag{50}$$

> **NOTE:**
>
> *Proof*. A [gradient flow](optimization-gradient-descent.llms.md#def-gradient-flow) is a [solution of](#def-ode-solution) the [differential equation](#def-differential-equation) whose [rate of change](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) is
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = -\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}.
> \tag{51}$$
>
> It is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is an [equilibrium](#def-equilibrium). The [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ is $-{\mathbf{H}_{f}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right)\mathclose{}}$, which is [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) because the [second partial derivatives](vector-calculus-hessian.llms.md#def-second-partial-derivative) are [continuous](vector-calculus-hessian.llms.md#def-continuous-several). Every [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of a [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) is positive, so every eigenvalue of $-{\mathbf{H}_{f}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right)\mathclose{}}$ is negative. Therefore [Theorem 5](#thm-linearized-stability) applies.

> **NOTE:**
>
> **Example 9 (Two valleys and the ridge between them)** By [Exercise 6](#exr-double-well), the [gradient flow](optimization-gradient-descent.llms.md#def-gradient-flow) of ${f\mathopen{}\left(x_1, x_2\right)\mathclose{}} = \tfrac{1}{4} {\mathopen{}\left(x_1^2 - 1\right)\mathclose{}}^{2} + \tfrac{1}{2} x_2^2$ has three [equilibria](#def-equilibrium). The [Hessian](vector-calculus-hessian.llms.md#def-hessian) of $f$ is
>
> $${\mathbf{H}_{f}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \begin{bmatrix} 3 x_1^2 - 1 & 0 \\ 0 & 1 \end{bmatrix}.
> \tag{52}$$
>
> - At ${\mathopen{}\left(-1, 0\right)\mathclose{}}^{\top}$ and ${\mathopen{}\left(1, 0\right)\mathclose{}}^{\top}$ its [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) are $2$ and $1$, so it is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). By [Corollary 1](#cor-gradient-flow-stability), both of these equilibria are [asymptotically stable](#def-asymptotically-stable-equilibrium).
> - At ${\mathopen{}\left(0, 0\right)\mathclose{}}^{\top}$ one eigenvalue is $-1$, so the corollary does not apply. In [Figure 4](#fig-gradient-flow-stability), paths that start near the vertical axis turn away from that [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) on both sides.
>
> [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with equal steps is [Euler’s method](#def-euler-method) for this flow, so it stays close to these paths into the two valleys when the steps are short.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > gw_starts1_pf <- c(-1.7, -0.6, -0.1, 0.1, 0.6, 1.7)
> > gw_starts2_pf <- c(-1.1, 1.1)
> > gw_starts_pf <- tidyr::expand_grid(x1 = gw_starts1_pf, x2 = gw_starts2_pf)
> > gw_time_pf <- seq(0, 8, by = 0.02)
> > # The flow has a closed form: x1^2 follows a logistic curve, and x2 decays.
> > gw_paths_pf <- gw_starts_pf |>
> >   dplyr::mutate(path = dplyr::row_number()) |>
> >   tidyr::expand_grid(time = gw_time_pf) |>
> >   dplyr::mutate(
> >     x1 = x1 / sqrt(x1^2 + (1 - x1^2) * exp(-2 * time)),
> >     x2 = x2 * exp(-time)
> >   )
> > gw_paths_pf <- labelled::set_variable_labels(
> >   gw_paths_pf,
> >   x1 = "First coordinate",
> >   x2 = "Second coordinate"
> > )
> > gw_rest1_pf <- c(-1, 0, 1)
> > gw_rest_pf <- tibble::tibble(x1 = gw_rest1_pf, x2 = 0)
> > gw_fills_pf <- c("black", "white", "black")
> > gw_paths_pf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x1, y = x2) +
> >   ggplot2::geom_path(ggplot2::aes(group = path), colour = "#0072B2") +
> >   ggplot2::geom_point(data = gw_starts_pf, colour = "#D55E00") +
> >   ggplot2::geom_point(
> >     data = gw_rest_pf,
> >     shape = 21,
> >     size = 4,
> >     fill = gw_fills_pf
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
> > gw_time_pf = np.linspace(0, 8, 401)
> > fig, ax = plt.subplots(figsize=(6.5, 4.5), layout="constrained")
> > # The flow has a closed form: x1^2 follows a logistic curve, and x2 decays.
> > for start1 in [-1.7, -0.6, -0.1, 0.1, 0.6, 1.7]:
> >     for start2 in [-1.1, 1.1]:
> >         fade = np.exp(-2 * gw_time_pf)
> >         path1 = start1 / np.sqrt(start1**2 + (1 - start1**2) * fade)
> >         path2 = start2 * np.exp(-gw_time_pf)
> >         ax.plot(path1, path2, color="#0072B2")
> >         ax.plot(start1, start2, "o", color="#D55E00", markersize=4)
> > for rest, fill in [(-1, "black"), (0, "white"), (1, "black")]:
> >     ax.plot(rest, 0, "o", color="black", markerfacecolor=fill, markersize=9)
> > ax.set_xlabel("First coordinate")
> > ax.set_ylabel("Second coordinate")
> > ax.set_aspect("equal")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Twelve paths in the plane, with filled circles at (-1, 0) and (1, 0) and an open circle at the origin. Paths that start left of the vertical axis end at (-1, 0), and paths that start right of it end at (1, 0).](differential-equations_files/figure-html/gradient-flow-stability-plot-r-3.png)](differential-equations_files/figure-html/gradient-flow-stability-plot-r-3.png "Figure 4: The gradient flow of the function in Exercise 6 follows these paths from twelve starting points (small dots). Every path ends at one of the two asymptotically stable equilibria (filled circles), and none ends at the third (open circle).")
> >
> > ## Python
> >
> > [![Twelve paths in the plane, with filled circles at (-1, 0) and (1, 0) and an open circle at the origin. Paths that start left of the vertical axis end at (-1, 0), and paths that start right of it end at (1, 0).](differential-equations_files/figure-html/gradient-flow-stability-plot-python-1.png)](differential-equations_files/figure-html/gradient-flow-stability-plot-python-1.png "Figure 4: The gradient flow of the function in Exercise 6 follows these paths from twelve starting points (small dots). Every path ends at one of the two asymptotically stable equilibria (filled circles), and none ends at the third (open circle).")
> >
> > Figure 4: The [gradient flow](optimization-gradient-descent.llms.md#def-gradient-flow) of the function in [Exercise 6](#exr-double-well) follows these paths from twelve starting [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) (small dots). Every path ends at one of the two [asymptotically stable equilibria](#def-asymptotically-stable-equilibrium) (filled [circles](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle)), and none ends at the third (open circle).

# 6 Further reading

- Garfinkel et al. [\[10\]](#ref-garfinkel2022teaching) describe a course that teaches biology students calculus and linear algebra through [differential equations](#def-differential-equation). Its textbook is [*Modeling Life*](https://doi.org/10.1007/978-3-319-59731-7), and [its lecture videos](https://modelinginbiology.github.io/Videos/) are free to watch.

# Definitions on this page

- [Definition 1 (Autonomous differential equation)](#def-differential-equation)
- [Definition 2 (Solution of a differential equation)](#def-ode-solution)
- [Definition 3 (Logistic equation)](#def-logistic-equation)
- [Definition 4 (Euler’s method)](#def-euler-method)
- [Definition 5 (Equilibrium)](#def-equilibrium)
- [Definition 6 (Stable equilibrium)](#def-stable-equilibrium)
- [Definition 7 (Asymptotically stable equilibrium)](#def-asymptotically-stable-equilibrium)
- [Definition 8 (Linear dynamical system)](#def-linear-dynamical-system)

# References

\[1\]

Wikipedia contributors, “Autonomous system (mathematics) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Autonomous_system_(mathematics)>

\[2\]

Wikipedia contributors, “Logistic function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Logistic_function>

\[3\]

Wikipedia contributors, “Picard–lindelöf theorem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Picard%E2%80%93Lindel%C3%B6f_theorem>

\[4\]

Wikipedia contributors, “Euler method — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Euler_method>

\[5\]

Wikipedia contributors, “Equilibrium point (mathematics) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Equilibrium_point_(mathematics)>

\[6\]

Wikipedia contributors, “Lyapunov stability — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Lyapunov_stability>

\[7\]

Wikipedia contributors, “Linear dynamical system — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Linear_dynamical_system>

\[8\]

W. Rudin, *Principles of mathematical analysis*, 3rd ed. in International series in pure and applied mathematics. New York: McGraw-Hill, 1976.

\[9\]

Wikipedia contributors, “Ordinary differential equation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Ordinary_differential_equation>

\[10\]

A. Garfinkel, S. Bennoun, E. Deeds, and B. Van Valkenburgh, “Teaching dynamics to biology undergraduates: The UCLA experience,” *Bulletin of Mathematical Biology*, vol. 84, no. 3, 2022, doi: [10.1007/s11538-022-00999-4](https://doi.org/10.1007/s11538-022-00999-4).

Back to top
