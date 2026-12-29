# Chaos

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-29 05:50:21 (PST)

# 1 Orbits that separate

> **NOTE:**
>
> **Exercise 1 (Follow two almost equal populations)** Two populations both follow the [logistic map](discrete-dynamical-systems.llms.md#def-logistic-map) with growth parameter $4$. One starts at $0.1$ and the other at $0.100001$.
>
> In which year do their sizes first differ by more than $0.5$?

> **NOTE:**
>
> *Solution 1* (Follow two almost equal populations).
>
> Show code
>
> ``` downlit
> close_years <- seq_len(30)
> close_starts <- c(0.1, 0.100001)
> close_sizes <- purrr::map(close_starts, \(start) {
>   purrr::accumulate(
>     close_years,
>     \(previous, year) 4 * previous * (1 - previous),
>     .init = start
>   )
> })
> close_data <- tibble::tibble(
>   year = 0:30,
>   first = close_sizes[[1]],
>   second = close_sizes[[2]]
> )
> close_far <- close_data |>
>   dplyr::filter(abs(first - second) > 0.5) |>
>   dplyr::slice_head(n = 1)
> close_far |>
>   knitr::kable(
>     digits = 3,
>     col.names = c("Year", "Size from 0.1", "Size from 0.100001")
>   )
> ```
>
> > **NOTE:**
> >
> > | Year | Size from 0.1 | Size from 0.100001 |
> > |-----:|--------------:|-------------------:|
> > |   19 |         0.712 |              0.017 |
> >
> > Table 1: The first year in which the two sizes differ by more than 0.5
>
> [Table 1](#tbl-close-starts) shows that their sizes first differ by more than $0.5$ in year 19, when one is 0.712 and the other is 0.017. [Figure 1](#fig-close-starts) shows both runs.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > close_colors <- c("#0072B2", "#D55E00")
> > close_data |>
> >   dplyr::rename("0.1" = first, "0.100001" = second) |>
> >   tidyr::pivot_longer(-year, names_to = "start", values_to = "size") |>
> >   labelled::set_variable_labels(
> >     year = "Year", size = "Population size", start = "Starting size"
> >   ) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = year, y = size, color = start, linetype = start) +
> >   ggplot2::geom_line() +
> >   ggplot2::scale_color_manual(values = close_colors) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > close_styles = [(0.1, "#0072B2", "-"), (0.100001, "#D55E00", "--")]
> > fig, ax = plt.subplots(layout="constrained")
> > for start, color, dash in close_styles:
> >     sizes = [start]
> >     for year in range(30):
> >         previous = sizes[-1]
> >         sizes.append(4 * previous * (1 - previous))
> >     ax.plot(sizes, color=color, linestyle=dash, label=start)
> > ax.set_xlabel("Year")
> > ax.set_ylabel("Population size")
> > fig.legend(loc="outside lower center", ncols=2, title="Starting size")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![A line plot of population size against year, from 0 to 30, with one line for each of two populations, which start at 0.1 and 0.100001. A blue solid line and an orange dashed line cover each other until about year 15, and then separate. In year 19 one is at 0.71 and the other at 0.02. They meet again by chance around years 28 to 30.](chaos_files/figure-html/close-starts-r-1.png)](chaos_files/figure-html/close-starts-r-1.png "Figure 1: Two populations under the logistic map with growth parameter 4, started 0.000001 apart")
> >
> > ## Python
> >
> > [![A line plot of population size against year, from 0 to 30, with one line for each of two populations, which start at 0.1 and 0.100001. A blue solid line and an orange dashed line cover each other until about year 15, and then separate. In year 19 one is at 0.71 and the other at 0.02. They meet again by chance around years 28 to 30.](chaos_files/figure-html/close-starts-python-1.png)](chaos_files/figure-html/close-starts-python-1.png "Figure 1: Two populations under the logistic map with growth parameter 4, started 0.000001 apart")
> >
> > Figure 1: Two populations under the [logistic map](discrete-dynamical-systems.llms.md#def-logistic-map) with growth parameter $4$, started $0.000001$ apart

> **NOTE:**
>
> **Definition 1 (Sensitive dependence on initial conditions)** Let $S \subseteq \mathbb{R}$. A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g : S \to S$ has **sensitive dependence on initial conditions** if there is a distance $c > 0$ such that every state ${{x}^{(0)}} \in S$ has, in every [ball](vector-calculus-hessian.llms.md#def-ball) around it, a state ${{y}^{(0)}} \in S$ whose [orbit](discrete-dynamical-systems.llms.md#def-orbit) is at least $c$ away from the orbit of ${{x}^{(0)}}$ at some step $k$:
>
> $$\mathopen{}\left|{{x}^{(k)}} - {{y}^{(k)}}\right|\mathclose{} \ge c
> \tag{1}$$
>
> [\[1\]](#ref-wikipedia_butterfly_effect).

> **NOTE:**
>
> **Example 1 (Doubling separates every two states)**  
>
> The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(x) = 2x$ on $\mathbb{R}$ doubles the distance between two states at every step:
>
> $$\mathopen{}\left|{{x}^{(k)}} - {{y}^{(k)}}\right|\mathclose{} = 2^{k} \mathopen{}\left|{{x}^{(0)}} - {{y}^{(0)}}\right|\mathclose{}.
> \tag{2}$$
>
> So however close two different states start, their distance passes $c = 1$ at some step, and $g$ has [sensitive dependence](#def-sensitive-dependence).

# 2 Defining chaos

> **NOTE:**
>
> **Definition 2 (Topologically transitive function)** Let $S \subseteq \mathbb{R}$. A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g : S \to S$ is **topologically transitive** if for every two [open intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) $U$ and $V$ that each contain a state of $S$, some [orbit](discrete-dynamical-systems.llms.md#def-orbit) that starts in $S \cap U$ visits $V$ at some step $k$:
>
> $${{x}^{(0)}} \in S \cap U,
> \qquad
> {{x}^{(k)}} \in V
> \tag{3}$$
>
> [\[2\]](#ref-wikipedia_chaos_theory).

> **NOTE:**
>
> **Example 2 (Doubling is not topologically transitive)**  
>
> Under $g(x) = 2x$ on $\mathbb{R}$, a positive state stays positive. So no [orbit](discrete-dynamical-systems.llms.md#def-orbit) that starts in $U = (1, 2)$ visits $V = (-2, -1)$. Therefore doubling is not [topologically transitive](#def-topologically-transitive).

> **NOTE:**
>
> **Definition 3 (Chaotic function, chaos)**  
>
> Let $S \subseteq \mathbb{R}$ be an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval).
>
> A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g : S \to S$ is **chaotic** if it has all of these properties [\[2\]](#ref-wikipedia_chaos_theory):
>
> - it is [topologically transitive](#def-topologically-transitive);
> - every [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) that contains a state of $S$ contains a [periodic point](discrete-dynamical-systems.llms.md#def-periodic-point) of $g$;
> - it has [sensitive dependence on initial conditions](#def-sensitive-dependence).

> **NOTE:**
>
> **Example 3 (Doubling is not chaotic)**  
>
> The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(x) = 2x$ on $\mathbb{R}$ has [sensitive dependence](#def-sensitive-dependence), by [Example 1](#exm-sensitive-dependence), but it is not [topologically transitive](#def-topologically-transitive), by [Example 2](#exm-topologically-transitive). So it is not [chaotic](#def-chaotic-function). Its [orbits](discrete-dynamical-systems.llms.md#def-orbit) separate, but every orbit has a simple description: it moves away from $0$, or stays there.

# 3 Proving that a logistic map is chaotic

> **NOTE:**
>
> **Lemma 1 (A logistic map with growth parameter 4 doubles an angle at every step)** Let $\theta$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and start the [logistic map](discrete-dynamical-systems.llms.md#def-logistic-map) with growth parameter $4$ from ${{x}^{(0)}} = \sin^2(\pi \theta)$. Then each step doubles the [angle](https://morrison-lab.github.io/mds/algebra-trigonometry.html#def-radian) inside the [sine](https://morrison-lab.github.io/mds/algebra-trigonometry.html#def-sine):
>
> $${{x}^{(k)}} = \sin^2(2^{k} \pi \theta)
> \quad \text{for every } k\in {\mathbb{Z}_{\geq 0}}.
> \tag{4}$$

> **NOTE:**
>
> *Proof*. [Equation 4](#eq-logistic-angle) holds at $k= 0$. One step from $\sin^2 a$, for any [angle](https://morrison-lab.github.io/mds/algebra-trigonometry.html#def-radian) $a$, gives
>
> $$\begin{aligned}
> 4 \sin^2 a {\mathopen{}\left(1 - \sin^2 a\right)\mathclose{}}
> &= 4 \sin^2 a \cos^2 a
> && \text{(} \sin^2 a + \cos^2 a = 1 \text{)}
> \\
> &= \mathopen{}\left(2 \sin a \cos a\right)\mathclose{}^2
> && \text{(collect the squares)}
> \\
> &= \sin^2 (2a).
> && \text{(double-angle identity)}
> \end{aligned}
> \tag{5}$$
>
> The last step uses $\sin(2a) = 2 \sin a \cos a$ [\[3\]](#ref-wikipedia_trigonometric_identities). So if [Equation 4](#eq-logistic-angle) holds at step $k$, then taking $a = 2^{k} \pi \theta$ shows that it holds at step $k+ 1$. By [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), it holds at every step.

> **NOTE:**
>
> **Example 4 (An orbit that returns after two steps)**  
>
> Take $\theta = 1/5$. By [Lemma 1](#lem-logistic-angle), the [orbit](discrete-dynamical-systems.llms.md#def-orbit) of $\sin^2(\pi/5) \approx 0.345$ under the [logistic map](discrete-dynamical-systems.llms.md#def-logistic-map) with growth parameter $4$ continues with
>
> $$\begin{aligned}
> {{x}^{(1)}} &= \sin^2(2\pi/5) \approx 0.905,
> \\
> {{x}^{(2)}} &= \sin^2(4\pi/5) = \sin^2(\pi/5) \approx 0.345.
> \end{aligned}
> \tag{6}$$
>
> So $\sin^2(\pi/5)$ is a [periodic point](discrete-dynamical-systems.llms.md#def-periodic-point) with period $2$.

> **NOTE:**
>
> **Theorem 1 (A logistic map with growth parameter 4 is chaotic)** The [logistic map](discrete-dynamical-systems.llms.md#def-logistic-map) with growth parameter $4$, which is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)
>
> $$g : [0, 1] \to [0, 1],
> \qquad
> g(x) = 4x\,(1 - x),
> \tag{7}$$
>
> is [chaotic](#def-chaotic-function).

> **NOTE:**
>
> *Proof*. **An [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of states holds an interval of [angles](https://morrison-lab.github.io/mds/algebra-trigonometry.html#def-radian).** Let $U$ be an [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) that contains a state of $[0, 1]$. That state is $\sin^2(\pi \theta_0)$ for some number $\theta_0$. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\sin^2(\pi \theta)$ of $\theta$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), so there are numbers $a < b$ such that
>
> $$\sin^2(\pi \theta) \in U
> \quad \text{for every } \theta \in [a, b].
> \tag{8}$$
>
> By [Lemma 1](#lem-logistic-angle), the [orbit](discrete-dynamical-systems.llms.md#def-orbit) of the state with angle $\pi\theta$ is at $\sin^2(2^{k} \pi \theta)$ after $k$ steps.
>
> **Orbits from** $U$ reach every state. Choose $k$ so large that $2^{k} (b - a) \ge 1$. As $\theta$ runs over $[a, b]$, the angle $2^{k} \pi \theta$ runs over an interval at least $\pi$ long, and the squared [sine](https://morrison-lab.github.io/mds/algebra-trigonometry.html#def-sine) takes every value in $[0, 1]$ on such an interval. So for every $y \in [0, 1]$, some orbit that starts in $U$ has ${{x}^{(k)}} = y$.
>
> **The map is [topologically transitive](#def-topologically-transitive).** Let $V$ be another open interval that contains a state $y$ of $[0, 1]$. Some orbit that starts in $U$ reaches $y$, so it visits $V$.
>
> $U$ contains a [periodic point](discrete-dynamical-systems.llms.md#def-periodic-point). Choose $k\ge 1$ so large that $(2^{k} - 1)(b - a) \ge 1$. Then there is a $\theta \in [a, b]$ for which $n = (2^{k} - 1)\,\theta$ is an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers), and
>
> $$\begin{aligned}
> {{x}^{(k)}}
> &= \sin^2(2^{k} \pi \theta)
> && \text{(}\href{#lem-logistic-angle}{\text{Lemma~1}}\text{)}
> \\
> &= \sin^2\mathopen{}\left(\pi \theta + n \pi\right)\mathclose{}
> && \text{(definition of } n \text{)}
> \\
> &= \sin^2\mathopen{}\left(\pi \theta\right)\mathclose{}
> && \text{(} \sin^2 \text{ repeats every } \pi \text{)}
> \\
> &= {{x}^{(0)}}.
> && \text{(starting state)}
> \end{aligned}
> \tag{9}$$
>
> So this orbit returns to its start, which is a [periodic point](discrete-dynamical-systems.llms.md#def-periodic-point) in $U$.
>
> **Nearby orbits separate.** Let ${{x}^{(0)}} \in [0, 1]$, and let $U$ be any [ball](vector-calculus-hessian.llms.md#def-ball) around it. At some step $k$, one orbit that starts in $U$ is at $0$ and another is at $1$. The state ${{x}^{(k)}}$ is at least $1/2$ away from one of them. So $g$ has [sensitive dependence on initial conditions](#def-sensitive-dependence), with $c = 1/2$.

> **NOTE:**
>
> **Example 5 (A short interval of starting sizes spreads over every size)** [Figure 2](#fig-logistic-map-spreads) starts $200$ populations in $[0.1, 0.1001]$ and runs the [logistic map](discrete-dynamical-systems.llms.md#def-logistic-map) with growth parameter $4$. For several years they look like one population. From year $14$ on they are spread over all of $[0, 1]$. A forecaster who knows only that the population started in $[0.1, 0.1001]$ can say its size in year $5$, but nothing useful about year $15$, although the rule has no randomness in it.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > spread_starts <- seq(0.1, 0.1001, length.out = 200)
> > spread_years <- seq_len(20)
> > spread_runs <- purrr::map(spread_starts, \(start) {
> >   size <- purrr::accumulate(
> >     spread_years,
> >     \(previous, year) 4 * previous * (1 - previous),
> >     .init = start
> >   )
> >   tibble::tibble(year = 0:20, size = size)
> > })
> > spread_data <- spread_runs |>
> >   purrr::list_rbind() |>
> >   labelled::set_variable_labels(year = "Year", size = "Population size")
> >
> > spread_data |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = year, y = size) +
> >   ggplot2::geom_point(color = "#0072B2", size = 1, alpha = 0.4)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > spread_sizes = np.linspace(0.1, 0.1001, 200)
> > fig, ax = plt.subplots(layout="constrained")
> > for year in range(21):
> >     spread_year = np.full(200, year)
> >     ax.scatter(spread_year, spread_sizes, s=6, alpha=0.4, color="#0072B2")
> >     spread_sizes = 4 * spread_sizes * (1 - spread_sizes)
> > ax.set_xlabel("Year")
> > ax.set_ylabel("Population size")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![A scatter plot of population size against year from 0 to 20, for 200 populations that all start between 0.1 and 0.1001. In each of the first six years the points sit on top of each other as one dot. The dots then stretch into longer and longer vertical streaks, and from year 14 on the points are spread over the whole range from 0 to 1.](chaos_files/figure-html/logistic-map-spreads-r-3.png)](chaos_files/figure-html/logistic-map-spreads-r-3.png "Figure 2: 200 populations under the logistic map with growth parameter 4, all started in [0.1, 0.1001]")
> >
> > ## Python
> >
> > [![A scatter plot of population size against year from 0 to 20, for 200 populations that all start between 0.1 and 0.1001. In each of the first six years the points sit on top of each other as one dot. The dots then stretch into longer and longer vertical streaks, and from year 14 on the points are spread over the whole range from 0 to 1.](chaos_files/figure-html/logistic-map-spreads-python-1.png)](chaos_files/figure-html/logistic-map-spreads-python-1.png "Figure 2: 200 populations under the logistic map with growth parameter 4, all started in [0.1, 0.1001]")
> >
> > Figure 2: $200$ populations under the [logistic map](discrete-dynamical-systems.llms.md#def-logistic-map) with growth parameter $4$, all started in $[0.1, 0.1001]$

# 4 Measuring how fast orbits separate

> **NOTE:**
>
> **Definition 4 (Lyapunov exponent)**  
>
> Let $g : S \to S$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), with [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(x)$ at each state $x$, and let the derivative be nonzero at every state that the [orbit](discrete-dynamical-systems.llms.md#def-orbit) of ${{x}^{(0)}}$ visits. The **Lyapunov exponent** of that orbit is the long-run [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the size of the derivative $g'$ along it, when this [limit exists](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit):
>
> $$\lambda\mathopen{}\left({{x}^{(0)}}\right)\mathclose{} = \lim_{K \to \infty} \frac{1}{K} \sum_{k= 0}^{K - 1} {\operatorname{log}\mathopen{}\left\{\mathopen{}\left|g'\mathopen{}\left({{x}^{(k)}}\right)\mathclose{}\right|\mathclose{}\right\}\mathclose{}}
> \tag{10}$$
>
> [\[4\]](#ref-wiktionary_lyapunov_exponent), [\[5\]](#ref-wikipedia_lyapunov_exponent).

> **NOTE:**
>
> **Proposition 1 (The Lyapunov exponent measures how fast the distance between nearby orbits grows)** Let $g : \mathbb{R}\to \mathbb{R}$ be [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable), and let the [orbit](discrete-dynamical-systems.llms.md#def-orbit) of ${{x}^{(0)}}$ have a [Lyapunov exponent](#def-lyapunov-exponent) $\lambda$. Let $h_K$ be the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that applies $g$ to a starting state $K$ times, so that $h_K'\mathopen{}\left({{x}^{(0)}}\right)\mathclose{}$ is the factor by which $K$ steps multiply a very small starting distance. Then this factor grows at the speed that $\lambda$ gives: its [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) changes by $\lambda$ per step, on [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean):
>
> $$\lim_{K \to \infty} \frac{1}{K} {\operatorname{log}\mathopen{}\left\{\mathopen{}\left|h_K'\mathopen{}\left({{x}^{(0)}}\right)\mathclose{}\right|\mathclose{}\right\}\mathclose{}} = \lambda.
> \tag{11}$$

> **NOTE:**
>
> *Proof*. By the [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule), the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $K$ repeats of $g$ has one factor for each step:
>
> $$h_K'\mathopen{}\left({{x}^{(0)}}\right)\mathclose{} = \prod_{k= 0}^{K - 1} g'\mathopen{}\left({{x}^{(k)}}\right)\mathclose{}.
> \tag{12}$$
>
> Taking the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the size of both sides turns the factors into terms of a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), so
>
> $$\frac{1}{K} {\operatorname{log}\mathopen{}\left\{\mathopen{}\left|h_K'\mathopen{}\left({{x}^{(0)}}\right)\mathclose{}\right|\mathclose{}\right\}\mathclose{}}
> = \frac{1}{K} \sum_{k= 0}^{K - 1} {\operatorname{log}\mathopen{}\left\{\mathopen{}\left|g'\mathopen{}\left({{x}^{(k)}}\right)\mathclose{}\right|\mathclose{}\right\}\mathclose{}}.
> \tag{13}$$
>
> As $K$ grows, the right side tends to $\lambda$, by [Definition 4](#def-lyapunov-exponent).

> **NOTE:**
>
> **Example 6 (Growth parameters that make orbits separate)** [Figure 3](#fig-lyapunov-logistic) estimates the [Lyapunov exponent](#def-lyapunov-exponent) of the [logistic map](discrete-dynamical-systems.llms.md#def-logistic-map) for growth parameters from $2.5$ to $4$.
>
> - Where it is negative, nearby [orbits](discrete-dynamical-systems.llms.md#def-orbit) come together. For those growth parameters the [bifurcation diagram](discrete-dynamical-systems.llms.md#fig-bifurcation-diagram) shows a few separate sizes.
> - Where it is positive, nearby orbits separate. For those growth parameters the bifurcation diagram shows filled bands.
>
> At growth parameter $4$ the estimate is close to ${\operatorname{log}\mathopen{}\left\{2\right\}\mathclose{}} \approx 0.693$: a typical step doubles the distance, in the sense that the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the factor is ${\operatorname{log}\mathopen{}\left\{2\right\}\mathclose{}}$. [Lemma 1](#lem-logistic-angle) explains why, since each step doubles the [angle](https://morrison-lab.github.io/mds/algebra-trigonometry.html#def-radian).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > exponent_rates <- seq(2.5, 4, by = 0.002)
> > exponent_years <- seq_len(2100)
> > exponent_start <- 0 * exponent_rates + 0.1
> > exponent_sizes <- purrr::accumulate(
> >   exponent_years,
> >   \(previous, year) exponent_rates * previous * (1 - previous),
> >   .init = exponent_start
> > )
> > exponent_logs <- exponent_sizes |>
> >   tail(2000) |>
> >   purrr::map(\(size) {
> >     slope <- abs(exponent_rates * (1 - 2 * size))
> >     log(slope)
> >   })
> > exponent_totals <- purrr::reduce(exponent_logs, `+`)
> > exponent_data <- tibble::tibble(rate = exponent_rates) |>
> >   dplyr::mutate(exponent = exponent_totals / 2000) |>
> >   labelled::set_variable_labels(
> >     rate = "Growth parameter, r", exponent = "Lyapunov exponent"
> >   )
> >
> > exponent_window <- c(-2, 1)
> > exponent_data |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = rate, y = exponent) +
> >   ggplot2::geom_hline(yintercept = 0, linetype = "dashed") +
> >   ggplot2::geom_line(color = "#0072B2") +
> >   ggplot2::coord_cartesian(ylim = exponent_window)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > exponent_rates = np.linspace(2.5, 4, 751)
> > exponent_sizes = np.full_like(exponent_rates, 0.1)
> > exponent_totals = np.zeros_like(exponent_rates)
> > for year in range(2101):
> >     if year > 100:
> >         slopes = np.abs(exponent_rates * (1 - 2 * exponent_sizes))
> >         exponent_totals += np.log(slopes)
> >     exponent_sizes = exponent_rates * exponent_sizes * (1 - exponent_sizes)
> > exponents = exponent_totals / 2000
> > fig, ax = plt.subplots(layout="constrained")
> > ax.axhline(0, color="black", linestyle="--")
> > ax.plot(exponent_rates, exponents, color="#0072B2")
> > ax.set_ylim(-2, 1)
> > #> (-2.0, 1.0)
> > ax.set_xlabel("Growth parameter, r")
> > ax.set_ylabel("Lyapunov exponent")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Line plot of the average log derivative against the growth parameter from 2.5 to 4, with a dashed line at 0. The curve starts below 0, touches 0 at growth parameter 3 and again near 3.45, and dips between them. From about 3.57 on it is mostly above 0, with sharp dips below 0, the widest near 3.84. It ends at about 0.69 at growth parameter 4. The axis stops at -2, which cuts off a dip near growth parameter 3.24.](chaos_files/figure-html/lyapunov-logistic-r-3.png)](chaos_files/figure-html/lyapunov-logistic-r-3.png "Figure 3: The Lyapunov exponent of the logistic map, estimated from years 101 to 2100 of the orbit of 0.1. The axis stops at -2, which cuts off a dip near growth parameter 3.24.")
> >
> > ## Python
> >
> > [![Line plot of the average log derivative against the growth parameter from 2.5 to 4, with a dashed line at 0. The curve starts below 0, touches 0 at growth parameter 3 and again near 3.45, and dips between them. From about 3.57 on it is mostly above 0, with sharp dips below 0, the widest near 3.84. It ends at about 0.69 at growth parameter 4. The axis stops at -2, which cuts off a dip near growth parameter 3.24.](chaos_files/figure-html/lyapunov-logistic-python-1.png)](chaos_files/figure-html/lyapunov-logistic-python-1.png "Figure 3: The Lyapunov exponent of the logistic map, estimated from years 101 to 2100 of the orbit of 0.1. The axis stops at -2, which cuts off a dip near growth parameter 3.24.")
> >
> > Figure 3: The [Lyapunov exponent](#def-lyapunov-exponent) of the [logistic map](discrete-dynamical-systems.llms.md#def-logistic-map), estimated from years $101$ to $2100$ of the [orbit](discrete-dynamical-systems.llms.md#def-orbit) of $0.1$. The axis stops at $-2$, which cuts off a dip near growth parameter $3.24$.

> **NOTE:**
>
> **Example 7 (Measuring ten times more precisely extends the forecast by about three steps)**  
>
> Suppose that a starting state is known to within $\delta$, and that the distance between nearby [orbits](discrete-dynamical-systems.llms.md#def-orbit) grows by the factor ${\operatorname{exp}\mathopen{}\left\{\lambda\right\}\mathclose{}}$ at each step while it is small. It then reaches a size $c$ after about $k$ steps, where $\delta\,{\operatorname{exp}\mathopen{}\left\{\lambda k\right\}\mathclose{}} = c$, so
>
> $$k\approx \frac{{\operatorname{log}\mathopen{}\left\{c / \delta\right\}\mathclose{}}}{\lambda}.
> \tag{14}$$
>
> In [Exercise 1](#exr-close-starts), $\delta= 0.000001$ and $c = 0.5$. [Example 6](#exm-lyapunov-logistic) gives $\lambda \approx {\operatorname{log}\mathopen{}\left\{2\right\}\mathclose{}}$:
>
> $$k\approx \frac{{\operatorname{log}\mathopen{}\left\{500\,000\right\}\mathclose{}}}{{\operatorname{log}\mathopen{}\left\{2\right\}\mathclose{}}} \approx 18.9.
> \tag{15}$$
>
> The two populations first differed by more than $0.5$ in year 19. Measuring the start ten times more precisely adds only ${\operatorname{log}\mathopen{}\left\{10\right\}\mathclose{}} / {\operatorname{log}\mathopen{}\left\{2\right\}\mathclose{}} \approx 3.3$ years.

# 5 Finding chaos in a differential equation

> **NOTE:**
>
> **Definition 5 (Lorenz system)** Let $\sigma$, $\rho$, and $\beta$ be positive numbers. The **Lorenz system** is the [differential equation](differential-equations.llms.md#def-differential-equation) for a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $(x, y, z) \in \mathbb{R}^3$ that changes with time $t$ by
>
> $$\begin{aligned}
> \frac{d x(t)}{d t} &= \sigma\,\mathopen{}\left\{y(t) - x(t)\right\}\mathclose{}
> \\
> \frac{d y(t)}{d t} &= x(t)\,\mathopen{}\left\{\rho - z(t)\right\}\mathclose{} - y(t)
> \\
> \frac{d z(t)}{d t} &= x(t)\,y(t) - \beta\,z(t)
> \end{aligned}
> \tag{16}$$
>
> [\[6\]](#ref-wikipedia_lorenz_system).

> **NOTE:**
>
> **Example 8 (Two almost equal starts for a model of the weather)** Lorenz [\[7\]](#ref-lorenz1963deterministic) studied the [Lorenz system](#def-lorenz-system) as a simple model of moving air, with
>
> $$\sigma = 10,
> \qquad
> \rho = 28,
> \qquad
> \beta = \frac{8}{3}.
> \tag{17}$$
>
> The figures show two runs of [Euler’s method](differential-equations.llms.md#def-euler-method) for this system, with time step $0.001$. One starts at $(1, 1, 1)$ and the other at $(1.00001, 1, 1)$.
>
> In [Figure 4](#fig-lorenz-distance), the distance between them hardly grows at first. From about time $12$ to time $25$ it grows more than a millionfold. On the logarithmic axis that climb is roughly a straight line, which is [exponential growth](https://morrison-lab.github.io/mds/calculus-exponential-growth.html#def-exponential-growth). It stops when the distance is about as large as the region where the two runs move.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > lorenz_steps <- seq_len(30000)
> > lorenz_kept <- seq(1, 30001, by = 10)
> > lorenz_first <- c(1, 1, 1)
> > lorenz_second <- c(1.00001, 1, 1)
> > lorenz_starts <- list(lorenz_first, lorenz_second)
> > lorenz_runs <- purrr::map(lorenz_starts, \(start) {
> >   points <- purrr::accumulate(
> >     lorenz_steps,
> >     \(p, step) {
> >       change <- c(
> >         10 * (p[2] - p[1]),
> >         p[1] * (28 - p[3]) - p[2],
> >         p[1] * p[2] - 8 / 3 * p[3]
> >       )
> >       p + 0.001 * change
> >     },
> >     .init = start
> >   )
> >   points[lorenz_kept] |>
> >     purrr::map(\(p) tibble::tibble(x = p[1], y = p[2], z = p[3])) |>
> >     purrr::list_rbind() |>
> >     dplyr::mutate(time = 0.001 * (lorenz_kept - 1))
> > })
> > lorenz_gap <- lorenz_runs[[1]] - lorenz_runs[[2]]
> > lorenz_distance <- lorenz_runs[[1]] |>
> >   dplyr::mutate(
> >     distance = sqrt(lorenz_gap$x^2 + lorenz_gap$y^2 + lorenz_gap$z^2)
> >   ) |>
> >   labelled::set_variable_labels(time = "Time", distance = "Distance")
> >
> > lorenz_distance |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = time, y = distance) +
> >   ggplot2::geom_line(color = "#0072B2") +
> >   ggplot2::scale_y_log10()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > lorenz_points = np.array([[1, 1, 1], [1.00001, 1, 1]])
> > lorenz_path = [lorenz_points]
> > for step in range(30000):
> >     x, y, z = lorenz_points.T
> >     change = np.column_stack(
> >         [10 * (y - x), x * (28 - z) - y, x * y - 8 / 3 * z]
> >     )
> >     lorenz_points = lorenz_points + 0.001 * change
> >     lorenz_path.append(lorenz_points)
> > lorenz_path = np.array(lorenz_path)[::10]
> > lorenz_time = 0.01 * np.arange(3001)
> > lorenz_gap = lorenz_path[:, 0] - lorenz_path[:, 1]
> > lorenz_distance = np.linalg.norm(lorenz_gap, axis=1)
> > fig, ax = plt.subplots(layout="constrained")
> > ax.semilogy(lorenz_time, lorenz_distance, color="#0072B2")
> > ax.set_xlabel("Time")
> > ax.set_ylabel("Distance")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Line plot of the distance between two runs against time from 0 to 30, on a logarithmic distance axis. The distance starts at 0.00001, and after a short spike stays near that size until time 12. It then climbs, with many ups and downs, to about 20 at time 25. After that it stops growing and swings between about 8 and 40.](chaos_files/figure-html/lorenz-distance-r-3.png)](chaos_files/figure-html/lorenz-distance-r-3.png "Figure 4: The distance between two runs of Euler’s method for the Lorenz system that start 0.00001 apart")
> >
> > ## Python
> >
> > [![Line plot of the distance between two runs against time from 0 to 30, on a logarithmic distance axis. The distance starts at 0.00001, and after a short spike stays near that size until time 12. It then climbs, with many ups and downs, to about 20 at time 25. After that it stops growing and swings between about 8 and 40.](chaos_files/figure-html/lorenz-distance-python-1.png)](chaos_files/figure-html/lorenz-distance-python-1.png "Figure 4: The distance between two runs of Euler’s method for the Lorenz system that start 0.00001 apart")
> >
> > Figure 4: The distance between two runs of [Euler’s method](differential-equations.llms.md#def-euler-method) for the [Lorenz system](#def-lorenz-system) that start $0.00001$ apart
>
> By then the two runs no longer follow each other in [Figure 5](#fig-lorenz-3d), although both keep tracing the same two wings.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > lorenz_late <- purrr::map(lorenz_runs, \(run) dplyr::filter(run, time >= 25))
> > lorenz_line <- list(color = "#0072B2")
> > lorenz_dots <- list(color = "#D55E00", size = 2)
> > lorenz_x <- list(title = "First coordinate, x")
> > lorenz_y <- list(title = "Second coordinate, y")
> > lorenz_z <- list(title = "Third coordinate, z")
> > lorenz_eye <- list(x = 1.3, y = -1.8, z = 0.6)
> > lorenz_camera <- list(eye = lorenz_eye)
> > lorenz_scene <- list(
> >   xaxis = lorenz_x,
> >   yaxis = lorenz_y,
> >   zaxis = lorenz_z,
> >   camera = lorenz_camera,
> >   aspectmode = "cube"
> > )
> > lorenz_title <- list(text = "Starting x")
> > lorenz_legend <- list(orientation = "h", title = lorenz_title)
> >
> > lorenz_widget <- plotly::plot_ly(type = "scatter3d", height = 480) |>
> >   plotly::add_trace(
> >     data = lorenz_late[[1]], x = ~x, y = ~y, z = ~z,
> >     name = "1", mode = "lines", line = lorenz_line
> >   ) |>
> >   plotly::add_trace(
> >     data = lorenz_late[[2]], x = ~x, y = ~y, z = ~z,
> >     name = "1.00001", mode = "markers", marker = lorenz_dots
> >   ) |>
> >   plotly::layout(scene = lorenz_scene, legend = lorenz_legend)
> > lorenz_alt <- knitr::opts_current$get("fig.alt")
> > htmltools::div(role = "img", "aria-label" = lorenz_alt, lorenz_widget)
> > ```
> >
> > Figure 5: Two runs of [Euler’s method](differential-equations.llms.md#def-euler-method) for the [Lorenz system](#def-lorenz-system) that start $0.00001$ apart, from time $25$ to $30$
>
> Neither run stays close to the exact [solution](differential-equations.llms.md#def-ode-solution) with the same start. Every step of Euler’s method lands a little away from the solution, and those small distances grow as the difference between the two starts does. [Table 2](#tbl-lorenz-error) compares the first run with a more accurate method, the classical fourth-order Runge–Kutta method [\[8\]](#ref-wikipedia_runge_kutta_methods), with the same time step.
>
> Show code
>
> ``` downlit
> lorenz_change <- function(p) {
>   c(
>     10 * (p[2] - p[1]),
>     p[1] * (28 - p[3]) - p[2],
>     p[1] * p[2] - 8 / 3 * p[3]
>   )
> }
> runge_kutta_step <- function(p, step) {
>   k1 <- lorenz_change(p)
>   k2 <- lorenz_change(p + 0.0005 * k1)
>   k3 <- lorenz_change(p + 0.0005 * k2)
>   k4 <- lorenz_change(p + 0.001 * k3)
>   p + 0.001 / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
> }
> accurate_points <- purrr::accumulate(
>   lorenz_steps,
>   runge_kutta_step,
>   .init = lorenz_first
> )
> accurate_run <- accurate_points[lorenz_kept] |>
>   purrr::map(\(p) tibble::tibble(x = p[1], y = p[2], z = p[3])) |>
>   purrr::list_rbind() |>
>   dplyr::mutate(time = 0.001 * (lorenz_kept - 1))
> euler_gap <- lorenz_runs[[1]] - accurate_run
> euler_error <- lorenz_runs[[1]] |>
>   dplyr::mutate(
>     error = sqrt(euler_gap$x^2 + euler_gap$y^2 + euler_gap$z^2)
>   )
> over_one <- euler_error |>
>   dplyr::filter(error > 1) |>
>   dplyr::slice_head(n = 1)
> over_five <- euler_error |>
>   dplyr::filter(error > 5) |>
>   dplyr::slice_head(n = 1)
> dplyr::bind_rows("1" = over_one, "5" = over_five, .id = "distance") |>
>   dplyr::select(distance, time) |>
>   knitr::kable(digits = 1, col.names = c("Distance", "Time"))
> ```
>
> > **NOTE:**
> >
> > | Distance | Time |
> > |:---------|-----:|
> > | 1        |  5.1 |
> > | 5        | 12.2 |
> >
> > Table 2: The first time at which the Euler run from (1, 1, 1) is more than each distance away from a fourth-order Runge–Kutta run
>
> So the figures show how the Lorenz system behaves, not where a solution is at time $25$.

# 6 Further reading

- Strogatz [\[9\]](#ref-strogatz2018nonlinear) covers the [Lorenz system](#def-lorenz-system) in Chapter 9 and the [Lyapunov exponent](#def-lyapunov-exponent) of a map in Chapter 10.
- Lorenz [\[7\]](#ref-lorenz1963deterministic) is the paper that found [sensitive dependence](#def-sensitive-dependence) in a model of the weather, and asked what that implies for long-range forecasts.

# Definitions on this page

- [Definition 1 (Sensitive dependence on initial conditions)](#def-sensitive-dependence)
- [Definition 2 (Topologically transitive function)](#def-topologically-transitive)
- [Definition 3 (Chaotic function, chaos)](#def-chaotic-function)
- [Definition 4 (Lyapunov exponent)](#def-lyapunov-exponent)
- [Definition 5 (Lorenz system)](#def-lorenz-system)

# References

\[1\]

Wikipedia contributors, “Butterfly effect — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Butterfly_effect>

\[2\]

Wikipedia contributors, “Chaos theory — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Chaos_theory>

\[3\]

Wikipedia contributors, “List of trigonometric identities — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/List_of_trigonometric_identities>

\[4\]

Wiktionary contributors, “Lyapunov exponent — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/Lyapunov_exponent>

\[5\]

Wikipedia contributors, “Lyapunov exponent — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Lyapunov_exponent>

\[6\]

Wikipedia contributors, “Lorenz system — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Lorenz_system>

\[7\]

E. N. Lorenz, “Deterministic nonperiodic flow,” *Journal of the Atmospheric Sciences*, vol. 20, no. 2, pp. 130–141, 1963, doi: [10.1175/1520-0469(1963)020\<0130:DNF\>2.0.CO;2](https://doi.org/10.1175/1520-0469(1963)020%3C0130:DNF%3E2.0.CO;2).

\[8\]

Wikipedia contributors, “Runge–kutta methods — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods>

\[9\]

S. H. Strogatz, *Nonlinear dynamics and chaos: With applications to physics, biology, chemistry, and engineering*, Second. CRC Press, 2018. doi: [10.1201/9780429492563](https://doi.org/10.1201/9780429492563).

Back to top
