# Discrete Dynamical Systems

Code

Published

Last modified: 2026-12-25 16:07:55 (PST)

# 1 Repeating a function

> **NOTE:**
>
> **Exercise 1 (Follow a population for two years)** A population has size $x$, as a [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of the largest size it can reach. One year later its size is $2x\,(1 - x)$. It starts at size $0.1$.
>
> Compute its size after each of the next two years.

> **NOTE:**
>
> *Solution 1* (Follow a population for two years). Apply the rule once for each year:
>
> $$\begin{aligned}
> 2 \cdot 0.1 \cdot(1 - 0.1) &= 0.18
> && \text{(size after one year)}
> \\
> 2 \cdot 0.18 \cdot(1 - 0.18) &= 0.2952
> && \text{(size after two years)}
> \end{aligned}
> \tag{1}$$

> **NOTE:**
>
> **Definition 1 (Discrete dynamical system)**  
>
> Let $S$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set), and let $g : S \to S$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). A **discrete dynamical system** is the repeated use of $g$ to compute each state from the one before it, for $k= 0, 1, 2, \ldots$:
>
> $${{x}^{(k+ 1)}} = g\mathopen{}\left({{x}^{(k)}}\right)\mathclose{}
> \tag{2}$$
>
> [\[1\]](#ref-wikipedia_dynamical_system).

> **NOTE:**
>
> **Example 1 (Gradient descent repeats one function)**  
>
> Let $f : \mathbb{R}\to \mathbb{R}$ be [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable), and take a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$. Each step of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) replaces ${{x}^{(k)}}$ by ${{x}^{(k)}} - sf'\mathopen{}\left({{x}^{(k)}}\right)\mathclose{}$. So gradient descent is a [discrete dynamical system](#def-discrete-dynamical-system) with $S = \mathbb{R}$ and
>
> $$g(x) = x - sf'(x).
> \tag{3}$$

