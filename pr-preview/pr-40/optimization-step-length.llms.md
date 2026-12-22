# Step Length and Momentum

Code

Published

Last modified: 2026-12-22 12:04:51 (PST)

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
> It is negative for $x< 3$ and positive for $x> 3$, so both [functions](https://morrison-lab.github.io/mcs/functions.html#def-function) have their [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) at $3$, the average of the three numbers.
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
> **Definition 1 (Armijo condition)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first partial derivatives, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \stackrel{\text{def}}{=}\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$. A step length $s > 0$ satisfies the **Armijo condition** [\[1\]](#ref-wikipedia_backtracking_line_search) with constant $c \in (0, 1)$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ if
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - c\, s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2.$$

> **NOTE:**
>
> **Example 2 (The Armijo condition on a parabola)** Let $f(x) = x^2$ and $x = 2$, so $g = f'(2) = 4$ and $\mathopen{}\left\lVert g\right\rVert\mathclose{}^2 = 16$. With $c = 1/4$, the condition on a step length $s > 0$ is
>
> $$\begin{aligned}
> (2 - 4s)^2 &\le 4 - 4s
> && \text{(} f(2 - 4s) \le f(2) - c\, s\, \mathopen{}\left\lVert g\right\rVert\mathclose{}^2 \text{)}
> \\
> 4 - 16 s + 16 s^2 &\le 4 - 4s
> && \text{(expand the square)}
> \\
> 16 s^2 &\le 12 s
> && \text{(add } 16 s - 4 \text{ to both sides)}
> \\
> s &\le 3/4.
> && \text{(divide by } 16 s > 0 \text{)}
> \end{aligned}$$
>
> So $s = 1/2$ satisfies the condition: $f(0) = 0 \le 4 - 2 = 2$. And $s = 1$ does not: $f(-2) = 4 > 4 - 4 = 0$.

> **NOTE:**
>
> **Definition 2 (Backtracking line search)** Let $s_0 > 0$ be an initial step length, $\beta \in (0, 1)$ a shrink factor, and $c \in (0, 1)$. **Backtracking line search** [\[1\]](#ref-wikipedia_backtracking_line_search) is the [line search](optimization-gradient-descent.llms.md#def-line-search) that chooses $s^{(t)}$ to be the largest of $s_0, \beta s_0, \beta^2 s_0, \ldots$ that satisfies the [Armijo condition](#def-armijo-condition) with constant $c$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)}$.

> **NOTE:**
>
> **Example 3 (Backtracking on a parabola)** For $f(x) = x^2$ at $x = 2$ with $c = 1/4$, the Armijo condition holds exactly when $s \le 3/4$ ([Example 2](#exm-armijo-condition)). With $s_0 = 1$ and $\beta = 1/2$, the trial step lengths are $1, 1/2, 1/4, \ldots$. The first, $s = 1$, exceeds $3/4$ and is rejected. The second, $s = 1/2$, is at most $3/4$ and is accepted. So backtracking chooses $s^{(0)} = 1/2$, after two evaluations of $f$.

> **NOTE:**
>
> **Theorem 2 (A bound on the error of gradient descent on a quadratic)** Let $\mathbf{S}$ be a $p \times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) with [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $\lambda_1, \ldots, \lambda_p$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \in \mathbb{R}^p$, and let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, whose unique [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* = \mathbf{S}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$ ([Theorem 3 in Newton’s Method](optimization-newton.llms.md#thm-newton-quadratic)). [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$ from any ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$ has [errors](optimization-newton.llms.md#def-iterate-error) satisfying, for $t = 1, 2, \ldots$,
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
> **Example 4 (The error multiplier for a step length of one quarter)** Let $\mathbf{S} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ with [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $3$ and $1$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{2 \times 1}$, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{2 \times 1}$. With $s= 0.25$, the factors $1 - s\,\lambda_i$ are $0.25$ and $0.75$, so $\rho(s) = 0.75$ and
>
> $$\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right\rVert\mathclose{} \le 0.75^t\,\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}\right\rVert\mathclose{}.$$
>
> Along the [eigenvector](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) for $\lambda= 3$ the [error](optimization-newton.llms.md#def-iterate-error) shrinks fast, and along the eigenvector for $\lambda= 1$ it shrinks slowly; the [bound](https://morrison-lab.github.io/mcs/sets.html#def-bound) follows the slower one.

> **NOTE:**
>
> **Theorem 3 (The best constant step length)** In the setting of [Theorem 2](#thm-gd-quadratic-error), let $\lambda_{\min}$ and $\lambda_{\max}$ be the smallest and largest [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of $\mathbf{S}$. The factor $\rho(s) = \max_i \mathopen{}\left|1 - s\,\lambda_i\right|\mathclose{}$ of [Theorem 2](#thm-gd-quadratic-error) is smallest over $s> 0$ at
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
> **Example 5 (The best step length for eigenvalues 3 and 1)** For $\mathbf{S} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ with [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $3$ and $1$, [Theorem 3](#thm-best-constant-step) gives $s^* = 2 / (3 + 1) = 0.5$, the [condition number](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-condition-number) $\kappa= 3$, and $\rho(s^*) = (3 - 1) / (3 + 1) = 0.5$. A grid search over $s= 0.01, 0.02, \ldots, 1$ finds the smallest $\rho(s)$ at $s= 0.5$, the same [step length](optimization-gradient-descent.llms.md#def-gradient-descent). Each step then multiplies the [error](optimization-newton.llms.md#def-iterate-error) by at most $0.5$.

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
> [![Plot of the error factor against the step length, from 0 to 1. A solid blue curve falls in a straight line from 1 at a step length of 0 to a sharp minimum of 0.5 at a step length of 0.5, then rises in a straight line, crossing 1 at a step length of 0.667 and reaching 2 at a step length of 1. A dotted horizontal line marks 1. A dashed vermilion vertical line marks 0.5.](optimization-step-length_files/figure-html/best-constant-step-plot-r-1.png)](optimization-step-length_files/figure-html/best-constant-step-plot-r-1.png "Figure 2: The factor \rho(s) of Example 5 against the step length s (solid). The best step length (dashed) is where the curve is lowest, and the bound on the error shrinks only where the curve is below 1 (dotted).")
>
> ## Python
>
> [![Plot of the error factor against the step length, from 0 to 1. A solid blue curve falls in a straight line from 1 at a step length of 0 to a sharp minimum of 0.5 at a step length of 0.5, then rises in a straight line, crossing 1 at a step length of 0.667 and reaching 2 at a step length of 1. A dotted horizontal line marks 1. A dashed vermilion vertical line marks 0.5.](optimization-step-length_files/figure-html/best-constant-step-plot-python-1.png)](optimization-step-length_files/figure-html/best-constant-step-plot-python-1.png "Figure 2: The factor \rho(s) of Example 5 against the step length s (solid). The best step length (dashed) is where the curve is lowest, and the bound on the error shrinks only where the curve is below 1 (dotted).")
>
> Figure 2: The factor $\rho(s)$ of [Example 5](#exm-best-constant-step) against the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$ (solid). The best step length (dashed) is where the curve is lowest, and the [bound](https://morrison-lab.github.io/mcs/sets.html#def-bound) on the [error](optimization-newton.llms.md#def-iterate-error) shrinks only where the curve is below $1$ (dotted).

> **NOTE:**
>
> **Exercise 2 (Which step lengths shrink the error bound)** In the setting of [Theorem 2](#thm-gd-quadratic-error), find all $s> 0$ with $\rho(s) < 1$, and write the answer as a condition on $s$ that involves $\lambda_{\max}$.

> **NOTE:**
>
> *Solution 2*. $\rho(s) < 1$ says that $\mathopen{}\left|1 - s\,\lambda_i\right|\mathclose{} < 1$ for every $i$, which is $-1 < 1 - s\,\lambda_i < 1$. The right [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality) holds for every $s> 0$ because $\lambda_i > 0$. The left inequality is $s\,\lambda_i < 2$, that is, $s< 2 / \lambda_i$. These $p$ [inequalities](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality), one for each [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue), all hold exactly when the inequality for the largest eigenvalue holds, since it is the most restrictive:
>
> $$0 < s< \frac{2}{\lambda_{\max}}.$$

> **NOTE:**
>
> **Exercise 3 (The best step length for eigenvalues 1 and 9)** In [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent), a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) that is too short [converges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) slowly, and one that is too long [diverges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-divergent-sequence). [Theorem 3](#thm-best-constant-step) gives the best one from the [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of $\mathbf{S}$.
>
> Let $\mathbf{S} = \begin{bmatrix} 1 & 0 \\ 0 & 9 \end{bmatrix}$. Using [Theorem 3](#thm-best-constant-step), find $s^*$.

> **NOTE:**
>
> *Solution 3*. $\mathbf{S}$ is diagonal, so its [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) are its [diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-main-diagonal) $1$ and $9$. Then
>
> $$s^* = \frac{2}{1 + 9} = 0.2.$$

> **NOTE:**
>
> **Exercise 4 (The best error factor for eigenvalues 1 and 9)** In the setting of [Exercise 3](#exr-best-step-length), find $\rho(s^*)$.

> **NOTE:**
>
> *Solution 4*. The [condition number](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-condition-number) is $\kappa(\mathbf{S}) = 9 / 1 = 9$, so by [Theorem 3](#thm-best-constant-step)
>
> $$\rho(s^*) = \frac{9 - 1}{9 + 1} = 0.8.$$

> **NOTE:**
>
> **Exercise 5 (Steps to cut the error bound by a factor of ten)** In the setting of [Exercise 3](#exr-best-step-length) and [Exercise 4](#exr-best-step-factor), find the smallest $t = 1, 2, \ldots$ with $\rho(s^*)^t \le 0.1$.

> **NOTE:**
>
> *Solution 5*. From [Solution 4](#sol-best-step-factor), $\rho(s^*) = 0.8$. Taking logarithms, $\rho(s^*)^t \le 0.1$ becomes $t \ln \rho(s^*) \le \ln 0.1$. Here $\ln \rho(s^*) < 0$, so dividing by it flips the [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality): $t \ge \ln 0.1 / \ln \rho(s^*) \approx 10.32$. The smallest such $t$ is $11$.

# 2 Adding momentum and adaptive steps

> **NOTE:**
>
> **Definition 3 (Momentum coefficient)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(1)}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(2)}, \ldots$ be vectors in $\mathbb{R}^p$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)}$ be a running **velocity** built from them. The **momentum coefficient** $\beta \in [0, 1)$ is the factor that multiplies the previous velocity in
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)} \stackrel{\text{def}}{=}\beta\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t-1)} + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(t)},$$
>
> for $t = 1, 2, \ldots$, with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(0)} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$.

> **NOTE:**
>
> **Example 6 (How far back the velocity remembers)** Unrolling the recursion, the vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(t-k)}$ enters $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)}$ with factor $\beta^k$, for $k < t$. These factors add up to at most $\sum_{k=0}^{\infty} \beta^k = 1 / (1 - \beta)$. As a rule of thumb, the [velocity](#def-momentum-coefficient) is therefore dominated by the last $1 / (1 - \beta)$ vectors.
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
> At $\beta = 0$ the [velocity](#def-momentum-coefficient) is the current vector alone, and at $\beta = 0.99$ it combines about 100 vectors.

> **NOTE:**
>
> **Definition 4 (Momentum (heavy-ball method))** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$ be a starting point, let $s> 0$ be a [step length](optimization-gradient-descent.llms.md#def-gradient-descent), and let $\beta \in [0, 1)$ be a [momentum coefficient](#def-momentum-coefficient). **Momentum** (the **heavy-ball method**) updates, for $t = 1, 2, \ldots$, by
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)} &\stackrel{\text{def}}{=}\beta\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t-1)} + \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)}) \\
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)} &\stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)} - s\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)},
> \end{aligned}$$
>
> with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(0)} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$.

