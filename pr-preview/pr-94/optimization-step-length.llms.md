# Step Length and Momentum

Code

Published

Last modified: 2027-01-01 10:06:41 (PST)

# 1 Choosing the step length

> **NOTE:**
>
> **Exercise 1 (Match a step on a scaled function)** Let ${f\mathopen{}\left(x\right)\mathclose{}} = x^2$. One step of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) on $3 f$, from ${{x}^{(0)}} = 2$ with [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $0.1$, goes to some [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) ${{x}^{(1)}}$.
>
> Which step length takes gradient descent on $f$ itself from ${{x}^{(0)}}$ to the same point?

> **NOTE:**
>
> *Solution 1*. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $3 f$ is $6 x$, which is $12$ at $x= 2$. So the step on $3 f$ goes to:
>
> $$\begin{aligned}
> {{x}^{(1)}}
> &= 2 - 0.1 \cdot 12
> && \text{(definition of gradient descent)}
> \\
> &= 0.8
> && \text{(subtract)}
> \end{aligned}
> \tag{1}$$
>
> The derivative of $f$ is $2 x$, which is $4$ at $x= 2$. A step on $f$ with [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$ goes to the same [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) when:
>
> $$\begin{aligned}
> 2 - 4 s&= 0.8
> && \text{(set the two points equal)}
> \\
> 4 s&= 1.2
> && \text{(add } 4 s- 0.8 \text{ to both sides)}
> \\
> s&= 0.3
> && \text{(divide by } 4 \text{)}
> \end{aligned}
> \tag{2}$$
>
> The matching step length is $3$ times the first one.

> **NOTE:**
>
> **Theorem 1 (Scaling a function has the same effect as scaling its step lengths)** Let $f: \mathbb{R}^{p} \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), and let $c$ be a positive number. Let ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}, {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(1)}}, \ldots$ be the [iterates](optimization-newton.llms.md#def-iterate) of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) on $cf$ with [step lengths](optimization-gradient-descent.llms.md#def-gradient-descent) ${{s}^{(0)}}, {{s}^{(1)}}, \ldots$. Then the same [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) are the iterates of gradient descent on $f$ from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$ with step lengths $c{{s}^{(0)}}, c{{s}^{(1)}}, \ldots$:
>
> $${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}} = {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathopen{}\left(c{{s}^{(t)}}\right)\mathclose{} \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}}
> \tag{3}$$

> **NOTE:**
>
> *Proof*. Each [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $c{{s}^{(t)}}$ is positive, because $c$ and ${{s}^{(t)}}$ are. For every $t$:
>
> $$\begin{aligned}
> {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}}
> &= {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - {{s}^{(t)}} \, \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} \mathopen{}\left(cf\right)\mathclose{}\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}
> && \text{(gradient descent on } cf\text{)}
> \\
> &= {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - {{s}^{(t)}} \mathopen{}\left(c\, \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}}\right)\mathclose{}
> && \text{(constant multiple rule for each partial derivative)}
> \\
> &= {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathopen{}\left(c{{s}^{(t)}}\right)\mathclose{} \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}}
> && \text{(regroup the scalar factors)}
> \end{aligned}
> \tag{4}$$
>
> The last line is the update of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) on $f$ with step length $c{{s}^{(t)}}$.