> **NOTE:**
>
> **Definition 2 (Orbit)**  
>
> The **orbit** of a starting state ${{x}^{(0)}} \in S$ under the [discrete dynamical system](#def-discrete-dynamical-system) of a function $g : S \to S$ is the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of states that $g$ produces from it:
>
> $$\mathopen{}\left({{x}^{(k)}}\right)\mathclose{}_{k\in {\mathbb{Z}_{\geq 0}}}
> = \mathopen{}\left({{x}^{(0)}},\; g\mathopen{}\left({{x}^{(0)}}\right)\mathclose{},\; g\mathopen{}\left(g\mathopen{}\left({{x}^{(0)}}\right)\mathclose{}\right)\mathclose{},\; \ldots\right)\mathclose{}
> \tag{4}$$
>
> [\[2\]](#ref-wikipedia_orbit_dynamics).

> **NOTE:**
>
> **Example 2 (The population’s orbit)**  
>
> By [Equation 1](#eq-population-map), the [orbit](#def-orbit) of ${{x}^{(0)}} = 0.1$ under $g(x) = 2x\,(1 - x)$ starts with
>
> $${{x}^{(0)}} = 0.1,
> \quad
> {{x}^{(1)}} = 0.18,
> \quad
> {{x}^{(2)}} = 0.2952.
> \tag{5}$$

> **NOTE:**
>
> **Definition 3 (Logistic map)** A **logistic map** with growth parameter $r \in [0, 4]$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g : [0, 1] \to [0, 1]$ with
>
> $$g(x) = r\,x\,(1 - x)
> \tag{6}$$
>
> [\[3\]](#ref-wikipedia_logistic_map).

> **NOTE:**
>
> **Example 3 (Three growth parameters, three kinds of orbit)** [Figure 1](#fig-logistic-map-orbits) follows the [logistic map](#def-logistic-map) from ${{x}^{(0)}} = 0.1$ for $40$ years.
>
> - With $r = 2.8$ the size settles.
> - With $r = 3.2$ it ends up alternating between two sizes.
> - With $r = 3.9$ it shows no pattern.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > orbit_rates <- c(2.8, 3.2, 3.9)
> > orbit_years <- seq_len(40)
> > orbit_runs <- purrr::map(orbit_rates, \(rate) {
> >   size <- purrr::accumulate(
> >     orbit_years,
> >     \(previous, year) rate * previous * (1 - previous),
> >     .init = 0.1
> >   )
> >   panel <- paste("r =", rate)
> >   tibble::tibble(year = 0:40, size = size, panel = panel)
> > })
> > orbit_data <- orbit_runs |>
> >   purrr::list_rbind() |>
> >   labelled::set_variable_labels(year = "Year", size = "Population size")
> >
> > orbit_data |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = year, y = size) +
> >   ggplot2::geom_line(color = "#0072B2") +
> >   ggplot2::geom_point(color = "#0072B2", size = 1) +
> >   ggplot2::facet_wrap("panel") +
> >   ggplot2::ylim(0, 1)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > orbit_rates = np.array([2.8, 3.2, 3.9])
> > orbit_sizes = np.full((41, 3), 0.1)
> > for year in range(40):
> >     previous = orbit_sizes[year]
> >     orbit_sizes[year + 1] = orbit_rates * previous * (1 - previous)
> > fig, axes = plt.subplots(
> >     1, 3, figsize=(7, 3.5), sharey=True, layout="constrained"
> > )
> > panels = zip(axes, orbit_rates, orbit_sizes.T)
> > for ax, rate, sizes in panels:
> >     ax.plot(sizes, marker="o", markersize=2, color="#0072B2")
> >     ax.set_title(f"r = {rate}")
> >     ax.set_xlabel("Year")
> > axes[0].set_ylabel("Population size")
> > axes[0].set_ylim(-0.02, 1.02)
> > #> (-0.02, 1.02)
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Three line plots, one beside the other, of population size against year from 0 to 40, each starting at 0.1. With growth parameter 2.8 the size rises, swings around 0.64 a few times, and settles there. With 3.2 it ends up jumping between two sizes, about 0.51 and 0.80. With 3.9 it jumps between low and high sizes with no visible pattern.](discrete-dynamical-systems_files/figure-html/logistic-map-orbits-r-1.png)](discrete-dynamical-systems_files/figure-html/logistic-map-orbits-r-1.png "Figure 1: The orbit of 0.1 under the logistic map, for three growth parameters")
> >
> > ## Python
> >
> > [![Three line plots, one beside the other, of population size against year from 0 to 40, each starting at 0.1. With growth parameter 2.8 the size rises, swings around 0.64 a few times, and settles there. With 3.2 it ends up jumping between two sizes, about 0.51 and 0.80. With 3.9 it jumps between low and high sizes with no visible pattern.](discrete-dynamical-systems_files/figure-html/logistic-map-orbits-python-1.png)](discrete-dynamical-systems_files/figure-html/logistic-map-orbits-python-1.png "Figure 1: The orbit of 0.1 under the logistic map, for three growth parameters")
> >
> > Figure 1: The [orbit](#def-orbit) of $0.1$ under the [logistic map](#def-logistic-map), for three growth parameters

> **NOTE:**
>
> **Theorem 1 (Euler’s method turns the logistic equation into a logistic map)** Let ${{x}^{(0)}}, {{x}^{(1)}}, \ldots$ be the values that [Euler’s method](differential-equations.llms.md#def-euler-method) computes for the [logistic equation](differential-equations.llms.md#def-logistic-equation) with a positive time step $s\in (0, 3]$ and a starting size ${{x}^{(0)}} \in \mathopen{}\left[0, (1 + s) / s\right]\mathclose{}$, and rescale each one:
>
> $${{u}^{(k)}} \stackrel{\text{def}}{=}\frac{s}{1 + s}\,{{x}^{(k)}}.
> \tag{7}$$
>
> Then the rescaled values are an [orbit](#def-orbit) of the [logistic map](#def-logistic-map) with growth parameter $1 + s$:
>
> $${{u}^{(k+ 1)}} = (1 + s)\,{{u}^{(k)}} {\mathopen{}\left(1 - {{u}^{(k)}}\right)\mathclose{}}.
> \tag{8}$$

> **NOTE:**
>
> *Proof*. Let $x$ denote ${{x}^{(k)}}$, and let $u$ denote ${{u}^{(k)}}$. [Euler’s method](differential-equations.llms.md#def-euler-method) computes
>
> $$\begin{aligned}
> {{x}^{(k+ 1)}}
> &= x + s\,x\,(1 - x)
> && \text{(definition of Euler's method)}
> \\
> &= x\,\mathopen{}\left\{1 + s\,(1 - x)\right\}\mathclose{}
> && \text{(factor out } x \text{)}
> \\
> &= x\,\mathopen{}\left\{(1 + s) - sx\right\}\mathclose{}
> && \text{(distribute } s\text{)}
> \\
> &= (1 + s)\,x {\mathopen{}\left(1 - \frac{s}{1 + s}\,x\right)\mathclose{}}
> && \text{(factor out } 1 + s\text{)}
> \\
> &= (1 + s)\,x\,(1 - u).
> && \text{(}\href{#eq-euler-logistic-rescale}{\text{Equation~7}}\text{)}
> \end{aligned}
> \tag{9}$$
>
> Multiply both sides by $s/ (1 + s)$. By [Equation 7](#eq-euler-logistic-rescale), the left side becomes ${{u}^{(k+ 1)}}$ and the factor $x$ on the right becomes $u$, which gives [Equation 8](#eq-euler-logistic-map). By the assumptions on the time step and the starting size, the growth parameter $1 + s$ is in $[0, 4]$ and the first rescaled value is in $[0, 1]$. So this rule is the [logistic map](#def-logistic-map), and every later value is in $[0, 1]$ too.

> **NOTE:**
>
> **Example 4 (A time step of 2)**  
>
> [An earlier example](differential-equations.llms.md#exm-euler-method) runs [Euler’s method](differential-equations.llms.md#def-euler-method) on the [logistic equation](differential-equations.llms.md#def-logistic-equation) from ${{x}^{(0)}} = 0.1$ with time step $s= 2$. Its first step gives
>
> $${{x}^{(1)}} = 0.1 + 2 \cdot 0.1 \cdot(1 - 0.1) = 0.28.
> \tag{10}$$
>
> [Equation 7](#eq-euler-logistic-rescale) multiplies each value by $2/3$, so ${{u}^{(0)}} = 0.2/3$. The [logistic map](#def-logistic-map) with growth parameter $3$ then gives the rescaled first step:
>
> $$\begin{aligned}
> {{u}^{(1)}}
> &= 3 \cdot\frac{0.2}{3} {\mathopen{}\left(1 - \frac{0.2}{3}\right)\mathclose{}}
> && \text{(}\href{#eq-euler-logistic-map}{\text{Equation~8}}\text{)}
> \\
> &= \frac{0.56}{3}
> && \text{(multiply)}
> \\
> &= \frac{2}{3} \cdot 0.28.
> && \text{(factor)}
> \end{aligned}
> \tag{11}$$

# 2 States that stay put

> **NOTE:**
>
> **Definition 4 (Fixed point)**  
>
> Let $S$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set), and let $g : S \to S$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). A **fixed point** of $g$ is an [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) $x^* \in S$ that $g$ leaves unchanged:
>
> $$g(x^*) = x^*
> \tag{12}$$
>
> [\[4\]](#ref-wikipedia_fixed_point).

> **NOTE:**
>
> **Example 5 (Fixed points of a logistic map)** A [fixed point](#def-fixed-point) of the [logistic map](#def-logistic-map) solves $r\,x\,(1 - x) = x$. One solution is $x = 0$. Any other solution has $r\,(1 - x) = 1$, so it is
>
> $$x^* = 1 - \frac{1}{r},
> \tag{13}$$
>
> which is in $(0, 1)$ when $r > 1$. With $r = 2.8$ it is about $0.643$.
>
> In [Figure 2](#fig-cobweb), a fixed point is a place where the map crosses the dashed line. The orange path follows the [orbit](#def-orbit): it goes up or down to the map, which gives next year’s size, and then across to the dashed line, which makes that size the new starting place.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > cobweb_years <- seq_len(30)
> > cobweb_orbit <- purrr::accumulate(
> >   cobweb_years,
> >   \(previous, year) 2.8 * previous * (1 - previous),
> >   .init = 0.1
> > )
> > cobweb_steps <- tibble::tibble(current = cobweb_orbit) |>
> >   dplyr::mutate(following = dplyr::lead(current)) |>
> >   tidyr::drop_na()
> > cobweb_sizes <- seq(0, 1, by = 0.01)
> > cobweb_curves <- tibble::tibble(x = cobweb_sizes) |>
> >   dplyr::mutate("Map" = 2.8 * x * (1 - x), "No change" = x) |>
> >   tidyr::pivot_longer(-x, names_to = "curve", values_to = "size") |>
> >   labelled::set_variable_labels(
> >     x = "Size this year, x",
> >     size = "Size next year",
> >     curve = "Curve"
> >   )
> >
> > cobweb_curves |>
> >   ggplot2::ggplot() +
> >   ggplot2::geom_line(ggplot2::aes(x = x, y = size, linetype = curve)) +
> >   ggplot2::geom_segment(
> >     data = cobweb_steps,
> >     ggplot2::aes(
> >       x = current, y = current, xend = current, yend = following
> >     ),
> >     color = "#D55E00"
> >   ) +
> >   ggplot2::geom_segment(
> >     data = cobweb_steps,
> >     ggplot2::aes(
> >       x = current, y = following, xend = following, yend = following
> >     ),
> >     color = "#D55E00"
> >   ) +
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
> > cobweb_x = np.linspace(0, 1, 101)
> > cobweb_map = 2.8 * cobweb_x * (1 - cobweb_x)
> > path_x = [0.1]
> > path_y = [0.1]
> > current = 0.1
> > for year in range(30):
> >     following = 2.8 * current * (1 - current)
> >     path_x.extend([current, following])
> >     path_y.extend([following, following])
> >     current = following
> > fig, ax = plt.subplots(figsize=(5, 5), layout="constrained")
> > ax.plot(cobweb_x, cobweb_map, color="black", label="Map")
> > ax.plot(cobweb_x, cobweb_x, color="black", linestyle="--", label="No change")
> > ax.plot(path_x, path_y, color="#D55E00", linewidth=1)
> > ax.set_aspect("equal")
> > ax.set_xlabel("Size this year, x")
> > ax.set_ylabel("Size next year")
> > fig.legend(loc="outside lower center", ncols=2, title="Curve")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![A parabola and a dashed diagonal line, on axes from 0 to 1. The parabola starts at 0, peaks at 0.7 when the size is 0.5, and returns to 0. It crosses the diagonal at 0 and at about 0.64. A staircase path starts at 0.1 on the diagonal, climbs between the two curves, and then circles in on the crossing at 0.64.](discrete-dynamical-systems_files/figure-html/cobweb-r-3.png)](discrete-dynamical-systems_files/figure-html/cobweb-r-3.png "Figure 2: A cobweb plot of the logistic map with growth parameter 2.8, for the orbit of 0.1 [@wikipedia_cobweb_plot]")
> >
> > ## Python
> >
> > [![A parabola and a dashed diagonal line, on axes from 0 to 1. The parabola starts at 0, peaks at 0.7 when the size is 0.5, and returns to 0. It crosses the diagonal at 0 and at about 0.64. A staircase path starts at 0.1 on the diagonal, climbs between the two curves, and then circles in on the crossing at 0.64.](discrete-dynamical-systems_files/figure-html/cobweb-python-1.png)](discrete-dynamical-systems_files/figure-html/cobweb-python-1.png "Figure 2: A cobweb plot of the logistic map with growth parameter 2.8, for the orbit of 0.1 [@wikipedia_cobweb_plot]")
> >
> > Figure 2: A cobweb plot of the [logistic map](#def-logistic-map) with growth parameter $2.8$, for the [orbit](#def-orbit) of $0.1$ [\[5\]](#ref-wikipedia_cobweb_plot)

> **NOTE:**
>
> **Definition 5 (Attracting fixed point)** Let $S \subseteq \mathbb{R}$. A [fixed point](#def-fixed-point) $x^*$ of $g : S \to S$ is **attracting** if there is a radius $\delta> 0$ such that every [orbit](#def-orbit) that starts at a state of $S$ in the [ball](vector-calculus-hessian.llms.md#def-ball) ${B_{\delta}\mathopen{}\left(x^*\right)\mathclose{}}$ satisfies
>
> $$\lim_{k\to \infty} {{x}^{(k)}} = x^*
> \tag{14}$$
>
> [\[4\]](#ref-wikipedia_fixed_point).

> **NOTE:**
>
> **Example 6 (Halving and doubling)**  
>
> The [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(x) = x / 2$ and $g(x) = 2x$ on $\mathbb{R}$ both have the [fixed point](#def-fixed-point) $0$.
>
> - Halving gives ${{x}^{(k)}} = {{x}^{(0)}} / 2^{k}$, which [tends to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) $0$ from every start, so $0$ is [attracting](#def-attracting-fixed-point).
> - Doubling gives ${{x}^{(k)}} = 2^{k}\,{{x}^{(0)}}$, whose distance from $0$ doubles at every step unless the start is exactly $0$, so $0$ is not attracting.

> **NOTE:**
>
> **Theorem 2 (A fixed point is attracting when the map is flat enough there)** Let $S \subseteq \mathbb{R}$, let $g$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on $\mathbb{R}$ that sends every [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of $S$ to an element of $S$, and let $x^* \in S$ be a [fixed point](#def-fixed-point) of $g$ where $g$ is [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable). If the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) there is less than $1$ in [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value),
>
> $$\mathopen{}\left|g'(x^*)\right|\mathclose{} < 1,
> \tag{15}$$
>
> then $x^*$ is [attracting](#def-attracting-fixed-point) for $g$ on $S$.

> **NOTE:**
>
> *Proof*. **One step brings a nearby state closer.** Choose a number $m \in \mathopen{}\left(\mathopen{}\left|g'(x^*)\right|\mathclose{}, 1\right)\mathclose{}$. Since $g(x^*) = x^*$, the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit)
>
> $$g'(x^*) = \lim_{x \to x^*} \frac{g(x) - x^*}{x - x^*}.
> \tag{16}$$
>
> So there is a radius $\delta> 0$ such that this [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) is at most $m$ in [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) for every state $x \ne x^*$ in the [ball](vector-calculus-hessian.llms.md#def-ball) ${B_{\delta}\mathopen{}\left(x^*\right)\mathclose{}}$. Clearing the [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) gives
>
> $$\mathopen{}\left|g(x) - x^*\right|\mathclose{} \le m \mathopen{}\left|x - x^*\right|\mathclose{}
> \quad \text{for every } x \in {B_{\delta}\mathopen{}\left(x^*\right)\mathclose{}},
> \tag{17}$$
>
> where both sides are $0$ if $x = x^*$.
>
> **All the steps together.** Let an [orbit](#def-orbit) start in $S$, closer than $\delta$ to $x^*$. Since $m < 1$, [Equation 17](#eq-attracting-step) shows that the next state is also closer than $\delta$ to $x^*$, and so is every later one. So [Equation 17](#eq-attracting-step) applies at every step, and by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)
>
> $$\mathopen{}\left|{{x}^{(k)}} - x^*\right|\mathclose{} \le m^{k} \mathopen{}\left|{{x}^{(0)}} - x^*\right|\mathclose{}.
> \tag{18}$$
>
> The right side tends to $0$ as $k$ grows, because $m$ is positive and less than $1$. So the [orbit](#def-orbit) tends to $x^*$.

> **NOTE:**
>
> **Example 7 (Growth parameters for which the population settles)**  
>
> Take the rule of the [logistic map](#def-logistic-map), $g(x) = r\,x\,(1 - x)$ with $r \in [0, 4]$, on all of $\mathbb{R}$, and let $S = [0, 1]$. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $g'(x) = r\,(1 - 2x)$. For $r > 1$, the derivative at the [fixed point](#def-fixed-point) $x^* = 1 - 1/r$ is
>
> $$\begin{aligned}
> g'(x^*)
> &= r \mathopen{}\left\{1 - 2 {\mathopen{}\left(1 - \frac{1}{r}\right)\mathclose{}}\right\}\mathclose{}
> && \text{(}\href{#eq-logistic-fixed-point}{\text{Equation~13}}\text{)}
> \\
> &= r \mathopen{}\left(\frac{2}{r} - 1\right)\mathclose{}
> && \text{(combine terms)}
> \\
> &= 2 - r.
> && \text{(multiply by } r \text{)}
> \end{aligned}
> \tag{19}$$
>
> It is between $-1$ and $1$ exactly when $r \in (1, 3)$. So for those growth parameters $x^*$ is [attracting](#def-attracting-fixed-point), by [Theorem 2](#thm-attracting-fixed-point). For $r < 1$ the derivative at the other fixed point, $g'(0) = r$, is less than $1$, so $0$ is attracting instead. At $r = 1$ and at $r = 3$ the derivative has size $1$, a case that [Theorem 2](#thm-attracting-fixed-point) leaves open. With $r = 2.8$ the derivative is $-0.8$: it is negative, so the [orbit](#def-orbit) in [Figure 2](#fig-cobweb) jumps from one side of $x^*$ to the other as it closes in.

> **NOTE:**
>
> **Theorem 3 (A nearby orbit is pushed away from a fixed point when the map is steep there)** Let $S \subseteq \mathbb{R}$, let $g$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on $\mathbb{R}$ that sends every [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of $S$ to an element of $S$, and let $x^* \in S$ be a [fixed point](#def-fixed-point) of $g$ where $g$ is [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable). If the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) there is greater than $1$ in [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value),
>
> $$\mathopen{}\left|g'(x^*)\right|\mathclose{} > 1,
> \tag{20}$$
>
> then there is a radius $\delta> 0$ such that every [orbit](#def-orbit) that starts in $S$ at a state other than $x^*$ is, at some step $k$, at least $\delta$ away from it:
>
> $$\mathopen{}\left|{{x}^{(k)}} - x^*\right|\mathclose{} \ge \delta.
> \tag{21}$$

> **NOTE:**
>
> *Proof*. Choose a number $m \in \mathopen{}\left(1, \mathopen{}\left|g'(x^*)\right|\mathclose{}\right)\mathclose{}$. Since $g(x^*) = x^*$, the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of $\mathopen{}\left\{g(x) - x^*\right\}\mathclose{} / (x - x^*)$ as $x$ tends to $x^*$. So there is a radius $\delta> 0$ such that, in the [ball](vector-calculus-hessian.llms.md#def-ball) of that radius around $x^*$,
>
> $$\mathopen{}\left|g(x) - x^*\right|\mathclose{} \ge m \mathopen{}\left|x - x^*\right|\mathclose{}
> \quad \text{for every } x \in {B_{\delta}\mathopen{}\left(x^*\right)\mathclose{}}.
> \tag{22}$$
>
> Suppose, for a [contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction), that an [orbit](#def-orbit) starts at a state other than $x^*$ and stays closer than $\delta$ to $x^*$ at every step. Then [Equation 22](#eq-repelling-step) applies at every step, and by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)
>
> $$\mathopen{}\left|{{x}^{(k)}} - x^*\right|\mathclose{} \ge m^{k} \mathopen{}\left|{{x}^{(0)}} - x^*\right|\mathclose{}.
> \tag{23}$$
>
> The right side grows without limit, because $m > 1$ and ${{x}^{(0)}} \ne x^*$. So the distance passes $\delta$ at some step, which is the contradiction.

> **NOTE:**
>
> **Example 8 (A growth parameter for which the population does not settle)**  
>
> With $r = 3.2$, the [logistic map](#def-logistic-map) has the [fixed point](#def-fixed-point) $x^* = 1 - 1/3.2 = 0.6875$, and by [Equation 19](#eq-logistic-fixed-point-derivative) its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) there is
>
> $$g'(x^*) = 2 - 3.2 = -1.2.
> \tag{24}$$
>
> The derivative is greater than $1$ in [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value). So by [Theorem 3](#thm-repelling-fixed-point), an [orbit](#def-orbit) that gets close to $0.6875$ without landing on it is pushed away again. In [Figure 1](#fig-logistic-map-orbits) the orbit alternates between two sizes, one on each side of $0.6875$.

# 3 Choosing a step length for gradient descent

> **NOTE:**
>
> **Corollary 1 (A minimizer is an attracting fixed point of gradient descent when the step length is small enough)** Let $f : \mathbb{R}\to \mathbb{R}$ be [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable), and let $x^*$ be a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) of $f$ with a positive [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative), $f''(x^*) > 0$. Then $x^*$ is a [fixed point](#def-fixed-point) of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$, and it is [attracting](#def-attracting-fixed-point) when
>
> $$s< \frac{2}{f''(x^*)}.
> \tag{25}$$

> **NOTE:**
>
> *Proof*. By [Equation 3](#eq-gradient-descent-map), [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) repeats $g(x) = x - sf'(x)$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $f$ is $0$ at a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), so $g(x^*) = x^*$. The derivative of $g$ there is
>
> $$g'(x^*) = 1 - sf''(x^*).
> \tag{26}$$
>
> It is less than $1$ because $s$ and $f''(x^*)$ are positive, and greater than $-1$ when [Equation 25](#eq-gradient-descent-step-limit) holds. So $x^*$ is [attracting](#def-attracting-fixed-point), by [Theorem 2](#thm-attracting-fixed-point).

> **NOTE:**
>
> **Example 9 (A step that is too long bounces from side to side)** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f(x) = \sqrt{1 + x^2}$ has its [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) at $0$, where its [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) is $1$. By [Corollary 1](#cor-gradient-descent-fixed-point), $0$ is [attracting](#def-attracting-fixed-point) for [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) when the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$ is less than $2$.
>
> [Figure 3](#fig-gradient-descent-cycle) shows two runs from ${{x}^{(0)}} = 2$. With $s= 1.5$ the run drawn there settles at the minimizer. With $s= 3$, [Equation 26](#eq-gradient-descent-map-derivative) gives $g'(0) = 1 - 3 = -2$, so by [Theorem 3](#thm-repelling-fixed-point) the minimizer pushes the run away. It ends up jumping back and forth across the minimizer.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > descent_lengths <- c(1.5, 3)
> > descent_colors <- c("#0072B2", "#D55E00")
> > descent_steps <- seq_len(15)
> > descent_runs <- purrr::map(descent_lengths, \(step_length) {
> >   state <- purrr::accumulate(
> >     descent_steps,
> >     \(x, step) x - step_length * x / sqrt(1 + x^2),
> >     .init = 2
> >   )
> >   tibble::tibble(step = 0:15, state = state, step_length = step_length)
> > })
> > descent_data <- descent_runs |>
> >   purrr::list_rbind() |>
> >   dplyr::mutate(step_length = factor(step_length)) |>
> >   labelled::set_variable_labels(
> >     step = "Step", state = "State, x", step_length = "Step length"
> >   )
> >
> > descent_data |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = step, y = state, color = step_length, shape = step_length
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point(size = 2) +
> >   ggplot2::scale_color_manual(values = descent_colors) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > descent_styles = [(1.5, "#0072B2", "o"), (3, "#D55E00", "^")]
> > fig, ax = plt.subplots(layout="constrained")
> > for step_length, color, marker in descent_styles:
> >     states = [2.0]
> >     for step in range(15):
> >         x = states[-1]
> >         slope = x / np.sqrt(1 + x**2)
> >         states.append(x - step_length * slope)
> >     ax.plot(states, color=color, marker=marker, label=step_length)
> > ax.set_xlabel("Step")
> > ax.set_ylabel("State, x")
> > fig.legend(loc="outside lower center", ncols=2, title="Step length")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Line plot of the state against the step from 0 to 15, for two step lengths, both starting at 2. With step length 1.5, blue dots drop to about 0.7 and then to -0.2, and close in on 0 from alternating sides. With step length 3, orange triangles end up jumping between about 1.1 and -1.1 at every step.](discrete-dynamical-systems_files/figure-html/gradient-descent-cycle-r-3.png)](discrete-dynamical-systems_files/figure-html/gradient-descent-cycle-r-3.png "Figure 3: Gradient descent on the function \sqrt{1 + x^2} from the state 2, with two fixed step lengths")
> >
> > ## Python
> >
> > [![Line plot of the state against the step from 0 to 15, for two step lengths, both starting at 2. With step length 1.5, blue dots drop to about 0.7 and then to -0.2, and close in on 0 from alternating sides. With step length 3, orange triangles end up jumping between about 1.1 and -1.1 at every step.](discrete-dynamical-systems_files/figure-html/gradient-descent-cycle-python-1.png)](discrete-dynamical-systems_files/figure-html/gradient-descent-cycle-python-1.png "Figure 3: Gradient descent on the function \sqrt{1 + x^2} from the state 2, with two fixed step lengths")
> >
> > Figure 3: [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) on the function $\sqrt{1 + x^2}$ from the state $2$, with two fixed [step lengths](optimization-gradient-descent.llms.md#def-gradient-descent)

# 4 Cycles, and how they multiply

> **NOTE:**
>
> **Definition 6 (Periodic point)** Let $S$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set), and let $g : S \to S$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). A state ${{x}^{(0)}} \in S$ is a **periodic point** of $g$ with period $m \in {\mathbb{Z}_{> 0}}$ if its [orbit](#def-orbit) returns to it after $m$ steps, and not sooner:
>
> $${{x}^{(m)}} = {{x}^{(0)}},
> \qquad
> {{x}^{(k)}} \ne {{x}^{(0)}}
> \quad \text{for } k\in \mathopen{}\left\{1, \ldots, m - 1\right\}\mathclose{}
> \tag{27}$$
>
> [\[6\]](#ref-wikipedia_periodic_point).

> **NOTE:**
>
> **Example 10 (Gradient descent with period 2)**  
>
> For $f(x) = \sqrt{1 + x^2}$ and [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s= 3$, [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) repeats
>
> $$g(x) = x - \frac{3x}{\sqrt{1 + x^2}}.
> \tag{28}$$
>
> Take $x = \sqrt{5} / 2 \approx 1.118$. Then $\sqrt{1 + x^2} = 3/2$, so
>
> $$\begin{aligned}
> g(x)
> &= x - 2x
> && \text{(divide by } 3/2 \text{)}
> \\
> &= -x.
> && \text{(subtract)}
> \end{aligned}
> \tag{29}$$
>
> The same steps from $-x$ give $g(-x) = x$. So $\sqrt{5} / 2$ is a [periodic point](#def-periodic-point) with period $2$, and the run with step length $3$ in [Figure 3](#fig-gradient-descent-cycle) settles onto its [orbit](#def-orbit).

> **NOTE:**
>
> **Definition 7 (Cycle, periodic orbit)**  
>
> The **cycle** of a [periodic point](#def-periodic-point) ${{x}^{(0)}}$ with period $m$ is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of states that its [orbit](#def-orbit) visits:
>
> $$C = {\mathopen{}\left\{{{x}^{(0)}}, {{x}^{(1)}}, \ldots, {{x}^{(m - 1)}}\right\}\mathclose{}}
> \tag{30}$$
>
> [\[6\]](#ref-wikipedia_periodic_point).

> **NOTE:**
>
> **Example 11 (The two sizes of an alternating population)**  
>
> With $r = 3.2$, the [logistic map](#def-logistic-map) has the [periodic point](#def-periodic-point) $x \approx 0.5130$ with period $2$:
>
> $$\begin{aligned}
> 3.2 \cdot 0.5130 \cdot(1 - 0.5130) &\approx 0.7995
> && \text{(first year)}
> \\
> 3.2 \cdot 0.7995 \cdot(1 - 0.7995) &\approx 0.5130
> && \text{(second year)}
> \end{aligned}
> \tag{31}$$
>
> Its [cycle](#def-cycle) is $C \approx {\mathopen{}\left\{0.5130, 0.7995\right\}\mathclose{}}$, the two sizes between which the [orbit](#def-orbit) in the middle panel of [Figure 1](#fig-logistic-map-orbits) ends up alternating.

> **NOTE:**
>
> **Definition 8 (Bifurcation diagram)** Let $S \subseteq \mathbb{R}$, let $g_r : S \to S$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) for each value $r$ of a parameter, and let ${{x_r}^{(0)}}, {{x_r}^{(1)}}, \ldots$ be the [orbit](#def-orbit) of one starting state under $g_r$. The **bifurcation diagram** of this family pairs each $r$ with the states that its orbit keeps coming close to:
>
> $$B = {\mathopen{}\left\{\mathopen{}\left(r, x\right)\mathclose{} : {{x_r}^{(k)}} \text{ is in } {B_{\varepsilon}\mathopen{}\left(x\right)\mathclose{}} \text{ for infinitely many } k, \text{ for every } \varepsilon> 0\right\}\mathclose{}}
> \tag{32}$$
>
> [\[7\]](#ref-wikipedia_bifurcation_diagram).

> **NOTE:**
>
> **Example 12 (From one size to two, to four, to no pattern)** [Figure 4](#fig-bifurcation-diagram) follows the [logistic map](#def-logistic-map) from $0.1$ for growth parameters $r$ from $2.5$ to $4$. No computer can follow an [orbit](#def-orbit) forever, so the figure skips the first $500$ years, while the orbit settles, and draws the next $100$.
>
> - Below $r = 3$, the orbit settles at one size, the [attracting fixed point](#def-attracting-fixed-point) of [Example 7](#exm-attracting-logistic).
> - A little past $r = 3$, it alternates between two sizes, as in [Example 8](#exm-repelling-logistic).
> - From $r \approx 3.45$ on, the number of sizes doubles again and again, each time after a smaller change in $r$ [\[3\]](#ref-wikipedia_logistic_map).
> - From $r \approx 3.57$ on, many growth parameters give an orbit that never repeats, with some gaps where it does [\[3\]](#ref-wikipedia_logistic_map). The widest gap, near $r = 3.83$, has [periodic points](#def-periodic-point) of period $3$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > branch_rates <- seq(2.5, 4, by = 0.002)
> > branch_years <- seq_len(600)
> > branch_start <- 0 * branch_rates + 0.1
> > branch_sizes <- purrr::accumulate(
> >   branch_years,
> >   \(previous, year) branch_rates * previous * (1 - previous),
> >   .init = branch_start
> > )
> > branch_data <- branch_sizes |>
> >   tail(100) |>
> >   purrr::map(\(size) tibble::tibble(rate = branch_rates, size = size)) |>
> >   purrr::list_rbind() |>
> >   labelled::set_variable_labels(
> >     rate = "Growth parameter, r", size = "Population size"
> >   )
> >
> > branch_data |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = rate, y = size) +
> >   ggplot2::geom_point(size = 0.1, alpha = 0.2, color = "#0072B2")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > branch_rates = np.linspace(2.5, 4, 751)
> > branch_sizes = np.full_like(branch_rates, 0.1)
> > fig, ax = plt.subplots(figsize=(7, 5), layout="constrained")
> > for year in range(600):
> >     branch_sizes = branch_rates * branch_sizes * (1 - branch_sizes)
> >     if year >= 500:
> >         ax.plot(branch_rates, branch_sizes, ".", markersize=0.6,
> >                 alpha=0.3, color="#0072B2", rasterized=True)
> > ax.set_xlabel("Growth parameter, r")
> > ax.set_ylabel("Population size")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![A scatter plot of population size against growth parameter from 2.5 to 4. A single curve rises from 0.6 to 0.67 and splits in two at growth parameter 3. Each branch splits again near 3.45, and more splits follow closer and closer together. From about 3.57 on, the points fill wide bands, broken by narrow gaps with only a few points. The widest gap, near 3.83, has three curves.](discrete-dynamical-systems_files/figure-html/bifurcation-diagram-r-3.png)](discrete-dynamical-systems_files/figure-html/bifurcation-diagram-r-3.png "Figure 4: The bifurcation diagram of the logistic map, drawn from years 501 to 600 of each orbit")
> >
> > ## Python
> >
> > [![A scatter plot of population size against growth parameter from 2.5 to 4. A single curve rises from 0.6 to 0.67 and splits in two at growth parameter 3. Each branch splits again near 3.45, and more splits follow closer and closer together. From about 3.57 on, the points fill wide bands, broken by narrow gaps with only a few points. The widest gap, near 3.83, has three curves.](discrete-dynamical-systems_files/figure-html/bifurcation-diagram-python-1.png)](discrete-dynamical-systems_files/figure-html/bifurcation-diagram-python-1.png "Figure 4: The bifurcation diagram of the logistic map, drawn from years 501 to 600 of each orbit")
> >
> > Figure 4: The [bifurcation diagram](#def-bifurcation-diagram) of the [logistic map](#def-logistic-map), drawn from years $501$ to $600$ of each [orbit](#def-orbit)

# 5 Further reading

- Strogatz [\[8\]](#ref-strogatz2018nonlinear) introduces [dynamical systems](#def-discrete-dynamical-system) with few prerequisites and many applications. Chapter 10 covers the [logistic map](#def-logistic-map) and its [cycles](#def-cycle).
- [Steven Strogatz’s lecture videos](https://www.youtube.com/playlist?list=PLbN57C5Zdl6j_qJA-pARJnKsmROzPnO9V) from Cornell University follow that book and are free to watch.
- May [\[9\]](#ref-may1976simple) is the short paper that made the [logistic map](#def-logistic-map) famous as a model of animal populations.

# Definitions on this page

- [Definition 1 (Discrete dynamical system)](#def-discrete-dynamical-system)
- [Definition 2 (Orbit)](#def-orbit)
- [Definition 3 (Logistic map)](#def-logistic-map)
- [Definition 4 (Fixed point)](#def-fixed-point)
- [Definition 5 (Attracting fixed point)](#def-attracting-fixed-point)
- [Definition 6 (Periodic point)](#def-periodic-point)
- [Definition 7 (Cycle, periodic orbit)](#def-cycle)
- [Definition 8 (Bifurcation diagram)](#def-bifurcation-diagram)

# References

\[1\]

Wikipedia contributors, “Dynamical system (definition) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Dynamical_system_(definition)>

\[2\]

Wikipedia contributors, “Orbit (dynamics) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Orbit_(dynamics)>

\[3\]

Wikipedia contributors, “Logistic map — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Logistic_map>

\[4\]

Wikipedia contributors, “Fixed point (mathematics) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Fixed_point_(mathematics)>

\[5\]

Wikipedia contributors, “Cobweb plot — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Cobweb_plot>

\[6\]

Wikipedia contributors, “Periodic point — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Periodic_point>

\[7\]

Wikipedia contributors, “Bifurcation diagram — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Bifurcation_diagram>

\[8\]

S. H. Strogatz, *Nonlinear dynamics and chaos: With applications to physics, biology, chemistry, and engineering*, Second. CRC Press, 2018. doi: [10.1201/9780429492563](https://doi.org/10.1201/9780429492563).

\[9\]

R. M. May, “Simple mathematical models with very complicated dynamics,” *Nature*, vol. 261, no. 5560, pp. 459–467, 1976, doi: [10.1038/261459a0](https://doi.org/10.1038/261459a0).

Back to top