> **NOTE:**
>
> **Example 7 (Momentum on a one-dimensional quadratic)** Let $f(x) = \tfrac{1}{2} x^2$, so $\frac{\partial}{\partial x} f(x) = x$. Start at $x^{(0)} = 1$ with $s= 0.1$, and take $20$ updates with $\beta = 0$, which is plain [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent), and with $\beta = 0.9$:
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
> **Definition 5 (Adaptive method)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$ be a starting point, let $s> 0$ be a [step length](optimization-gradient-descent.llms.md#def-gradient-descent), let $\rho \in [0, 1)$ be a decay factor, and let $\epsilon > 0$. Write $g_j^{(t)}$ for coordinate $j$ of $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)})$. An **adaptive method** is defined, for $t = 1, 2, \ldots$ and each coordinate $j = 1, \ldots, p$,
>
> $$\begin{aligned}
> u_j^{(t)} &\stackrel{\text{def}}{=}\rho\,u_j^{(t-1)} + (1 - \rho)\,\mathopen{}\left(g_j^{(t)}\right)\mathclose{}^2 \\
> x_j^{(t)} &\stackrel{\text{def}}{=}x_j^{(t-1)} - s\,\frac{g_j^{(t)}}{\sqrt{u_j^{(t)}} + \epsilon},
> \end{aligned}$$
>
> with $u_j^{(0)} \stackrel{\text{def}}{=}0$.

> **NOTE:**
>
> **Example 8 (Two coordinates on very different scales)** Suppose the two coordinates of the gradient start at $g_1^{(1)} = 100$ and $g_2^{(1)} = 0.01$, and both shrink by a factor of $0.5$ at each update. Take $\rho = 0.9$, and look at the first $5$ updates. Dividing by the root of the running average gives the factor $g_j^{(t)} / \sqrt{u_j^{(t)}}$ that multiplies $s$ in the update of each coordinate:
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
> **Definition 6 (Adam)** Let $f$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$, $s$ and $\epsilon$ be as in an [adaptive method](#def-adaptive-method), and let $\beta_1, \beta_2 \in [0, 1)$, where $\beta_2$ plays the role of the decay factor $\rho$. Write $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(t)}$ for $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)})$. The **Adam** method [\[3\]](#ref-kingma2015adam) is defined, for $t = 1, 2, \ldots$,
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
> **Example 9 (The first Adam step ignores the size of the gradient)** Let $f(x) = \tfrac{1}{2} x^2$, so $\frac{\partial}{\partial x} f(x) = x$, and take $s= 0.1$, $\beta_1 = 0.9$, $\beta_2 = 0.999$ and $\epsilon = 10^{-8}$. At $t = 1$ the corrections for the zero start of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ and $u_j$ cancel the factors $1 - \beta_1$ and $1 - \beta_2$, so $\hat{m}^{(1)} = g^{(1)}$ and $\hat{u}^{(1)} = \mathopen{}\left(g^{(1)}\right)\mathclose{}^2$. The first step is then $s\, g^{(1)} / (|g^{(1)}| + \epsilon)$, which is about $s$ in size. Start at $x^{(0)} = 2$ and at $x^{(0)} = 2000$:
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
> **Definition 7 (Piecewise constant schedule)** Let ${{s}^{(0)}} > 0$ be the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) before update $1$, let $\gamma\in (0, 1)$ be a drop factor, and let $t_1 < t_2 < \cdots$ be update counts. The **piecewise constant schedule** is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}{{s}^{(0)}}\,\gamma^{k(t)},
> \qquad
> k(t) \stackrel{\text{def}}{=}{\mathopen{}\left|{\mathopen{}\left\{j : t_j \le t\right\}\mathclose{}}\right|\mathclose{}}.$$

