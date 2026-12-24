# Differential Equations and Stability

Code

Published

Last modified: 2026-12-23 18:11:53 (PST)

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

# 4 Further reading

- Garfinkel et al. [\[7\]](#ref-garfinkel2022teaching) describe a course that teaches biology students calculus and linear algebra through [differential equations](#def-differential-equation). Its textbook is [*Modeling Life*](https://doi.org/10.1007/978-3-319-59731-7), and [its lecture videos](https://modelinginbiology.github.io/Videos/) are free to watch.

# Definitions on this page

- [Definition 1 (Autonomous differential equation)](#def-differential-equation)
- [Definition 2 (Solution of a differential equation)](#def-ode-solution)
- [Definition 3 (Logistic equation)](#def-logistic-equation)
- [Definition 4 (Euler’s method)](#def-euler-method)
- [Definition 5 (Equilibrium)](#def-equilibrium)
- [Definition 6 (Stable equilibrium)](#def-stable-equilibrium)
- [Definition 7 (Asymptotically stable equilibrium)](#def-asymptotically-stable-equilibrium)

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

A. Garfinkel, S. Bennoun, E. Deeds, and B. Van Valkenburgh, “Teaching dynamics to biology undergraduates: The UCLA experience,” *Bulletin of Mathematical Biology*, vol. 84, no. 3, 2022, doi: [10.1007/s11538-022-00999-4](https://doi.org/10.1007/s11538-022-00999-4).

Back to top