> **NOTE:**
>
> **Example 1 (A sum needs a shorter step than an average)** Let $f$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the squared differences between $x$ and the numbers $1$, $3$, and $5$:
>
> $${f\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}\tfrac{1}{3} \mathopen{}\left({\mathopen{}\left(x - 1\right)\mathclose{}}^2 + {\mathopen{}\left(x - 3\right)\mathclose{}}^2 + {\mathopen{}\left(x - 5\right)\mathclose{}}^2\right)\mathclose{}
> \tag{5}$$
>
> The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the squared differences is $3 f$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of the average is:
>
> $$\begin{aligned}
> f'\mathopen{}\left(x\right)\mathclose{}
> &= \tfrac{1}{3} \mathopen{}\left(2 {\mathopen{}\left(x - 1\right)\mathclose{}} + 2 {\mathopen{}\left(x - 3\right)\mathclose{}} + 2 {\mathopen{}\left(x - 5\right)\mathclose{}}\right)\mathclose{}
> && \text{(differentiate each term)}
> \\
> &= \tfrac{1}{3} \mathopen{}\left(6 x- 18\right)\mathclose{}
> && \text{(collect terms)}
> \\
> &= 2 {\mathopen{}\left(x - 3\right)\mathclose{}}
> && \text{(factor)}
> \end{aligned}
> \tag{6}$$
>
> It is negative for $x< 3$ and positive for $x> 3$, so the average has its [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) at $3$, and so does the sum, which is a positive multiple of it.
>
> A step of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) on $f$ with [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $0.4$ multiplies the difference from the minimizer by $1 - 0.8 = 0.2$.
>
> By [Theorem 1](#thm-scaled-function-step) with $c= 3$:
>
> - The step length $0.4 / 3$ on the sum gives the same [iterates](optimization-newton.llms.md#def-iterate) as $0.4$ on the average.
> - The step length $0.4$ on the sum gives the same iterates as $1.2$ on the average. Each step multiplies the difference from the minimizer by $1 - 2.4 = -1.4$, so the iterates move away from it.
>
> [Figure 1](#fig-scaled-function-step) plots all three.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > iteration_sf <- 0:4
> > average_sf <- tibble::tibble(
> >   iteration = iteration_sf,
> >   `distance from the minimizer` = 3 * 0.2^iteration_sf,
> >   run = "average, 0.4"
> > )
> > sum_short_sf <- dplyr::mutate(average_sf, run = "sum, 0.4/3")
> > sum_long_sf <- tibble::tibble(
> >   iteration = iteration_sf,
> >   `distance from the minimizer` = 3 * 1.4^iteration_sf,
> >   run = "sum, 0.4"
> > )
> > runs_sf <- dplyr::bind_rows(average_sf, sum_short_sf, sum_long_sf)
> > colours_sf <- c(
> >   "average, 0.4" = "#0072B2", "sum, 0.4/3" = "#009E73", "sum, 0.4" = "#D55E00"
> > )
> > shapes_sf <- c("average, 0.4" = 1, "sum, 0.4/3" = 16, "sum, 0.4" = 17)
> > sizes_sf <- c("average, 0.4" = 5, "sum, 0.4/3" = 2, "sum, 0.4" = 2.5)
> > runs_sf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = iteration, y = `distance from the minimizer`) +
> >   ggplot2::aes(colour = run, shape = run, size = run) +
> >   ggplot2::geom_line(linewidth = 0.6) +
> >   ggplot2::geom_point() +
> >   ggplot2::scale_y_log10() +
> >   ggplot2::scale_colour_manual(values = colours_sf) +
> >   ggplot2::scale_shape_manual(values = shapes_sf) +
> >   ggplot2::scale_size_manual(values = sizes_sf) +
> >   ggplot2::labs(colour = NULL, shape = NULL, size = NULL) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > iteration_sf = np.arange(5)
> > shrinking_sf = 3 * 0.2**iteration_sf
> > growing_sf = 3 * 1.4**iteration_sf
> > fig, ax = plt.subplots(figsize=(7, 3.5), layout="constrained")
> > ax.plot(iteration_sf, shrinking_sf, "o-", color="#0072B2", markersize=11,
> >         markerfacecolor="none", label="average, 0.4")
> > ax.plot(iteration_sf, shrinking_sf, "o-", color="#009E73", markersize=5,
> >         label="sum, 0.4/3")
> > ax.plot(iteration_sf, growing_sf, "^-", color="#D55E00", label="sum, 0.4")
> > ax.set_yscale("log")
> > ax.set_xticks(iteration_sf)
> > ax.set_xlabel("iteration")
> > ax.set_ylabel("distance from the minimizer")
> > fig.legend(loc="outside lower center", ncol=3)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Line plot of the distance from the minimizer, on a log scale, against the iteration, from 0 to 4. All three series start at 3. The average with step length 0.4, drawn as large open blue circles, and the sum with step length 0.4/3, drawn as small green points inside them, fall together in a straight line to about 0.005. The sum with step length 0.4, drawn as vermilion triangles, rises in a straight line to about 11.5.](optimization-step-length_files/figure-html/scaled-function-step-r-1.png)](optimization-step-length_files/figure-html/scaled-function-step-r-1.png "Figure 1: Four steps of gradient descent from {{x}^{(0)}} = 0 on the average and on the sum of the squared differences in Example 1. The legend gives the function and the step length. The average with 0.4 (large open blue markers) and the sum with 0.4/3 (small green markers) are at the same distance from the minimizer at every step. The sum with 0.4 (vermilion triangles) moves away from it.")
> >
> > ## Python
> >
> > [![Line plot of the distance from the minimizer, on a log scale, against the iteration, from 0 to 4. All three series start at 3. The average with step length 0.4, drawn as large open blue circles, and the sum with step length 0.4/3, drawn as small green points inside them, fall together in a straight line to about 0.005. The sum with step length 0.4, drawn as vermilion triangles, rises in a straight line to about 11.5.](optimization-step-length_files/figure-html/scaled-function-step-python-1.png)](optimization-step-length_files/figure-html/scaled-function-step-python-1.png "Figure 1: Four steps of gradient descent from {{x}^{(0)}} = 0 on the average and on the sum of the squared differences in Example 1. The legend gives the function and the step length. The average with 0.4 (large open blue markers) and the sum with 0.4/3 (small green markers) are at the same distance from the minimizer at every step. The sum with 0.4 (vermilion triangles) moves away from it.")
> >
> > Figure 1: Four steps of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) from ${{x}^{(0)}} = 0$ on the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) and on the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the squared differences in [Example 1](#exm-scaled-function-step). The legend gives the function and the [step length](optimization-gradient-descent.llms.md#def-gradient-descent). The average with $0.4$ (large open blue markers) and the sum with $0.4/3$ (small green markers) are at the same distance from the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) at every step. The sum with $0.4$ (vermilion triangles) moves away from it.

> **NOTE:**
>
> **Exercise 2 (The values along one negative gradient)** Let ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \tfrac{1}{2} x_1^2 + 2 x_2^2$ for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {\mathopen{}\left(x_1, x_2\right)\mathclose{}}^{\top}$. At ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} = {\mathopen{}\left(4, 1\right)\mathclose{}}^{\top}$, $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}\right)\mathclose{}} = {\mathopen{}\left(4, 4\right)\mathclose{}}^{\top}$.
>
> [Exact line search](optimization-gradient-descent.llms.md#def-exact-line-search) compares the values of $f$ along the negative [gradient](vector-calculus-gradients.llms.md#def-vector-derivative).
>
> Express $\phi\mathopen{}\left(s\right)\mathclose{} \stackrel{\text{def}}{=}{f\mathopen{}\left({\mathopen{}\left(4, 1\right)\mathclose{}}^{\top} - s\, {\mathopen{}\left(4, 4\right)\mathclose{}}^{\top}\right)\mathclose{}}$ as a [polynomial](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial) in the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$.

> **NOTE:**
>
> *Solution 2*. $$\begin{aligned}
> \phi\mathopen{}\left(s\right)\mathclose{}
> &= {f\mathopen{}\left({\mathopen{}\left(4 {\mathopen{}\left(1 - s\right)\mathclose{}}, \; 1 - 4 s\right)\mathclose{}}^{\top}\right)\mathclose{}}
> && \text{(subtract in each entry)}
> \\
> &= \tfrac{1}{2} {\mathopen{}\left(4 - 4 s\right)\mathclose{}}^2 + 2 {\mathopen{}\left(1 - 4 s\right)\mathclose{}}^2
> && \text{(definition of } f\text{)}
> \\
> &= 8 - 16 s+ 8 s^2 + 2 - 16 s+ 32 s^2
> && \text{(expand the squares)}
> \\
> &= 10 - 32 s+ 40 s^2
> && \text{(collect powers of } s\text{)}
> \end{aligned}
> \tag{7}$$

> **NOTE:**
>
> **Theorem 2 (A quadratic is a parabola along its negative gradient)** Let $\mathbf{S}$ be a $p\times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}, {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} \in \mathbb{R}^{p}$, and let ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. Suppose that the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\stackrel{\text{def}}{=}\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}}$ is not $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. Then for every $s$:
>
> $${f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right)\mathclose{}}
> = {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} - s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2 + \tfrac{1}{2} s^2 \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}},
> \tag{8}$$
>
> which is a [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-parabola) in $s$ that opens upward, and [exact line search](optimization-gradient-descent.llms.md#def-exact-line-search) chooses
>
> $${{s}^{(t)}} = \frac{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}.
> \tag{9}$$

> **NOTE:**
>
> *Proof*. As in the proof of [Theorem 3 in Newton’s Method](optimization-newton.llms.md#thm-newton-quadratic), $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}= \mathbf{S}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$. So:
>
> $$\begin{aligned}
> &{f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right)\mathclose{}}
> \\
> &= \tfrac{1}{2}\,{\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right)\mathclose{}}^{\top} \mathbf{S} \mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right)\mathclose{} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \cdot \mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right)\mathclose{}
> && \text{(definition of } f\text{)}
> \\
> &= {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} - s\, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathbf{S}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} + s\, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} + \tfrac{1}{2} s^2 \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}
> && \text{(expand; } \mathbf{S}\text{ is symmetric)}
> \\
> &= {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} - s\, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathopen{}\left(\mathbf{S}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{} + \tfrac{1}{2} s^2 \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}
> && \text{(factor out } s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\text{)}
> \\
> &= {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} - s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2 + \tfrac{1}{2} s^2 \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}
> && \text{(} \mathbf{S}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\text{)}
> \end{aligned}
> \tag{10}$$
>
> Because $\mathbf{S}$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ is not zero, $s^2$ is multiplied by a positive number, and the [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-parabola) opens upward. Its lowest [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) is where its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) in $s$ is zero:
>
> $$\begin{aligned}
> - \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2 + s\, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} &= 0
> && \text{(differentiate }\href{#eq-line-search-parabola}{\text{Equation~8}}\text{)}
> \\
> s&= \frac{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}
> && \text{(solve for } s\text{)}
> \end{aligned}
> \tag{11}$$
>
> This $s$ is positive, because it divides one positive number by another. So [exact line search](optimization-gradient-descent.llms.md#def-exact-line-search) chooses it.

> **NOTE:**
>
> **Example 2 (Exact line search from the point (4, 1))** The function of [Exercise 2](#exr-line-search-values) has $\mathbf{S}= \begin{bmatrix} 1 & 0 \\ 0 & 4 \end{bmatrix}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. At ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} = {\mathopen{}\left(4, 1\right)\mathclose{}}^{\top}$:
>
> - the [value](https://morrison-lab.github.io/mcs/functions.html#def-value) is ${f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}\right)\mathclose{}} = 8 + 2 = 10$,
> - $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}= {\mathopen{}\left(4, 4\right)\mathclose{}}^{\top}$, so $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2 = 16 + 16 = 32$, and
> - ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} = 1 \cdot 16 + 4 \cdot 16 = 80$.
>
> By [Theorem 2](#thm-line-search-quadratic), the values along the line are $10 - 32 s+ 40 s^2$, as [Solution 2](#sol-line-search-values) found, and [exact line search](optimization-gradient-descent.llms.md#def-exact-line-search) chooses ${{s}^{(0)}} = 32 / 80 = 0.4$. [Figure 2](#fig-line-search-quadratic) draws them.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > s_lsq <- seq(0, 0.8, length.out = 161)
> > curve_lsq <- tibble::tibble(
> >   `step length, s` = s_lsq,
> >   `function value` = 10 - 32 * s_lsq + 40 * s_lsq^2
> > )
> > lowest_lsq <- tibble::tibble(`step length, s` = 0.4, `function value` = 3.6)
> > curve_lsq |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `step length, s`, y = `function value`) +
> >   ggplot2::geom_line(colour = "#0072B2", linewidth = 1) +
> >   ggplot2::geom_point(data = lowest_lsq, colour = "#D55E00", size = 3) +
> >   ggplot2::expand_limits(y = 0)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > s_lsq = np.linspace(0, 0.8, 161)
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > ax.plot(s_lsq, 10 - 32 * s_lsq + 40 * s_lsq**2, color="#0072B2", linewidth=2)
> > ax.plot(0.4, 3.6, "o", color="#D55E00", markersize=8)
> > ax.set_ylim(bottom=0)
> > #> (0.0, 10.320000000000004)
> > ax.set_xlabel("step length, s")
> > ax.set_ylabel("function value")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the function value against the step length, from 0 to 0.8. A blue parabola opens upward. It starts at the value 10 for a step length of 0, falls to its lowest point, 3.6 at a step length of 0.4, and is back at 10 at a step length of 0.8. A vermilion dot marks the lowest point.](optimization-step-length_files/figure-html/line-search-quadratic-r-3.png)](optimization-step-length_files/figure-html/line-search-quadratic-r-3.png "Figure 2: The values of \tfrac{1}{2} x_1^2 + 2 x_2^2 along the negative gradient from {\mathopen{}\left(4, 1\right)\mathclose{}}^{\top}, against the step length s. They form a parabola (blue). Exact line search chooses its lowest point (vermilion dot), at s= 0.4.")
> >
> > ## Python
> >
> > [![Plot of the function value against the step length, from 0 to 0.8. A blue parabola opens upward. It starts at the value 10 for a step length of 0, falls to its lowest point, 3.6 at a step length of 0.4, and is back at 10 at a step length of 0.8. A vermilion dot marks the lowest point.](optimization-step-length_files/figure-html/line-search-quadratic-python-1.png)](optimization-step-length_files/figure-html/line-search-quadratic-python-1.png "Figure 2: The values of \tfrac{1}{2} x_1^2 + 2 x_2^2 along the negative gradient from {\mathopen{}\left(4, 1\right)\mathclose{}}^{\top}, against the step length s. They form a parabola (blue). Exact line search chooses its lowest point (vermilion dot), at s= 0.4.")
> >
> > Figure 2: The values of $\tfrac{1}{2} x_1^2 + 2 x_2^2$ along the negative [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) from ${\mathopen{}\left(4, 1\right)\mathclose{}}^{\top}$, against the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$. They form a [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-parabola) (blue). [Exact line search](optimization-gradient-descent.llms.md#def-exact-line-search) chooses its lowest [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) (vermilion dot), at $s= 0.4$.

> **NOTE:**
>
> **Definition 1 (Armijo condition)**  
>
> Let $f: \mathbb{R}^{p} \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^{p}$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\stackrel{\text{def}}{=}\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$. A [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$ satisfies the **Armijo condition** with $c_1\in (0, 1)$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ if [Equation 12](#eq-armijo-condition) holds [\[1\]](#ref-wikipedia_backtracking_line_search):
>
> $${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right)\mathclose{}} \le {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} - c_1\, s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2
> \tag{12}$$

> **NOTE:**
>
> **Example 3 (The Armijo condition on a parabola)** Let ${f\mathopen{}\left(x\right)\mathclose{}} = x^2$. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $x= 2$ is $4$. With $c_1= \tfrac{1}{4}$ and $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2 = 4^2$, the [Armijo condition](#def-armijo-condition) on a [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$ is
>
> $$\begin{aligned}
> {\mathopen{}\left(2 - 4 s\right)\mathclose{}}^2 &\le 4 - 4 s
> && \text{(}\href{#eq-armijo-condition}{\text{Equation~12}}\text{)}
> \\
> 4 - 16 s+ 16 s^2 &\le 4 - 4 s
> && \text{(expand the square)}
> \\
> 16 s^2 &\le 12 s
> && \text{(add } 16 s- 4 \text{ to both sides)}
> \\
> s&\le \tfrac{3}{4}
> && \text{(divide by } 16 s> 0 \text{)}
> \end{aligned}
> \tag{13}$$
>
> So $s= \tfrac{1}{2}$ satisfies the condition: ${f\mathopen{}\left(0\right)\mathclose{}} = 0 \le 4 - 2 = 2$. And $s= 1$ does not: ${f\mathopen{}\left(-2\right)\mathclose{}} = 4 > 4 - 4 = 0$. [Figure 3](#fig-armijo-parabola) draws both.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > s_arp <- seq(0, 1, length.out = 101)
> > curve_arp <- tibble::tibble(
> >   `step length, s` = s_arp,
> >   `function value` = (2 - 4 * s_arp)^2,
> >   limit = 4 - 4 * s_arp
> > )
> > steps_arp <- tibble::tibble(
> >   `step length, s` = c(0.5, 1),
> >   `function value` = c(0, 4),
> >   step = c("accepted", "rejected")
> > )
> > curve_arp |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `step length, s`, y = `function value`) +
> >   ggplot2::geom_line(colour = "#0072B2", linewidth = 1) +
> >   ggplot2::geom_line(
> >     ggplot2::aes(y = limit), colour = "grey40", linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(
> >     ggplot2::aes(colour = step, shape = step), data = steps_arp, size = 3
> >   ) +
> >   ggplot2::scale_colour_manual(values = c("#009E73", "#D55E00")) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > s_arp = np.linspace(0, 1, 101)
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > ax.plot(s_arp, (2 - 4 * s_arp)**2, color="#0072B2", linewidth=2)
> > ax.plot(s_arp, 4 - 4 * s_arp, "--", color="dimgrey")
> > ax.plot(0.5, 0, "o", color="#009E73", markersize=8, label="accepted")
> > ax.plot(1, 4, "^", color="#D55E00", markersize=8, label="rejected")
> > ax.set_xlabel("step length, s")
> > ax.set_ylabel("function value")
> > fig.legend(loc="outside lower center", ncol=2)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the function value against the step length, from 0 to 1. A blue parabola opens upward, from the value 4 at a step length of 0 down to 0 at 0.5 and back up to 4 at 1. A dashed grey line starts at the same point and falls to 0 at a step length of 1. The parabola is below the line up to a step length of 0.75, where they cross. A green dot marks the parabola at 0.5, below the line. A vermilion triangle marks it at 1, above the line.](optimization-step-length_files/figure-html/armijo-parabola-r-3.png)](optimization-step-length_files/figure-html/armijo-parabola-r-3.png "Figure 3: The values of x^2 after a step from x= 2 (blue parabola), against the step length s. The dashed line, 4 - 4 s, is the right side of the Armijo condition with c_1= \tfrac{1}{4}. The condition accepts s= 0.5 (green dot), where the parabola is below the line, and rejects s= 1 (vermilion triangle).")
> >
> > ## Python
> >
> > [![Plot of the function value against the step length, from 0 to 1. A blue parabola opens upward, from the value 4 at a step length of 0 down to 0 at 0.5 and back up to 4 at 1. A dashed grey line starts at the same point and falls to 0 at a step length of 1. The parabola is below the line up to a step length of 0.75, where they cross. A green dot marks the parabola at 0.5, below the line. A vermilion triangle marks it at 1, above the line.](optimization-step-length_files/figure-html/armijo-parabola-python-1.png)](optimization-step-length_files/figure-html/armijo-parabola-python-1.png "Figure 3: The values of x^2 after a step from x= 2 (blue parabola), against the step length s. The dashed line, 4 - 4 s, is the right side of the Armijo condition with c_1= \tfrac{1}{4}. The condition accepts s= 0.5 (green dot), where the parabola is below the line, and rejects s= 1 (vermilion triangle).")
> >
> > Figure 3: The values of $x^2$ after a step from $x= 2$ (blue [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-parabola)), against the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$. The dashed line, $4 - 4 s$, is the right side of the [Armijo condition](#def-armijo-condition) with $c_1= \tfrac{1}{4}$. The condition accepts $s= 0.5$ (green dot), where the parabola is below the line, and rejects $s= 1$ (vermilion triangle).

> **NOTE:**
>
> **Exercise 3 (The step lengths that pass the Armijo test)** By [Solution 2](#sol-line-search-values), a step of $s$ from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} = {\mathopen{}\left(4, 1\right)\mathclose{}}^{\top}$ in [Exercise 2](#exr-line-search-values) reaches the [value](https://morrison-lab.github.io/mcs/functions.html#def-value) $\phi\mathopen{}\left(s\right)\mathclose{} = 10 - 32 s+ 40 s^2$. At ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$, $\mathopen{}\left\lVert\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}\right)\mathclose{}}\right\rVert\mathclose{}^2 = 32$.
>
> Find every [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$ that satisfies the [Armijo condition](#def-armijo-condition) with $c_1= \tfrac{1}{4}$.

> **NOTE:**
>
> *Solution 3*. $$\begin{aligned}
> 10 - 32 s+ 40 s^2 &\le 10 - \tfrac{1}{4} \cdot s\cdot 32
> && \text{(definition of the Armijo condition, }\href{#eq-armijo-condition}{\text{Equation~12}}\text{)}
> \\
> 40 s^2 &\le 24 s
> && \text{(add } 32 s- 10 \text{)}
> \\
> s&\le 0.6
> && \text{(divide by } 40 s> 0 \text{)}
> \end{aligned}
> \tag{14}$$
>
> Each step can be reversed, so the condition holds exactly for $s\in (0, 0.6]$.

> **NOTE:**
>
> **Theorem 3 (The Armijo condition is an upper limit on the step length of a quadratic)** In the setting of [Theorem 2](#thm-line-search-quadratic), let ${{s}^{(t)}}$ be the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) that [exact line search](optimization-gradient-descent.llms.md#def-exact-line-search) chooses at ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}$. A step length $s> 0$ satisfies the [Armijo condition](#def-armijo-condition) with $c_1\in (0, 1)$ at ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}$ [if and only if](https://morrison-lab.github.io/mcs/proof-writing.html#def-iff)
>
> $$s\le 2 {\mathopen{}\left(1 - c_1\right)\mathclose{}} {{s}^{(t)}}.
> \tag{15}$$

> **NOTE:**
>
> *Proof*. Each line is equivalent to the one before it:
>
> $$\begin{aligned}
> {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right)\mathclose{}} &\le {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} - c_1\, s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2
> && \text{(}\href{#eq-armijo-condition}{\text{Equation~12}}\text{)}
> \\
> - s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2 + \tfrac{1}{2} s^2 \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} &\le - c_1\, s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2
> && \text{(}\href{#eq-line-search-parabola}{\text{Equation~8}}\text{; subtract } {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} \text{)}
> \\
> \tfrac{1}{2} s^2 \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} &\le {\mathopen{}\left(1 - c_1\right)\mathclose{}} s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2
> && \text{(add } s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2 \text{ to both sides)}
> \\
> s&\le 2 {\mathopen{}\left(1 - c_1\right)\mathclose{}} \frac{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}
> && \text{(divide by } \tfrac{1}{2} s\, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} > 0 \text{)}
> \\
> s&\le 2 {\mathopen{}\left(1 - c_1\right)\mathclose{}} {{s}^{(t)}}
> && \text{(}\href{#eq-exact-step-quadratic}{\text{Equation~9}}\text{)}
> \end{aligned}
> \tag{16}$$

> **NOTE:**
>
> **Example 4 (Three constants for the Armijo condition)** [Exact line search](optimization-gradient-descent.llms.md#def-exact-line-search) chooses ${{s}^{(0)}} = 0.4$ in [Example 2](#exm-line-search-quadratic). [Table 1](#tbl-armijo-quadratic) gives the longest [step length](optimization-gradient-descent.llms.md#def-gradient-descent) that satisfies the [Armijo condition](#def-armijo-condition) for three choices of $c_1$, by [Theorem 3](#thm-armijo-quadratic).
>
> > **NOTE:**
> >
> > | $c_1$ | $2 {\mathopen{}\left(1 - c_1\right)\mathclose{}} {{s}^{(0)}}$ | longest step length |
> > |----|----|----|
> > | $0.1$ | $2 \cdot 0.9 \cdot 0.4$ | $0.72$ |
> > | $0.25$ | $2 \cdot 0.75 \cdot 0.4$ | $0.6$, as [Solution 3](#sol-armijo-range) found |
> > | $0.5$ | $2 \cdot 0.5 \cdot 0.4$ | $0.4$, the choice of exact line search |
> >
> > Table 1: The longest step length that the Armijo condition accepts from ${\mathopen{}\left(4, 1\right)\mathclose{}}^{\top}$.
>
> If $c_1$ is above $0.5$, the condition rejects the step length that exact line search chooses, on every quadratic in the setting of [Theorem 3](#thm-armijo-quadratic). If $c_1$ is near $0$, the condition accepts step lengths up to nearly twice that one, where the function value is close to its starting value. [Figure 4](#fig-armijo-quadratic) draws the three conditions.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > s_arq <- seq(0, 0.8, length.out = 161)
> > curve_arq <- tibble::tibble(
> >   `step length, s` = s_arq,
> >   `function value` = 10 - 32 * s_arq + 40 * s_arq^2
> > )
> > consts_arq <- c(0.1, 0.25, 0.5)
> > lines_arq <- tidyr::expand_grid(
> >   `step length, s` = s_arq, constant = consts_arq
> > )
> > lines_arq <- dplyr::mutate(
> >   lines_arq,
> >   `function value` = 10 - 32 * constant * `step length, s`,
> >   constant = factor(constant)
> > )
> > last_arq <- 0.8 * (1 - consts_arq)
> > ends_arq <- tibble::tibble(
> >   `step length, s` = last_arq,
> >   `function value` = 10 - 32 * consts_arq * last_arq,
> >   constant = factor(consts_arq)
> > )
> > colours_arq <- c("#0072B2", "#D55E00", "#009E73")
> > types_arq <- c("solid", "dashed", "dotted")
> > curve_arq |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `step length, s`, y = `function value`) +
> >   ggplot2::geom_line(linewidth = 1) +
> >   ggplot2::geom_line(
> >     ggplot2::aes(colour = constant, linetype = constant),
> >     data = lines_arq, linewidth = 1
> >   ) +
> >   ggplot2::geom_point(
> >     ggplot2::aes(colour = constant), data = ends_arq, size = 3
> >   ) +
> >   ggplot2::scale_colour_manual(values = colours_arq) +
> >   ggplot2::scale_linetype_manual(values = types_arq) +
> >   ggplot2::coord_cartesian(ylim = c(0, 10)) +
> >   ggplot2::labs(colour = quote(c[1]), linetype = quote(c[1])) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > s_arq = np.linspace(0, 0.8, 161)
> > fig, ax = plt.subplots(figsize=(6.5, 4), layout="constrained")
> > ax.plot(s_arq, 10 - 32 * s_arq + 40 * s_arq**2, color="black", linewidth=2)
> > styles_arq = [(0.1, "#0072B2", "-"), (0.25, "#D55E00", "--"), (0.5, "#009E73", ":")]
> > for const, colour, style in styles_arq:
> >     last = 0.8 * (1 - const)
> >     ax.plot(s_arq, 10 - 32 * const * s_arq, style, color=colour,
> >             linewidth=2, label=f"$c_1$ = {const}")
> >     ax.plot(last, 10 - 32 * const * last, "o", color=colour, markersize=8)
> > ax.set_ylim(bottom=0)
> > #> (0.0, 10.640000000000004)
> > ax.set_xlabel("step length, s")
> > ax.set_ylabel("function value")
> > fig.legend(loc="outside lower center", ncol=3)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the function value against the step length, from 0 to 0.8. A black parabola opens upward, from the value 10 at a step length of 0 down to 3.6 at 0.4 and back up to 10 at 0.8. Three straight lines start at the same point as the parabola and slope down. The steeper the line, the sooner it meets the parabola again: the line for the constant 0.1 at a step length of 0.72, the line for 0.25 at 0.6, and the line for 0.5 at 0.4, the lowest point of the parabola. A dot marks each meeting point.](optimization-step-length_files/figure-html/armijo-quadratic-r-3.png)](optimization-step-length_files/figure-html/armijo-quadratic-r-3.png "Figure 4: The values along the negative gradient in Example 2 (black), and the right side of the Armijo condition, 10 - 32 c_1s, for three choices of c_1. A step length satisfies the condition where the black curve is on or below the line for that choice. The dot on each line marks the longest one.")
> >
> > ## Python
> >
> > [![Plot of the function value against the step length, from 0 to 0.8. A black parabola opens upward, from the value 10 at a step length of 0 down to 3.6 at 0.4 and back up to 10 at 0.8. Three straight lines start at the same point as the parabola and slope down. The steeper the line, the sooner it meets the parabola again: the line for the constant 0.1 at a step length of 0.72, the line for 0.25 at 0.6, and the line for 0.5 at 0.4, the lowest point of the parabola. A dot marks each meeting point.](optimization-step-length_files/figure-html/armijo-quadratic-python-1.png)](optimization-step-length_files/figure-html/armijo-quadratic-python-1.png "Figure 4: The values along the negative gradient in Example 2 (black), and the right side of the Armijo condition, 10 - 32 c_1s, for three choices of c_1. A step length satisfies the condition where the black curve is on or below the line for that choice. The dot on each line marks the longest one.")
> >
> > Figure 4: The values along the negative [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) in [Example 2](#exm-line-search-quadratic) (black), and the right side of the [Armijo condition](#def-armijo-condition), $10 - 32 c_1s$, for three choices of $c_1$. A [step length](optimization-gradient-descent.llms.md#def-gradient-descent) satisfies the condition where the black curve is on or below the line for that choice. The dot on each line marks the longest one.

> **NOTE:**
>
> **Definition 2 (Backtracking line search)** Let $s_0 > 0$ be an initial [step length](optimization-gradient-descent.llms.md#def-gradient-descent), $\beta\in (0, 1)$ a shrink factor, and $c_1\in (0, 1)$. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\stackrel{\text{def}}{=}\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}}$. **Backtracking line search** is the [line search](optimization-gradient-descent.llms.md#def-line-search) that chooses ${{s}^{(t)}}$ to be the largest of $s_0, \beta s_0, \beta^2 s_0, \ldots$ that satisfies the [Armijo condition](#def-armijo-condition) with $c_1$ at ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}$ [\[1\]](#ref-wikipedia_backtracking_line_search):
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}\max \mathopen{}\left\{s\in \mathopen{}\left\{s_0, \beta s_0, \beta^2 s_0, \ldots\right\}\mathclose{} :
> {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right)\mathclose{}} \le {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} - c_1\, s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2\right\}\mathclose{}
> \tag{17}$$

> **NOTE:**
>
> **Example 5 (Backtracking on a parabola)** For ${f\mathopen{}\left(x\right)\mathclose{}} = x^2$ at $x= 2$ with $c_1= \tfrac{1}{4}$, the [Armijo condition](#def-armijo-condition) holds exactly when $s\le \tfrac{3}{4}$ ([Example 3](#exm-armijo-condition)). With $s_0 = 1$ and $\beta= \tfrac{1}{2}$, the trial [step lengths](optimization-gradient-descent.llms.md#def-gradient-descent) are $1, \tfrac{1}{2}, \tfrac{1}{4}, \ldots$. The first, $s= 1$, exceeds $\tfrac{3}{4}$, so it is rejected. The second, $s= \tfrac{1}{2}$, is at most $\tfrac{3}{4}$, so it is accepted. So backtracking chooses ${{s}^{(0)}} = \tfrac{1}{2}$, after two evaluations of $f$. [Figure 3](#fig-armijo-parabola) marks the two trial steps.

> **NOTE:**
>
> **Theorem 4 (A bound on the error of gradient descent on a quadratic)** Let $\mathbf{S}$ be a $p \times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) with [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $\lambda_1, \ldots, \lambda_p$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \in \mathbb{R}^p$, and let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, whose unique [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* = \mathbf{S}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$ ([Theorem 3 in Newton’s Method](optimization-newton.llms.md#thm-newton-quadratic)). [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$ from any ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$ has [errors](optimization-newton.llms.md#def-iterate-error) satisfying, for $t = 1, 2, \ldots$,
>
> $$\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right\rVert\mathclose{} \le \rho(s)^t\,\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right\rVert\mathclose{},
> \qquad
> \rho(s) \stackrel{\text{def}}{=}\max_{1 \le i \le p} \mathopen{}\left|1 - s\,\lambda_i\right|\mathclose{}.$$

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(t)} \stackrel{\text{def}}{=}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ be the [error](optimization-newton.llms.md#def-iterate-error) at step $t$. The [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $f$ is $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathbf{S}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$ (as in the proof of [Theorem 3 in Newton’s Method](optimization-newton.llms.md#thm-newton-quadratic)), and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathbf{S}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$, so
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(t+1)}
> &= {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\,(\mathbf{S}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}) - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*
> && \text{(definition of gradient descent)}
> \\
> &= {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\,\mathbf{S}({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathbf{S}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* \text{)}
> \\
> &= (\mathbf{I}_p - s\,\mathbf{S})\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(t)}.
> && \text{(collect the terms in } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(t)} \text{)}
> \end{aligned}$$
>
> By [induction](https://morrison-lab.github.io/mcs/proof-writing.html#def-proof-by-induction) on $t$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(t)} = (\mathbf{I}_p - s\,\mathbf{S})^t\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(0)}$. By the [spectral theorem](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#thm-spectral), write $\mathbf{S} = \mathbf{Q}\mathbf{\Lambda}{\mathbf{Q}}^{\top}$. Then $\mathbf{I}_p - s\,\mathbf{S} = \mathbf{Q}(\mathbf{I}_p - s\,\mathbf{\Lambda}){\mathbf{Q}}^{\top}$ because $\mathbf{Q}{\mathbf{Q}}^{\top} = \mathbf{I}_p$, and the $t$th [power](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-power) cancels each inner ${\mathbf{Q}}^{\top}\mathbf{Q} = \mathbf{I}_p$, so
>
> $$\begin{aligned}
> \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(t)}\right\rVert\mathclose{}
> &= \mathopen{}\left\lVert\mathbf{Q}(\mathbf{I}_p - s\,\mathbf{\Lambda})^t{\mathbf{Q}}^{\top}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(0)}\right\rVert\mathclose{}
> && \text{(the factorization above)}
> \\
> &= \mathopen{}\left\lVert(\mathbf{I}_p - s\,\mathbf{\Lambda})^t{\mathbf{Q}}^{\top}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(0)}\right\rVert\mathclose{}
> && \text{(orthogonal matrices preserve length)}
> \\
> &\le \rho(s)^t\,\mathopen{}\left\lVert{\mathbf{Q}}^{\top}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(0)}\right\rVert\mathclose{}
> && \text{(each coordinate is multiplied by } (1 - s\lambda_i)^t \text{)}
> \\
> &= \rho(s)^t\,\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}^{(0)}\right\rVert\mathclose{}.
> && \text{(orthogonal matrices preserve length)}
> \end{aligned}$$
>
> The length-preserving steps apply [orthogonal matrices preserve length](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#thm-orthogonal-norm). The [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality) holds because $\mathbf{I}_p - s\,\mathbf{\Lambda}$ is diagonal, so its $t$th power multiplies coordinate $i$ by $(1 - s\,\lambda_i)^t$, whose [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) is at most $\rho(s)^t$.

> **NOTE:**
>
> **Example 6 (The error multiplier for a step length of one quarter)** Let $\mathbf{S} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ with [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $3$ and $1$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{2 \times 1}$, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{2 \times 1}$. With $s= 0.25$, the factors $1 - s\,\lambda_i$ are $0.25$ and $0.75$, so $\rho(s) = 0.75$ and
>
> $$\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right\rVert\mathclose{} \le 0.75^t\,\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}\right\rVert\mathclose{}.$$
>
> Along the [eigenvector](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) for $\lambda= 3$ the [error](optimization-newton.llms.md#def-iterate-error) shrinks fast, and along the eigenvector for $\lambda= 1$ it shrinks slowly; the [bound](https://morrison-lab.github.io/mcs/sets.html#def-bound) follows the slower one.

> **NOTE:**
>
> **Theorem 5 (The best constant step length)** In the setting of [Theorem 4](#thm-gd-quadratic-error), let $\lambda_{\min}$ and $\lambda_{\max}$ be the smallest and largest [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of $\mathbf{S}$. The factor $\rho(s) = \max_i \mathopen{}\left|1 - s\,\lambda_i\right|\mathclose{}$ of [Theorem 4](#thm-gd-quadratic-error) is smallest over $s> 0$ at
>
> $$s^* = \frac{2}{\lambda_{\min} + \lambda_{\max}},$$
>
> where
>
> $$\rho(s^*) = \frac{\kappa- 1}{\kappa+ 1},
> \qquad
> \kappa= \kappa(\mathbf{S}),$$
>
> which is $\mathbf{S}$’s [condition number](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-condition-number).

> **NOTE:**
>
> *Proof*. For $s> 0$, each $1 - s\,\lambda_i$ lies between $u_{\min} \stackrel{\text{def}}{=}1 - s\,\lambda_{\max}$ and $u_{\max} \stackrel{\text{def}}{=}1 - s\,\lambda_{\min}$, so $\mathopen{}\left|1 - s\,\lambda_i\right|\mathclose{} \le {\max\mathopen{}\left(u_{\max}, -u_{\min}\right)\mathclose{}}$. Both $\lambda_{\min}$ and $\lambda_{\max}$ occur among the $\lambda_i$, and $\mathopen{}\left|u_{\max}\right|\mathclose{} \ge u_{\max}$ and $\mathopen{}\left|u_{\min}\right|\mathclose{} \ge -u_{\min}$, so the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) is attained:
>
> $$\rho(s) = {\max\mathopen{}\left(1 - s\,\lambda_{\min},\ s\,\lambda_{\max} - 1\right)\mathclose{}}.$$
>
> The first [expression](https://morrison-lab.github.io/mcs/expressions-algorithms.html#def-expression) is strictly decreasing in $s$, and the second is strictly increasing, and they coincide when
>
> $$\begin{aligned}
> 1 - s\,\lambda_{\min} &= s\,\lambda_{\max} - 1
> && \text{(set the two expressions equal)}
> \\
> 2 &= s\,(\lambda_{\min} + \lambda_{\max})
> && \text{(collect the terms in } s\text{)}
> \\
> s&= \frac{2}{\lambda_{\min} + \lambda_{\max}} = s^*.
> && \text{(divide)}
> \end{aligned}$$
>
> For $s< s^*$, $\rho(s)$ is at least the decreasing expression, which exceeds its [value](https://morrison-lab.github.io/mcs/functions.html#def-value) at $s^*$. For $s> s^*$, $\rho(s)$ is at least the increasing expression, which exceeds its value at $s^*$. So $s^*$ is the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), and
>
> $$\begin{aligned}
> \rho(s^*)
> &= 1 - \frac{2\,\lambda_{\min}}{\lambda_{\min} + \lambda_{\max}}
> && \text{(first expression at } s^* \text{)}
> \\
> &= \frac{\lambda_{\max} - \lambda_{\min}}{\lambda_{\max} + \lambda_{\min}}
> && \text{(common denominator)}
> \\
> &= \frac{\kappa- 1}{\kappa+ 1}.
> && \text{(divide the numerator and denominator by } \lambda_{\min} \text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 7 (The best step length for eigenvalues 3 and 1)** For $\mathbf{S} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ with [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $3$ and $1$, [Theorem 5](#thm-best-constant-step) gives $s^* = 2 / (3 + 1) = 0.5$, the [condition number](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-condition-number) $\kappa= 3$, and $\rho(s^*) = (3 - 1) / (3 + 1) = 0.5$. A grid search over $s= 0.01, 0.02, \ldots, 1$ finds the smallest $\rho(s)$ at $s= 0.5$, the same [step length](optimization-gradient-descent.llms.md#def-gradient-descent). Each step then multiplies the [error](optimization-newton.llms.md#def-iterate-error) by at most $0.5$.

> **NOTE:**
>
> Show code
>
> ``` downlit
> bcs_grid_pf <- seq(0, 1, length.out = 401)
> bcs_first_pf <- abs(1 - 3 * bcs_grid_pf)
> bcs_second_pf <- abs(1 - bcs_grid_pf)
> bcs_rho_pf <- pmax(bcs_first_pf, bcs_second_pf)
> bcs_curve_pf <- tibble::tibble(s = bcs_grid_pf, rho = bcs_rho_pf)
> bcs_aes_pf <- ggplot2::aes(s, rho)
> ggplot2::ggplot(bcs_curve_pf, bcs_aes_pf) +
>   ggplot2::geom_line(colour = "#0072B2") +
>   ggplot2::geom_hline(yintercept = 1, linetype = "dotted") +
>   ggplot2::geom_vline(
>     xintercept = 0.5, colour = "#D55E00", linetype = "dashed"
>   ) +
>   ggplot2::labs(x = "Step length", y = "Error factor")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> bcs_grid_pf = np.linspace(0, 1, 401)
> bcs_rho_pf = np.maximum(np.abs(1 - 3 * bcs_grid_pf), np.abs(1 - bcs_grid_pf))
> fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> ax.plot(bcs_grid_pf, bcs_rho_pf, color="#0072B2")
> ax.axhline(1, color="black", linestyle=":")
> ax.axvline(0.5, color="#D55E00", linestyle="--")
> ax.set_xlabel("Step length")
> ax.set_ylabel("Error factor")
> plt.show()
> ```
>
> ## R
>
> [![Plot of the error factor against the step length, from 0 to 1. A solid blue curve falls in a straight line from 1 at a step length of 0 to a sharp minimum of 0.5 at a step length of 0.5, then rises in a straight line, crossing 1 at a step length of 0.667 and reaching 2 at a step length of 1. A dotted horizontal line marks 1. A dashed vermilion vertical line marks 0.5.](optimization-step-length_files/figure-html/best-constant-step-plot-r-1.png)](optimization-step-length_files/figure-html/best-constant-step-plot-r-1.png "Figure 5: The factor \rho(s) of Example 7 against the step length s (solid). The best step length (dashed) is where the curve is lowest, and the bound on the error shrinks only where the curve is below 1 (dotted).")
>
> ## Python
>
> [![Plot of the error factor against the step length, from 0 to 1. A solid blue curve falls in a straight line from 1 at a step length of 0 to a sharp minimum of 0.5 at a step length of 0.5, then rises in a straight line, crossing 1 at a step length of 0.667 and reaching 2 at a step length of 1. A dotted horizontal line marks 1. A dashed vermilion vertical line marks 0.5.](optimization-step-length_files/figure-html/best-constant-step-plot-python-1.png)](optimization-step-length_files/figure-html/best-constant-step-plot-python-1.png "Figure 5: The factor \rho(s) of Example 7 against the step length s (solid). The best step length (dashed) is where the curve is lowest, and the bound on the error shrinks only where the curve is below 1 (dotted).")
>
> Figure 5: The factor $\rho(s)$ of [Example 7](#exm-best-constant-step) against the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$ (solid). The best step length (dashed) is where the curve is lowest, and the [bound](https://morrison-lab.github.io/mcs/sets.html#def-bound) on the [error](optimization-newton.llms.md#def-iterate-error) shrinks only where the curve is below $1$ (dotted).

> **NOTE:**
>
> **Exercise 4 (Which step lengths shrink the error bound)** In the setting of [Theorem 4](#thm-gd-quadratic-error), find all $s> 0$ with $\rho(s) < 1$, and write the answer as a condition on $s$ that involves $\lambda_{\max}$.

> **NOTE:**
>
> *Solution 4*. $\rho(s) < 1$ says that $\mathopen{}\left|1 - s\,\lambda_i\right|\mathclose{} < 1$ for every $i$, which is $-1 < 1 - s\,\lambda_i < 1$. The right [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality) holds for every $s> 0$ because $\lambda_i > 0$. The left inequality is $s\,\lambda_i < 2$, that is, $s< 2 / \lambda_i$. These $p$ [inequalities](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality), one for each [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue), all hold exactly when the inequality for the largest eigenvalue holds, since it is the most restrictive:
>
> $$0 < s< \frac{2}{\lambda_{\max}}.$$

> **NOTE:**
>
> **Exercise 5 (Follow descent along an eigenvector)** Let $\mathbf{S}= \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ and ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, with [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \mathbf{S}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) starts at ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} = {\mathopen{}\left(1, 1\right)\mathclose{}}^{\top}$, with a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$.
>
> Find ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}$ for every $t$, as a multiple of ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$.

> **NOTE:**
>
> *Solution 5*. The starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) is an [eigenvector](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) of $\mathbf{S}$ with [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $3$, because $\mathbf{S}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} = {\mathopen{}\left(3, 3\right)\mathclose{}}^{\top} = 3 {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$. Let $\mu\stackrel{\text{def}}{=}1 - 3 s$. The first step gives:
>
> $$\begin{aligned}
> {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(1)}}
> &= {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} - s\mathbf{S}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}
> && \text{(definition of gradient descent)}
> \\
> &= {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} - 3 s{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}
> && \text{(eigenvector)}
> \\
> &= \mu{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}
> && \text{(factor out } {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} \text{)}
> \end{aligned}
> \tag{18}$$
>
> The new point is again a multiple of ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$, so $\mathbf{S}$ multiplies it by $3$ too, and each later step multiplies the point by $\mu$ again. By [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $t$:
>
> $$\begin{aligned}
> {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}
> &= \mu^{t} \, {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}
> && \text{(} t\text{ steps, each multiplying by } \mu\text{)}
> \\
> &= (1 - 3 s)^{t} \, {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}
> && \text{(definition of } \mu\text{)}
> \end{aligned}
> \tag{19}$$
>
> [Table 2](#tbl-long-steps) shows what three [step lengths](optimization-gradient-descent.llms.md#def-gradient-descent) do: one shorter than $2/3$, one equal to $2/3$, where the multiplier is $-1$, and one longer.
>
> > **NOTE:**
> >
> > | $s$ | $\mu$ | [Points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) |
> > |:--:|:--:|:---|
> > | $1/2$ | $-1/2$ | approach $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ |
> > | $2/3$ | $-1$ | jump between ${\mathopen{}\left(1, 1\right)\mathclose{}}^{\top}$ and ${\mathopen{}\left(-1, -1\right)\mathclose{}}^{\top}$ forever |
> > | $1$ | $-2$ | double their distance from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ at each step |
> >
> > Table 2: Three [step lengths](optimization-gradient-descent.llms.md#def-gradient-descent), the number that each step multiplies by, and where the [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) go.

> **NOTE:**
>
> **Theorem 6 (Gradient descent on a quadratic converges from every start exactly when the step length is below two over the largest eigenvalue)** Let $\mathbf{S}$ be a $p\times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) whose largest [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) is $\lambda_{\max}$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\in \mathbb{R}^{p}$, and let ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, with [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$. [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$ [converges](optimization-newton.llms.md#def-vector-sequence-limit) to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ from every starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff)
>
> $$s< \frac{2}{\lambda_{\max}}.
> \tag{20}$$

> **NOTE:**
>
> *Proof*. **Below** $2 / \lambda_{\max}$, descent [converges](optimization-newton.llms.md#def-vector-sequence-limit) from every start. Suppose that $s< 2 / \lambda_{\max}$. Every [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $\lambda_{i}$ of $\mathbf{S}$ is positive and at most $\lambda_{\max}$. So $s\lambda_{i}$ is positive, and it is less than $2$:
>
> $$\begin{aligned}
> s\lambda_{i}
> &\le s\lambda_{\max}
> && \text{(} \lambda_{i} \le \lambda_{\max} \text{)}
> \\
> &< 2
> && \text{(multiply } s< 2 / \lambda_{\max} \text{ by } \lambda_{\max} \text{)}
> \end{aligned}
> \tag{21}$$
>
> Therefore $1 - s\lambda_{i} \in \mathopen{}\left(-1, 1\right)\mathclose{}$ for every $i$, and the factor $\rho(s) = \max_{i} \mathopen{}\left|1 - s\lambda_{i}\right|\mathclose{}$ of [Theorem 4](#thm-gd-quadratic-error) is below $1$. It also controls the [error](optimization-newton.llms.md#def-iterate-error):
>
> $$\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right\rVert\mathclose{} \le \rho(s)^{t} \, \mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*\right\rVert\mathclose{}.
> \tag{22}$$
>
> The right side goes to $0$ as $t$ grows, so the left side does too.
>
> **At or above** $2 / \lambda_{\max}$, some start does not converge. Suppose that $s\ge 2 / \lambda_{\max}$. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$ be an [eigenvector](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) of $\mathbf{S}$ for $\lambda_{\max}$ with $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{} = 1$, and start at ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$. As in the proof of [Theorem 4](#thm-gd-quadratic-error), each step multiplies the error [vector](https://morrison-lab.github.io/lads/#def-vector) ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}}^{(t)}} \stackrel{\text{def}}{=}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ by the same [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix):
>
> $${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}}^{(t+ 1)}} = (\mathbb{I}- s\mathbf{S}) {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}}^{(t)}}.
> \tag{23}$$
>
> Let $\mu\stackrel{\text{def}}{=}1 - s\lambda_{\max}$. That matrix multiplies $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$ by $\mu$:
>
> $$\begin{aligned}
> (\mathbb{I}- s\mathbf{S}) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}- s\mathbf{S}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> && \text{(distribute } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\text{)}
> \\
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}- s\lambda_{\max} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> && \text{(eigenvector)}
> \\
> &= \mu\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> && \text{(factor out } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\text{)}
> \end{aligned}
> \tag{24}$$
>
> Starting from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}}^{(0)}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$, [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $t$ gives the error vector at every step:
>
> $${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{e}}\vphantom{e}}}^{(t)}} = \mu^{t} \, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}.
> \tag{25}$$
>
> Its [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) is $\mathopen{}\left|\mu\right|\mathclose{}^{t}$, because $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{} = 1$. Since $s\lambda_{\max} \ge 2$, the multiplier $\mu$ is at most $-1$, so that length is at least $1$ at every step, and ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}$ does not converge to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$.

> **NOTE:**
>
> **Example 8 (Step lengths below, at and above two thirds)** In [Exercise 5](#exr-long-steps), $\mathbf{S}= \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ has [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $3$ and $1$, so by [Theorem 6](#thm-step-length-convergence), [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) [converges](optimization-newton.llms.md#def-vector-sequence-limit) from every start exactly when $s< 2/3$. [Figure 6](#fig-step-length-convergence) starts at ${\mathopen{}\left(1, 1\right)\mathclose{}}^{\top}$ and follows one [step length](optimization-gradient-descent.llms.md#def-gradient-descent) on each side of $2/3$, and $2/3$ itself.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > slc_entries_pf <- c(2, 1, 1, 2)
> > slc_matrix_pf <- matrix(slc_entries_pf, nrow = 2)
> > slc_lengths_pf <- c(1 / 2, 2 / 3, 3 / 4)
> > slc_names_pf <- c("0.5", "2/3", "0.75")
> > slc_colours_pf <- c("#0072B2", "black", "#D55E00")
> > slc_lines_pf <- c("solid", "dotted", "dashed")
> > slc_paths_pf <- purrr::map2(slc_lengths_pf, slc_names_pf, \(steplen, name) {
> >   point <- c(1, 1)
> >   error <- numeric(9)
> >   for (step in 0:8) {
> >     error[step + 1] <- norm(point, type = "2")
> >     gradient <- as.vector(slc_matrix_pf %*% point)
> >     point <- point - steplen * gradient
> >   }
> >   tibble::tibble(step = 0:8, error = error, steplen = name)
> > })
> > slc_paths_pf <- purrr::list_rbind(slc_paths_pf)
> > slc_paths_pf$steplen <- factor(slc_paths_pf$steplen, levels = slc_names_pf)
> > slc_paths_pf <- labelled::set_variable_labels(
> >   slc_paths_pf,
> >   step = "Step number",
> >   error = "Error",
> >   steplen = "Step length"
> > )
> > slc_paths_pf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = step, y = error, colour = steplen, linetype = steplen) +
> >   ggplot2::geom_line() +
> >   ggplot2::scale_y_log10() +
> >   ggplot2::scale_colour_manual(values = slc_colours_pf) +
> >   ggplot2::scale_linetype_manual(values = slc_lines_pf)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > slc_matrix_pf = np.array([[2, 1], [1, 2]])
> > slc_styles_pf = [
> >     (1 / 2, "0.5", "#0072B2", "-"),
> >     (2 / 3, "2/3", "black", ":"),
> >     (3 / 4, "0.75", "#D55E00", "--"),
> > ]
> > fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
> > steps = range(9)
> > for steplen, name, color, style in slc_styles_pf:
> >     point = np.array([1.0, 1.0])
> >     error = []
> >     for step in steps:
> >         length = np.linalg.norm(point)
> >         error.append(length)
> >         point = point - steplen * slc_matrix_pf @ point
> >     ax.plot(steps, error, color=color, linestyle=style, label=name)
> > ax.set_yscale("log")
> > ax.set_xlabel("Step number")
> > ax.set_ylabel("Error")
> > ax.legend(title="Step length")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Line plot on a logarithmic scale of the error against the step number, from 0 to 8, for three step lengths. All three lines start at 1.41. The solid blue line, for a step length of 0.5, falls to about 0.006. The dotted black line, for a step length of two thirds, stays level. The dashed vermilion line, for a step length of 0.75, rises to about 8.4.](optimization-step-length_files/figure-html/step-length-convergence-plot-r-3.png)](optimization-step-length_files/figure-html/step-length-convergence-plot-r-3.png "Figure 6: The error of gradient descent from {\mathopen{}\left(1, 1\right)\mathclose{}}^{\top}, on a logarithmic scale. Below 2/3 the error shrinks, at 2/3 it stays the same, and above 2/3 it grows.")
> >
> > ## Python
> >
> > [![Line plot on a logarithmic scale of the error against the step number, from 0 to 8, for three step lengths. All three lines start at 1.41. The solid blue line, for a step length of 0.5, falls to about 0.006. The dotted black line, for a step length of two thirds, stays level. The dashed vermilion line, for a step length of 0.75, rises to about 8.4.](optimization-step-length_files/figure-html/step-length-convergence-plot-python-1.png)](optimization-step-length_files/figure-html/step-length-convergence-plot-python-1.png "Figure 6: The error of gradient descent from {\mathopen{}\left(1, 1\right)\mathclose{}}^{\top}, on a logarithmic scale. Below 2/3 the error shrinks, at 2/3 it stays the same, and above 2/3 it grows.")
> >
> > Figure 6: The [error](optimization-newton.llms.md#def-iterate-error) of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) from ${\mathopen{}\left(1, 1\right)\mathclose{}}^{\top}$, on a logarithmic scale. Below $2/3$ the error shrinks, at $2/3$ it stays the same, and above $2/3$ it grows.
>
> A step length above $2/3$ can still work from some starts. From ${\mathopen{}\left(1, -1\right)\mathclose{}}^{\top}$, an [eigenvector](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) with [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $1$, the step length $s= 0.75$ multiplies the [error](optimization-newton.llms.md#def-iterate-error) by $1 - 0.75 = 0.25$ each time. [Theorem 6](#thm-step-length-convergence) rules out $0.75$ because it fails from other starts, such as ${\mathopen{}\left(1, 1\right)\mathclose{}}^{\top}$.

> **NOTE:**
>
> **Exercise 6 (The best step length for eigenvalues 1 and 9)** In [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent), a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) that is too short [converges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) slowly, and one that is too long [diverges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-divergent-sequence). [Theorem 5](#thm-best-constant-step) gives the best one from the [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of $\mathbf{S}$.
>
> Let $\mathbf{S} = \begin{bmatrix} 1 & 0 \\ 0 & 9 \end{bmatrix}$. Using [Theorem 5](#thm-best-constant-step), find $s^*$.

> **NOTE:**
>
> *Solution 6*. $\mathbf{S}$ is diagonal, so its [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) are its [diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-main-diagonal) $1$ and $9$. Then
>
> $$s^* = \frac{2}{1 + 9} = 0.2.$$

> **NOTE:**
>
> **Exercise 7 (The best error factor for eigenvalues 1 and 9)** In the setting of [Exercise 6](#exr-best-step-length), find $\rho(s^*)$.

> **NOTE:**
>
> *Solution 7*. The [condition number](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-condition-number) is $\kappa(\mathbf{S}) = 9 / 1 = 9$, so by [Theorem 5](#thm-best-constant-step)
>
> $$\rho(s^*) = \frac{9 - 1}{9 + 1} = 0.8.$$

> **NOTE:**
>
> **Exercise 8 (Steps to cut the error bound by a factor of ten)** In the setting of [Exercise 6](#exr-best-step-length) and [Exercise 7](#exr-best-step-factor), find the smallest $t = 1, 2, \ldots$ with $\rho(s^*)^t \le 0.1$.

> **NOTE:**
>
> *Solution 8*. From [Solution 7](#sol-best-step-factor), $\rho(s^*) = 0.8$. Taking logarithms, $\rho(s^*)^t \le 0.1$ becomes $t \ln \rho(s^*) \le \ln 0.1$. Here $\ln \rho(s^*) < 0$, so dividing by it flips the [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality): $t \ge \ln 0.1 / \ln \rho(s^*) \approx 10.32$. The smallest such $t$ is $11$.

# 2 Adding momentum and adaptive steps

> **NOTE:**
>
> **Definition 3 (Velocity)**  
>
> Let ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{(1)}}, {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{(2)}}, \ldots$ be [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) in $\mathbb{R}^p$, and let $\beta \in [0, 1)$. Starting from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{(0)}} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, the **velocity** after step $t= 1, 2, \ldots$ is
>
> $${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{(t)}} \stackrel{\text{def}}{=}\beta\,{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{(t-1)}} + {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{(t)}}.
> \tag{26}$$

> **NOTE:**
>
> **Example 9 (The same push three times)**  
>
> With $p = 1$ and $\beta = 0.5$, let ${{g}^{(1)}}$, ${{g}^{(2)}}$, and ${{g}^{(3)}}$ all be $1$. The [velocities](#def-velocity) are
>
> $$\begin{aligned}
> {{v}^{(1)}} &= 0.5 \cdot 0 + 1, \\
> {{v}^{(2)}} &= 0.5 \cdot 1 + 1, \\
> {{v}^{(3)}} &= 0.5 \cdot 1.5 + 1.
> \end{aligned}
> \tag{27}$$
>
> They grow from $1$ to $1.5$ to $1.75$, because each one keeps half of the one before.

> **NOTE:**
>
> **Definition 4 (Momentum coefficient)** The **momentum coefficient** $\beta \in [0, 1)$ is the factor that multiplies the previous [velocity](#def-velocity) in [Equation 26](#eq-velocity).

> **NOTE:**
>
> **Example 10 (How far back the velocity remembers)** Unrolling the recursion, the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{(t- k)}}$ enters ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{(t)}}$ with factor $\beta^k$, for $k < t$. These factors add up to at most $\sum_{k=0}^{\infty} \beta^k = 1 / (1 - \beta)$. So the factors in the [velocity](#def-velocity) add up to no more than those of $1 / (1 - \beta)$ vectors that each have factor $1$.
>
> ## R
>
> ``` downlit
> beta_mc <- c(0, 0.5, 0.9, 0.99)
> k_mc <- 10
> weight_mc <- beta_mc^k_mc
> memory_mc <- 1 / (1 - beta_mc)
> weight_rounded_mc <- signif(weight_mc, 2)
> # nolint start: undesirable_function_linter.
> rbind(beta = beta_mc, weight = weight_rounded_mc, memory = memory_mc)
> #>        [,1]    [,2]  [,3]   [,4]
> #> beta      0 0.50000  0.90   0.99
> #> weight    0 0.00098  0.35   0.90
> #> memory    1 2.00000 10.00 100.00
> # nolint end
> ```
>
> ## Python
>
> ``` python
> beta_mc = [0, 0.5, 0.9, 0.99]
> k_mc = 10
> for b_mc in beta_mc:
>     print(b_mc, float(f"{b_mc**k_mc:.2g}"), round(1 / (1 - b_mc)));
> #> 0 0.0 1
> #> 0.5 0.00098 2
> #> 0.9 0.35 10
> #> 0.99 0.9 100
> ```
>
> At $\beta = 0$ the [velocity](#def-velocity) is the current vector alone, and at $\beta = 0.99$ it combines about 100 vectors.

> **NOTE:**
>
> **Definition 5 (Momentum (heavy-ball method))** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$ be a starting point, let $s> 0$ be a [step length](optimization-gradient-descent.llms.md#def-gradient-descent), and let $\beta \in [0, 1)$ be a [momentum coefficient](#def-momentum-coefficient). **Momentum** (the **heavy-ball method**) updates, for $t = 1, 2, \ldots$, by
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)} &\stackrel{\text{def}}{=}\beta\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t-1)} + \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)}) \\
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)} &\stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)} - s\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)},
> \end{aligned}$$
>
> with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(0)} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$.

> **NOTE:**
>
> **Example 11 (Momentum on a one-dimensional quadratic)** Let $f(x) = \tfrac{1}{2} x^2$, so $\frac{\partial}{\partial x} f(x) = x$. Start at $x^{(0)} = 1$ with $s= 0.1$, and take $20$ updates with $\beta = 0$, which is plain [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent), and with $\beta = 0.9$:
>
> ## R
>
> ``` downlit
> x0_mo <- 1
> s_mo <- 0.1
> beta_mo <- c(plain = 0, momentum = 0.9)
> n_mo <- 20
> x_mo <- rep(x0_mo, 2)
> v_mo <- c(0, 0)
> path_mo <- matrix(NA_real_, nrow = n_mo, ncol = 2)
> for (k_mo in seq_len(n_mo)) {
>   v_mo <- beta_mo * v_mo + x_mo
>   x_mo <- x_mo - s_mo * v_mo
>   path_mo[k_mo, ] <- x_mo
> }
> last_mo <- path_mo[n_mo, ]
> lowest_mo <- apply(path_mo, 2, min)
> # nolint start: undesirable_function_linter.
> summary_mo <- rbind(last = last_mo, lowest = lowest_mo)
> # nolint end
> round(summary_mo, 4)
> #>          [,1]    [,2]
> #> last   0.1216  0.3447
> #> lowest 0.1216 -0.6037
> ```
>
> ## Python
>
> ``` python
> s_mo, n_mo = 0.1, 20
> for beta_mo in (0.0, 0.9):
>     x_mo, v_mo, path_mo = 1.0, 0.0, []
>     for _ in range(n_mo):
>         v_mo = beta_mo * v_mo + x_mo
>         x_mo = x_mo - s_mo * v_mo
>         path_mo.append(x_mo)
>     print(beta_mo, round(path_mo[-1], 4), round(min(path_mo), 4));
> #> 0.0 0.1216 0.1216
> #> 0.9 0.3447 -0.6037
> ```
>
> After $20$ updates, plain descent has reached 0.122 and [momentum](#def-momentum) 0.345. Momentum overshoots the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $0$, down to -0.604 at update 9, and then swings back. In this run, with a small [step length](optimization-gradient-descent.llms.md#def-gradient-descent), the swing leaves momentum behind plain descent after $20$ updates.

> **NOTE:**
>
> **Definition 6 (Adaptive method)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$ be a starting point, let $s> 0$ be a [step length](optimization-gradient-descent.llms.md#def-gradient-descent), let $\rho \in [0, 1)$ be a decay factor, and let $\epsilon > 0$. Write $g_j^{(t)}$ for coordinate $j$ of $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)})$. An **adaptive method** is defined, for $t = 1, 2, \ldots$ and each coordinate $j = 1, \ldots, p$,
>
> $$\begin{aligned}
> u_j^{(t)} &\stackrel{\text{def}}{=}\rho\,u_j^{(t-1)} + (1 - \rho)\,\mathopen{}\left(g_j^{(t)}\right)\mathclose{}^2 \\
> x_j^{(t)} &\stackrel{\text{def}}{=}x_j^{(t-1)} - s\,\frac{g_j^{(t)}}{\sqrt{u_j^{(t)}} + \epsilon},
> \end{aligned}$$
>
> with $u_j^{(0)} \stackrel{\text{def}}{=}0$.

> **NOTE:**
>
> **Example 12 (Two coordinates on very different scales)** Suppose the two coordinates of the gradient start at $g_1^{(1)} = 100$ and $g_2^{(1)} = 0.01$, and both shrink by a factor of $0.5$ at each update. Take $\rho = 0.9$, and look at the first $5$ updates. Dividing by the root of the running average gives the factor $g_j^{(t)} / \sqrt{u_j^{(t)}}$ that multiplies $s$ in the update of each coordinate:
>
> ## R
>
> ``` downlit
> s_am <- c(100, 0.01)
> rho_am <- 0.9
> q_am <- 0.5
> n_am <- 5
> k_am <- seq_len(n_am) - 1
> g_am <- outer(q_am^k_am, s_am)
> u_am <- matrix(0, n_am, 2)
> u_prev_am <- c(0, 0)
> for (t_am in seq_len(n_am)) {
>   u_prev_am <- rho_am * u_prev_am + (1 - rho_am) * g_am[t_am, ]^2
>   u_am[t_am, ] <- u_prev_am
> }
> factor_am <- g_am / sqrt(u_am)
> round(factor_am, 3)
> #>       [,1]  [,2]
> #> [1,] 3.162 3.162
> #> [2,] 1.474 1.474
> #> [3,] 0.755 0.755
> #> [4,] 0.395 0.395
> #> [5,] 0.208 0.208
> ```
>
> ## Python
>
> ``` python
> import numpy as np
>
> s_am, rho_am, q_am, n_am = [100, 0.01], 0.9, 0.5, 5
> g_am = np.outer(q_am ** np.arange(n_am), s_am)
> u_am = np.zeros(2)
> factor_am = []
> for t_am in range(n_am):
>     u_am = rho_am * u_am + (1 - rho_am) * g_am[t_am] ** 2
>     factor_am.append(g_am[t_am] / np.sqrt(u_am))
> print(np.round(factor_am, 3));
> #> [[3.162 3.162]
> #>  [1.474 1.474]
> #>  [0.755 0.755]
> #>  [0.395 0.395]
> #>  [0.208 0.208]]
> ```
>
> Plain [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) would move the first coordinate $10^{4}$ times as far as the second. The factors are the same for both coordinates, so the scale of a coordinate no longer matters. They also shrink from 3.16 to 0.21, because the running average still holds the earlier, larger values. Dividing by the current gradient alone would give a factor of $1$ at every update.

> **NOTE:**
>
> *Remark 1* (Early adaptive methods). RMSProp is an early example of an [adaptive method](#def-adaptive-method) [\[2\]](#ref-wikipedia_stochastic_gradient_descent). AdaGrad, an earlier method, replaces the exponentially weighted average by a plain sum of squared gradients, $u_j^{(t)} = u_j^{(t-1)} + \mathopen{}\left(g_j^{(t)}\right)\mathclose{}^2$.

> **NOTE:**
>
> **Definition 7 (Adam)** Let $f$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$, $s$ and $\epsilon$ be as in an [adaptive method](#def-adaptive-method), and let $\beta_1, \beta_2 \in [0, 1)$, where $\beta_2$ plays the role of the decay factor $\rho$. Write $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(t)}$ for $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)})$. The **Adam** method [\[3\]](#ref-kingma2015adam) is defined, for $t = 1, 2, \ldots$,
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}^{(t)} &\stackrel{\text{def}}{=}\beta_1\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}^{(t-1)} + (1 - \beta_1)\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(t)} \\
> u_j^{(t)} &\stackrel{\text{def}}{=}\beta_2\,u_j^{(t-1)} + (1 - \beta_2)\,\mathopen{}\left(g_j^{(t)}\right)\mathclose{}^2 \\
> \hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}}^{(t)} &\stackrel{\text{def}}{=}\frac{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}^{(t)}}{1 - \beta_1^t} \\
> \hat{u}_j^{(t)} &\stackrel{\text{def}}{=}\frac{u_j^{(t)}}{1 - \beta_2^t} \\
> x_j^{(t)} &\stackrel{\text{def}}{=}x_j^{(t-1)} - s\,\frac{\hat{m}_j^{(t)}}{\sqrt{\hat{u}_j^{(t)}} + \epsilon},
> \end{aligned}$$
>
> for each coordinate $j = 1, \ldots, p$, with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}^{(0)} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and $u_j^{(0)} \stackrel{\text{def}}{=}0$.

> **NOTE:**
>
> **Example 13 (The first Adam step ignores the size of the gradient)** Let $f(x) = \tfrac{1}{2} x^2$, so $\frac{\partial}{\partial x} f(x) = x$, and take $s= 0.1$, $\beta_1 = 0.9$, $\beta_2 = 0.999$ and $\epsilon = 10^{-8}$. At $t = 1$ the corrections for the zero start of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ and $u_j$ cancel the factors $1 - \beta_1$ and $1 - \beta_2$, so $\hat{m}^{(1)} = g^{(1)}$ and $\hat{u}^{(1)} = \mathopen{}\left(g^{(1)}\right)\mathclose{}^2$. The first step is then $s\, g^{(1)} / (|g^{(1)}| + \epsilon)$, which is about $s$ in size. Start at $x^{(0)} = 2$ and at $x^{(0)} = 2000$:
>
> ## R
>
> ``` downlit
> s_ad <- 0.1
> beta1_ad <- 0.9
> beta2_ad <- 0.999
> eps_ad <- 1e-8
> x0_ad <- c(2, 2000)
> g_ad <- x0_ad
> m_ad <- (1 - beta1_ad) * g_ad
> u_ad <- (1 - beta2_ad) * g_ad^2
> m_hat_ad <- m_ad / (1 - beta1_ad)
> u_hat_ad <- u_ad / (1 - beta2_ad)
> step_ad <- s_ad * m_hat_ad / (sqrt(u_hat_ad) + eps_ad)
> round(step_ad, 4)
> #> [1] 0.1 0.1
> ```
>
> ## Python
>
> ``` python
> import numpy as np
>
> s_ad, beta1_ad, beta2_ad, eps_ad = 0.1, 0.9, 0.999, 1e-8
> g_ad = np.array([2.0, 2000.0])
> m_hat_ad = (1 - beta1_ad) * g_ad / (1 - beta1_ad)
> u_hat_ad = (1 - beta2_ad) * g_ad ** 2 / (1 - beta2_ad)
> print(np.round(s_ad * m_hat_ad / (np.sqrt(u_hat_ad) + eps_ad), 4));
> #> [0.1 0.1]
> ```
>
> Both first steps have size 0.1, though the gradients differ by a factor of 1000. Plain [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) would move $s\,g^{(1)}$, which is $0.2$ and $200$.

# 3 Scheduling the step length

> **NOTE:**
>
> **Definition 8 (Piecewise constant schedule)** Let ${{s}^{(0)}} > 0$ be the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) before update $1$, let $\gamma\in (0, 1)$ be a drop factor, and let $t_1 < t_2 < \cdots$ be update counts. The **piecewise constant schedule** is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}{{s}^{(0)}}\,\gamma^{k(t)},
> \qquad
> k(t) \stackrel{\text{def}}{=}{\mathopen{}\left|{\mathopen{}\left\{j : t_j \le t\right\}\mathclose{}}\right|\mathclose{}}.$$

> **NOTE:**
>
> **Example 14 (A ten-fold drop twice)** Take ${{s}^{(0)}} = 0.1$ and $\gamma= 0.1$, with drops at $t_1 = 30$ and $t_2 = 60$. The [step length](#def-piecewise-constant-schedule) just before and at each drop is:
>
> ## R
>
> ``` downlit
> s0_pc <- 0.1
> decay_pc <- 0.1
> drops_pc <- c(30, 60)
> t_pc <- c(0, 29, 30, 59, 60, 90)
> dropped_pc <- outer(drops_pc, t_pc, "<=")
> k_pc <- colSums(dropped_pc)
> step_pc <- s0_pc * decay_pc^k_pc
> tibble::tibble(t = t_pc, step_length = step_pc)
> ```
>
> ## Python
>
> ``` python
> s0_pc, decay_pc, drops_pc = 0.1, 0.1, [30, 60]
> for t_pc in [0, 29, 30, 59, 60, 90]:
>     k_pc = sum(d_pc <= t_pc for d_pc in drops_pc)
>     print(t_pc, round(s0_pc * decay_pc ** k_pc, 6));
> #> 0 0.1
> #> 29 0.1
> #> 30 0.01
> #> 59 0.01
> #> 60 0.001
> #> 90 0.001
> ```
>
> The step length stays fixed between drops. It falls by the factor $\gamma$ exactly at $t = 30$ and $t = 60$.

> **NOTE:**
>
> **Definition 9 (Linear decay)** Let $\tau$ be a number of updates, and let ${{s}^{(0)}}, {{s}^{(\tau)}} > 0$ be the [step lengths](optimization-gradient-descent.llms.md#def-gradient-descent) before update $1$ and after update $\tau$. The **linear decay** schedule is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}\mathopen{}\left(1 - \zeta\right)\mathclose{}\,{{s}^{(0)}} + \zeta\,{{s}^{(\tau)}},
> \qquad
> \zeta\stackrel{\text{def}}{=}{\min\mathopen{}\left(\frac{t}{\tau}, 1\right)\mathclose{}}.$$

> **NOTE:**
>
> **Example 15 (Linear decay between two step lengths)** Take ${{s}^{(0)}} = 0.1$, ${{s}^{(\tau)}} = 0.001$ and $\tau= 90$. The [step length](#def-linear-decay) at $t = 0, 45, 90, 120$ is:
>
> ## R
>
> ``` downlit
> s0_ld <- 0.1
> s_end_ld <- 0.001
> tau_ld <- 90
> t_ld <- c(0, 45, 90, 120)
> frac_ld <- pmin(t_ld / tau_ld, 1)
> step_ld <- (1 - frac_ld) * s0_ld + frac_ld * s_end_ld
> tibble::tibble(t = t_ld, step_length = step_ld)
> ```
>
> ## Python
>
> ``` python
> s0_ld, sT_ld, tau_ld = 0.1, 0.001, 90
> for t_ld in [0, 45, 90, 120]:
>     frac_ld = min(t_ld / tau_ld, 1)
>     print(t_ld, round((1 - frac_ld) * s0_ld + frac_ld * sT_ld, 6));
> #> 0 0.1
> #> 45 0.0505
> #> 90 0.001
> #> 120 0.001
> ```
>
> The step length falls by the same amount at each update. It then stays at $0.001$ for $t \ge \tau$.

> **NOTE:**
>
> **Definition 10 (Exponential decay)** Let ${{s}^{(0)}} > 0$ be the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) before update $1$, and let $\gamma\in (0, 1)$ be a decay factor. The **exponential decay** schedule is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}{{s}^{(0)}}\,\gamma^t.$$

> **NOTE:**
>
> **Example 16 (The same factor over two run lengths)** Take ${{s}^{(0)}} = 0.1$ and $\gamma= 0.99$. The [step length](#def-exponential-decay) at $t = 1000$ and at $t = 100000$ is:
>
> ## R
>
> ``` downlit
> s0_ed <- 0.1
> decay_ed <- 0.99
> t_ed <- c(1000, 100000)
> step_ed <- s0_ed * decay_ed^t_ed
> tibble::tibble(t = t_ed, step_length = step_ed)
> ```
>
> ## Python
>
> ``` python
> s0_ed, decay_ed = 0.1, 0.99
> for t_ed in [1000, 100000]:
>     print(t_ed, s0_ed * decay_ed ** t_ed);
> #> 1000 4.317124741065786e-06
> #> 100000 0.0
> ```
>
> At $t = 1000$ the step length is about $4.3 \times 10^{-6}$. At $t = 100000$ it is $0$ in floating-point arithmetic. One factor gives two very different schedules.

> **NOTE:**
>
> **Definition 11 (Cosine decay)** Let $\tau$ be a number of updates, and let ${{s}^{(0)}} > 0$ be the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) before update $1$. The **cosine decay** schedule [\[4\]](#ref-loshchilov2017sgdr) is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}\frac{{{s}^{(0)}}}{2}\mathopen{}\left(1 + \cos\frac{\pi t}{\tau}\right)\mathclose{},
> \qquad
> t = 0, 1, \ldots, \tau.$$

> **NOTE:**
>
> **Example 17 (Cosine decay over a fixed run)** Take ${{s}^{(0)}} = 0.1$ and $\tau= 90$. The [step length](#def-cosine-decay) at $t = 0, 15, 45, 75, 90$ is:
>
> ## R
>
> ``` downlit
> s0_cd <- 0.1
> tau_cd <- 90
> t_cd <- c(0, 15, 45, 75, 90)
> angle_cd <- pi * t_cd / tau_cd
> step_cd <- s0_cd / 2 * (1 + cos(angle_cd))
> tibble::tibble(t = t_cd, step_length = step_cd)
> ```
>
> ## Python
>
> ``` python
> import math
>
> s0_cd, tau_cd = 0.1, 90
> for t_cd in [0, 15, 45, 75, 90]:
>     print(t_cd, round(s0_cd / 2 * (1 + math.cos(math.pi * t_cd / tau_cd)), 6));
> #> 0 0.1
> #> 15 0.093301
> #> 45 0.05
> #> 75 0.006699
> #> 90 0.0
> ```
>
> The step length is $0.1$ at the start, half of that at $t = 45$, and zero at $t = 90$. It changes slowly near both ends and fastest in the middle.

> **NOTE:**
>
> *Remark 2* (Restarting the cosine schedule). Restarting the schedule periodically is a common variant of [cosine decay](#def-cosine-decay) [\[4\]](#ref-loshchilov2017sgdr): jump the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) back to ${{s}^{(0)}}$ and decay again. One motivation is that the jump can move the [iterates](optimization-newton.llms.md#def-iterate) out of one [basin of attraction](optimization-hard-surfaces.llms.md#def-basin-of-attraction) and into a better one.

# Definitions on this page

- [Definition 1 (Armijo condition)](#def-armijo-condition)
- [Definition 2 (Backtracking line search)](#def-backtracking-line-search)
- [Definition 3 (Velocity)](#def-velocity)
- [Definition 4 (Momentum coefficient)](#def-momentum-coefficient)
- [Definition 5 (Momentum (heavy-ball method))](#def-momentum)
- [Definition 6 (Adaptive method)](#def-adaptive-method)
- [Definition 7 (Adam)](#def-adam)
- [Definition 8 (Piecewise constant schedule)](#def-piecewise-constant-schedule)
- [Definition 9 (Linear decay)](#def-linear-decay)
- [Definition 10 (Exponential decay)](#def-exponential-decay)
- [Definition 11 (Cosine decay)](#def-cosine-decay)

Back to top

## References

\[1\]

Wikipedia contributors, “Backtracking line search — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Backtracking_line_search>

\[2\]

Wikipedia contributors, “Stochastic gradient descent — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Stochastic_gradient_descent>

\[3\]

D. P. Kingma and J. Ba, “Adam: A method for stochastic optimization,” in *3rd international conference on learning representations*, 2015. doi: [10.48550/arXiv.1412.6980](https://doi.org/10.48550/arXiv.1412.6980).

\[4\]

I. Loshchilov and F. Hutter, “SGDR: Stochastic gradient descent with warm restarts,” in *International conference on learning representations*, 2017. doi: [10.48550/arXiv.1608.03983](https://doi.org/10.48550/arXiv.1608.03983).