> **NOTE:**
>
> **Example 10 (A ten-fold drop twice)** Take ${{s}^{(0)}} = 0.1$ and $\gamma= 0.1$, with drops at $t_1 = 30$ and $t_2 = 60$. The [step length](#def-piecewise-constant-schedule) just before and at each drop is:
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
> **Definition 8 (Linear decay)** Let $\tau$ be a number of updates, and let ${{s}^{(0)}}, {{s}^{(\tau)}} > 0$ be the [step lengths](optimization-gradient-descent.llms.md#def-gradient-descent) before update $1$ and after update $\tau$. The **linear decay** schedule is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}\mathopen{}\left(1 - \zeta\right)\mathclose{}\,{{s}^{(0)}} + \zeta\,{{s}^{(\tau)}},
> \qquad
> \zeta\stackrel{\text{def}}{=}{\min\mathopen{}\left(\frac{t}{\tau}, 1\right)\mathclose{}}.$$

> **NOTE:**
>
> **Example 11 (Linear decay between two step lengths)** Take ${{s}^{(0)}} = 0.1$, ${{s}^{(\tau)}} = 0.001$ and $\tau= 90$. The [step length](#def-linear-decay) at $t = 0, 45, 90, 120$ is:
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
> **Definition 9 (Exponential decay)** Let ${{s}^{(0)}} > 0$ be the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) before update $1$, and let $\gamma\in (0, 1)$ be a decay factor. The **exponential decay** schedule is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}{{s}^{(0)}}\,\gamma^t.$$

> **NOTE:**
>
> **Example 12 (The same factor over two run lengths)** Take ${{s}^{(0)}} = 0.1$ and $\gamma= 0.99$. The [step length](#def-exponential-decay) at $t = 1000$ and at $t = 100000$ is:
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
> **Definition 10 (Cosine decay)** Let $\tau$ be a number of updates, and let ${{s}^{(0)}} > 0$ be the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) before update $1$. The **cosine decay** schedule [\[4\]](#ref-loshchilov2017sgdr) is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}\frac{{{s}^{(0)}}}{2}\mathopen{}\left(1 + \cos\frac{\pi t}{\tau}\right)\mathclose{},
> \qquad
> t = 0, 1, \ldots, \tau.$$

> **NOTE:**
>
> **Example 13 (Cosine decay over a fixed run)** Take ${{s}^{(0)}} = 0.1$ and $\tau= 90$. The [step length](#def-cosine-decay) at $t = 0, 15, 45, 75, 90$ is:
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
> *Remark 2* (Restarting the cosine schedule). Restarting the schedule periodically is a common variant of [cosine decay](#def-cosine-decay) [\[4\]](#ref-loshchilov2017sgdr): jump the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) back to ${{s}^{(0)}}$ and decay again. One motivation is that the jump can move the [iterates](optimization-newton.llms.md#def-iterate) out of one [basin of attraction](optimization-gradient-descent.llms.md#def-basin-of-attraction) and into a better one.

# Definitions on this page

- [Definition 1 (Armijo condition)](#def-armijo-condition)
- [Definition 2 (Backtracking line search)](#def-backtracking-line-search)
- [Definition 3 (Momentum coefficient)](#def-momentum-coefficient)
- [Definition 4 (Momentum (heavy-ball method))](#def-momentum)
- [Definition 5 (Adaptive method)](#def-adaptive-method)
- [Definition 6 (Adam)](#def-adam)
- [Definition 7 (Piecewise constant schedule)](#def-piecewise-constant-schedule)
- [Definition 8 (Linear decay)](#def-linear-decay)
- [Definition 9 (Exponential decay)](#def-exponential-decay)
- [Definition 10 (Cosine decay)](#def-cosine-decay)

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
