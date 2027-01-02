# Quasi-Newton Methods

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 17:04:50 (PST)

> **NOTE:**
>
> This section is adapted from the quasi-Newton lecture of Zhou [\[1\]](#ref-zhou2025quasinewton), used under the MIT License. The license text is:
>
> > Copyright (c) 2025 ucla-biostat-257
> >
> > Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
> >
> > The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
> >
> > THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
>
> From the source, this section takes the order of ideas: the cost of Newton’s method, the secant condition, and the BFGS and limited-memory BFGS updates. The source states the updates as solutions of nearest-matrix problems without proof. Here the BFGS and Davidon-Fletcher-Powell updates are written out. The two theorems about the Davidon-Fletcher-Powell update and its comparison with BFGS are not from the source. The rank-1 update, the nearest-matrix derivation, the history, and the Julia code are not part of this section.

# 1 Secant condition

> **NOTE:**
>
> **Definition 1 (Secant condition)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+ \in \mathbb{R}^p$. Write $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+ - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ for the step and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\stackrel{\text{def}}{=}\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+) - \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ for the change in the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative). A [symmetric matrix](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) $\mathbf{B}$ satisfies the **secant condition** [\[2, Ch. 6\]](#ref-nocedal2006numerical) for $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$ when
>
> $$\mathbf{B} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}.$$

> **NOTE:**
>
> **Example 1 (The Hessian of a quadratic function satisfies the secant condition)**  
>
> Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{Q} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with $\mathbf{Q}$ [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix). Then $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathbf{Q} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$, so for any $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+$
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
> &= (\mathbf{Q} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+ - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}) - (\mathbf{Q} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}})
> && \text{(gradient at each point)}
> \\
> &= \mathbf{Q} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+ - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> && \text{(collect terms)}
> \\
> &= \mathbf{Q} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}.
> && \text{(definition of } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} \text{)}
> \end{aligned}$$
>
> So the [Hessian](vector-calculus-hessian.llms.md#def-hessian) $\mathbf{Q}$ of the [quadratic function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-quadratic-polynomial) satisfies the [secant condition](#def-secant-condition) for every step. For a general $f$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\approx \mathbf{H}_f \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}$ holds for a short step, with $\mathbf{H}_f$ the Hessian of $f$ near the step, which is why a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) that satisfies the secant condition is a reasonable stand-in for the Hessian.

# 2 Quasi-Newton steps

> **NOTE:**
>
> **Definition 2 (Quasi-Newton method)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$ be a starting point, and let $\mathbf{H}^{(0)}$ be a [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). A **quasi-Newton method** [\[2, Ch. 6\]](#ref-nocedal2006numerical) produces, for $t = 0, 1, 2, \ldots$,
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t+1)} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)} - \alpha^{(t)} \mathbf{H}^{(t)} \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)}),$$
>
> where $\alpha^{(t)} > 0$ is a [step length](optimization-gradient-descent.llms.md#def-gradient-descent) chosen by a [line search](optimization-gradient-descent.llms.md#def-line-search), and $\mathbf{H}^{(t+1)}$ is a [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) positive definite matrix whose [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) satisfies the [secant condition](#def-secant-condition), that is, $\mathbf{H}^{(t+1)} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}^{(t)} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}^{(t)}$, with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}^{(t)} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t+1)} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}^{(t)} = \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t+1)}) - \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)})$.

> **NOTE:**
>
> **Example 2 (One quasi-Newton step on a quadratic function)** Take $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{Q} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with $\mathbf{Q} = \begin{bmatrix} 4 & 1 \\ 1 & 3 \end{bmatrix}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} = {(1, 2)}^{\top}$ ([Example 1](#exm-secant-condition)), $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and $\mathbf{H}^{(0)} = \mathbf{I}_2$. For a [quadratic function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-quadratic-polynomial), the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) that minimizes $f$ along a [direction](vector-calculus-gradients.llms.md#def-direction) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}$ is $\alpha = -\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} / {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{Q} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}$.
>
> ``` downlit
> q_entries <- c(4, 1, 1, 3)
> Q <- matrix(q_entries, nrow = 2)
> b <- c(1, 2)
> x0 <- c(0, 0)
> H0 <- diag(2)
> q_x0 <- drop(Q %*% x0)
> grad0 <- q_x0 - b
> d <- -drop(H0 %*% grad0)
> q_d <- drop(Q %*% d)
> step <- -sum(grad0 * d) / sum(d * q_d)
> x1 <- x0 + step * d
> q_x1 <- drop(Q %*% x1)
> grad1 <- q_x1 - b
> f0 <- 0.5 * sum(x0 * q_x0) - sum(b * x0)
> f1 <- 0.5 * sum(x1 * q_x1) - sum(b * x1)
> s <- x1 - x0
> y <- grad1 - grad0
> ```
>
> The step length is 0.25, which moves the [iterate](optimization-newton.llms.md#def-iterate) to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(1)} = (0.25, 0.5)$ and lowers $f$ from 0 to -0.625. The difference of the [gradients](vector-calculus-gradients.llms.md#def-vector-derivative), $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}^{(0)} = (1.5, 1.75)$, is $\mathbf{Q} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}^{(0)}$, which is the [secant condition](#def-secant-condition) for a quadratic function.

> **NOTE:**
>
> Show code
>
> ``` downlit
> qn_x_qn <- seq(-0.4, 0.6, length.out = 101)
> qn_y_qn <- seq(-0.2, 1, length.out = 101)
> qn_grid_qn <- tidyr::expand_grid(x = qn_x_qn, y = qn_y_qn)
> qn_gx_qn <- qn_grid_qn$x
> qn_gy_qn <- qn_grid_qn$y
> qn_quad_qn <- 0.5 * (4 * qn_gx_qn^2 + 2 * qn_gx_qn * qn_gy_qn + 3 * qn_gy_qn^2)
> qn_lin_qn <- qn_gx_qn + 2 * qn_gy_qn
> qn_grid_qn$z <- qn_quad_qn - qn_lin_qn
> qn_star_qn <- c(1, 7) / 11
> qn_start_qn <- tibble::tibble(x = 0, y = 0)
> qn_next_qn <- tibble::tibble(x = 0.25, y = 0.5)
> qn_min_qn <- tibble::tibble(x = qn_star_qn[1], y = qn_star_qn[2])
> qn_step_qn <- tibble::tibble(x = 0, y = 0, xend = 0.25, yend = 0.5)
> qn_rest_qn <- tibble::tibble(
>   x = 0.25, y = 0.5, xend = qn_star_qn[1], yend = qn_star_qn[2]
> )
> qn_len_qn <- grid::unit(0.15, "inches")
> qn_arrow_qn <- grid::arrow(length = qn_len_qn)
> qn_aes_qn <- ggplot2::aes(x, y)
> qn_seg_qn <- ggplot2::aes(xend = xend, yend = yend)
> ggplot2::ggplot(qn_grid_qn, qn_aes_qn) +
>   ggplot2::geom_contour(ggplot2::aes(z = z), colour = "grey70", bins = 12) +
>   ggplot2::geom_segment(
>     data = qn_step_qn, mapping = qn_seg_qn, colour = "#0072B2",
>     arrow = qn_arrow_qn
>   ) +
>   ggplot2::geom_segment(
>     data = qn_rest_qn, mapping = qn_seg_qn, colour = "#D55E00",
>     linetype = "dashed", arrow = qn_arrow_qn
>   ) +
>   ggplot2::geom_point(data = qn_start_qn, colour = "#0072B2", size = 3) +
>   ggplot2::geom_point(data = qn_next_qn, colour = "#D55E00", size = 3) +
>   ggplot2::geom_point(
>     data = qn_min_qn, colour = "#0072B2", size = 3, shape = 15
>   ) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(x = "first coordinate", y = "second coordinate")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> qn_x_ax = np.linspace(-0.4, 0.6, 101)
> qn_y_ax = np.linspace(-0.2, 1, 101)
> qn_xx_ax, qn_yy_ax = np.meshgrid(qn_x_ax, qn_y_ax)
> qn_quad_ax = 0.5 * (4 * qn_xx_ax**2 + 2 * qn_xx_ax * qn_yy_ax + 3 * qn_yy_ax**2)
> qn_z_ax = qn_quad_ax - qn_xx_ax - 2 * qn_yy_ax
> qn_star_ax = np.array([1, 7]) / 11
> fig, ax = plt.subplots(figsize=(6, 4.5), layout="constrained")
> ax.contour(
>     qn_xx_ax, qn_yy_ax, qn_z_ax, levels=12, colors="0.7",
>     negative_linestyles="solid",
> )
> ax.annotate("", xy=(0.25, 0.5), xytext=(0, 0), arrowprops={"arrowstyle": "->", "color": "#0072B2"})
> ax.annotate(
>     "", xy=qn_star_ax, xytext=(0.25, 0.5),
>     arrowprops={"arrowstyle": "->", "color": "#D55E00", "linestyle": "dashed"},
> )
> ax.plot(0, 0, "o", color="#0072B2", markersize=8)
> ax.plot(0.25, 0.5, "o", color="#D55E00", markersize=8)
> ax.plot(qn_star_ax[0], qn_star_ax[1], "s", color="#0072B2", markersize=8)
> ax.set_aspect("equal")
> ax.set_xlabel("first coordinate")
> ax.set_ylabel("second coordinate")
> plt.show();
> ```
>
> ## R
>
> [![Contour plot of the quadratic function f with level curves that are tilted ellipses, centred near the point (0.09, 0.64). A blue circle at the origin marks the starting point, and a solid blue arrow runs from it to a vermilion circle at (0.25, 0.5), the iterate after one step. A dashed vermilion arrow runs from that iterate to a blue square at (0.09, 0.64), the minimizer, which is the ellipses' centre.](optimization-quasi-newton_files/figure-html/quasi-newton-step-fig-r-1.png)](optimization-quasi-newton_files/figure-html/quasi-newton-step-fig-r-1.png "Figure 1: Level curves of the quadratic function f from Example 2. The first step (solid arrow) moves from \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} (blue circle) to \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(1)} (vermilion circle) in the steepest-descent direction, because \mathbf{H}^{(0)} = \mathbf{I}_2. The minimizer (blue square) is the center of the ellipses.  The dashed arrow shows the step that remains. A quasi-Newton matrix that approximates \mathbf{Q}^{-1} would aim the next step at that center rather than along the gradient.")
>
> ## Python
>
> [![Contour plot of the quadratic function f with level curves that are tilted ellipses, centred near the point (0.09, 0.64). A blue circle at the origin marks the starting point, and a solid blue arrow runs from it to a vermilion circle at (0.25, 0.5), the iterate after one step. A dashed vermilion arrow runs from that iterate to a blue square at (0.09, 0.64), the minimizer, which is the ellipses' centre.](optimization-quasi-newton_files/figure-html/quasi-newton-step-fig-python-1.png)](optimization-quasi-newton_files/figure-html/quasi-newton-step-fig-python-1.png "Figure 1: Level curves of the quadratic function f from Example 2. The first step (solid arrow) moves from \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} (blue circle) to \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(1)} (vermilion circle) in the steepest-descent direction, because \mathbf{H}^{(0)} = \mathbf{I}_2. The minimizer (blue square) is the center of the ellipses.  The dashed arrow shows the step that remains. A quasi-Newton matrix that approximates \mathbf{Q}^{-1} would aim the next step at that center rather than along the gradient.")
>
> Figure 1: [Level curves](vector-calculus-gradients.llms.md#def-level-set) of the [quadratic function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-quadratic-polynomial) $f$ from [Example 2](#exm-quasi-newton-step). The first step (solid arrow) moves from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ (blue circle) to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(1)}$ (vermilion circle) in the [steepest-descent](optimization-gradient-descent.llms.md#def-gradient-descent) [direction](vector-calculus-gradients.llms.md#def-direction), because $\mathbf{H}^{(0)} = \mathbf{I}_2$. The [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) (blue square) is the center of the [ellipses](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-ellipse). The dashed arrow shows the step that remains. A [quasi-Newton](#def-quasi-newton-method) [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) that approximates $\mathbf{Q}^{-1}$ would aim the next step at that center rather than along the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative).

> **NOTE:**
>
> Show code
>
> ``` downlit
> qn_x_sf <- seq(-0.4, 0.6, length.out = 101)
> qn_y_sf <- seq(-0.2, 1, length.out = 101)
> qn_grid_sf <- tidyr::expand_grid(x = qn_x_sf, y = qn_y_sf)
> qn_quad_sf <- 4 * qn_grid_sf$x^2 + 2 * qn_grid_sf$x * qn_grid_sf$y
> qn_quad_sf <- 0.5 * (qn_quad_sf + 3 * qn_grid_sf$y^2)
> qn_value_sf <- qn_quad_sf - qn_grid_sf$x - 2 * qn_grid_sf$y
> qn_ny_sf <- length(qn_y_sf)
> qn_z_sf <- matrix(qn_value_sf, nrow = qn_ny_sf)
> qn_p_x_sf <- c(0, 0.25, 1 / 11)
> qn_p_y_sf <- c(0, 0.5, 7 / 11)
> qn_p_label_sf <- c("start", "after one step", "minimizer")
> qn_p_color_sf <- c("#0072B2", "#D55E00", "#0072B2")
> qn_p_symbol_sf <- c("circle", "circle", "square")
> qn_pts_sf <- tibble::tibble(
>   x = qn_p_x_sf,
>   y = qn_p_y_sf,
>   label = qn_p_label_sf,
>   color = qn_p_color_sf,
>   symbol = qn_p_symbol_sf
> )
> qn_pq_sf <- 4 * qn_pts_sf$x^2 + 2 * qn_pts_sf$x * qn_pts_sf$y
> qn_pq_sf <- 0.5 * (qn_pq_sf + 3 * qn_pts_sf$y^2)
> qn_pts_sf$z <- qn_pq_sf - qn_pts_sf$x - 2 * qn_pts_sf$y
> qn_marker_sf <- list(color = ~color, size = 6, symbol = ~symbol)
> qn_stops_sf <- c(0, 1)
> qn_cols_sf <- c("#E5E5E5", "#808080")
> qn_scale_sf <- list(qn_stops_sf, qn_cols_sf)
> qn_eye_sf <- list(x = 1.6, y = -1.6, z = 0.9)
> qn_camera_sf <- list(eye = qn_eye_sf)
> qn_xaxis_sf <- list(title = "first coordinate")
> qn_yaxis_sf <- list(title = "second coordinate")
> qn_zaxis_sf <- list(title = "f(x)")
> qn_scene_sf <- list(
>   xaxis = qn_xaxis_sf,
>   yaxis = qn_yaxis_sf,
>   zaxis = qn_zaxis_sf,
>   camera = qn_camera_sf
> )
> qn_legend_sf <- list(orientation = "h")
> plotly::plot_ly() |>
>   plotly::add_surface(
>     x = qn_x_sf,
>     y = qn_y_sf,
>     z = qn_z_sf,
>     colorscale = qn_scale_sf,
>     showscale = FALSE,
>     opacity = 0.7
>   ) |>
>   plotly::add_markers(
>     data = qn_pts_sf,
>     x = ~x,
>     y = ~y,
>     z = ~z,
>     text = ~label,
>     hoverinfo = "text",
>     showlegend = FALSE,
>     marker = qn_marker_sf
>   ) |>
>   plotly::layout(scene = qn_scene_sf, legend = qn_legend_sf)
> ```
>
> Show code
>
> ``` python
> import html
> import numpy as np
> import plotly.graph_objects as go
>
> fig_alt = (
>     "Surface plot of the quadratic function f over first coordinates from -0.4 "
>     "to 0.6 and second coordinates from -0.2 to 1, a bowl-shaped surface whose "
>     "lowest point is above the point (0.09, 0.64). Three markers lie on the "
>     "surface. A blue circle at the origin is the starting point, a vermilion "
>     "circle above (0.25, 0.5) is the iterate after one step, and a blue square "
>     "above (0.09, 0.64) is the minimizer, at the bottom of the bowl."
> )
>
> qn_x_3d = np.linspace(-0.4, 0.6, 101)
> qn_y_3d = np.linspace(-0.2, 1, 101)
> qn_xx_3d, qn_yy_3d = np.meshgrid(qn_x_3d, qn_y_3d)
>
>
> def qn_f_3d(x, y):
>     return 0.5 * (4 * x**2 + 2 * x * y + 3 * y**2) - x - 2 * y
>
>
> qn_pts_x_3d = np.array([0, 0.25, 1 / 11])
> qn_pts_y_3d = np.array([0, 0.5, 7 / 11])
> qn_pts_z_3d = qn_f_3d(qn_pts_x_3d, qn_pts_y_3d)
> qn_marks_3d = [
>     ("start", "#0072B2", "circle"),
>     ("after one step", "#D55E00", "circle"),
>     ("minimizer", "#0072B2", "square"),
> ]
> fig = go.Figure(data=[
>     go.Surface(
>         x=qn_x_3d,
>         y=qn_y_3d,
>         z=qn_f_3d(qn_xx_3d, qn_yy_3d),
>         colorscale=[[0, "#E5E5E5"], [1, "#808080"]],
>         showscale=False,
>         opacity=0.6,
>         showlegend=False,
>     ),
> ])
> for i, (name, color, symbol) in enumerate(qn_marks_3d):
>     fig.add_trace(go.Scatter3d(
>         x=[qn_pts_x_3d[i]], y=[qn_pts_y_3d[i]], z=[qn_pts_z_3d[i]],
>         mode="markers",
>         marker=dict(color=color, size=4, symbol=symbol), name=name));
> fig.update_layout(
>     scene=dict(
>         xaxis_title="first coordinate",
>         yaxis_title="second coordinate",
>         zaxis_title="f(x)",
>         camera=dict(eye=dict(x=1.6, y=-1.6, z=0.9)),
>     ),
>     legend=dict(orientation="h"),
> );
> print(
>     "```{=html}\n"
>     + f'<div role="img" aria-label="{html.escape(fig_alt)}">\n'
>     + fig.to_html(full_html=False, include_plotlyjs="cdn")
>     + "\n</div>\n```"
> )
> ```
>
> ## R
>
> ## Python
>
> Figure 2: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of the [quadratic function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-quadratic-polynomial) $f$ from [Example 2](#exm-quasi-newton-step), the surface whose [level curves](vector-calculus-gradients.llms.md#def-level-set) are in [Figure 1](#fig-quasi-newton-step). The start $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ (blue circle), the point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(1)}$ reached after one [steepest-descent](optimization-gradient-descent.llms.md#def-gradient-descent) step (vermilion circle), and the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) (blue square) at the bottom of the bowl are marked on the surface.

> **NOTE:**
>
> *Remark 1* (Why a quasi-Newton method is used). Because $\mathbf{H}^{(t)}$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), $-\mathbf{H}^{(t)} \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)})$ is a [descent direction](optimization-gradient-descent.llms.md#def-descent-direction), so, when the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) is not $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, a [line search](optimization-gradient-descent.llms.md#def-line-search) finds a step that decreases $f$. [Newton’s method](optimization-newton.llms.md#def-newton-method) needs the Hessian and the solution of a system of equations at every iteration, which costs about $p^3$ operations for a dense $p \times p$ Hessian, and requires the formulas for its entries. A [quasi-Newton method](#def-quasi-newton-method) needs only the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) and an update of $\mathbf{H}^{(t)}$ costing about $p^2$ operations. Near a minimizer the method speeds up superlinearly: faster than [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent), slower than Newton’s method [\[2, Ch. 6\]](#ref-nocedal2006numerical). Replacing $\mathbf{H}^{(t)}$ by $\mathbf{I}_p$ in the step formula gives [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent).

# 3 BFGS update

> **NOTE:**
>
> **Definition 3 (BFGS update (Broyden-Fletcher-Goldfarb-Shanno))** Let $\mathbf{H}$, an approximation of the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) [Hessian](vector-calculus-hessian.llms.md#def-hessian), be a $p \times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p$ satisfy $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} > 0$. With $\rho \stackrel{\text{def}}{=}1 / \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}$, the **BFGS update** [\[2, Ch. 6\]](#ref-nocedal2006numerical) of $\mathbf{H}$ is
>
> $$\mathbf{H}^+
> \stackrel{\text{def}}{=}\mathopen{}\left(\mathbf{I}_p - \rho \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top}\right)\mathclose{}
> \mathbf{H}
> \mathopen{}\left(\mathbf{I}_p - \rho \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}}^{\top}\right)\mathclose{}
> + \rho \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}}^{\top}.$$

> **NOTE:**
>
> **Example 3 (A BFGS update from the quasi-Newton step)** Continue [Example 2](#exm-quasi-newton-step) with $\mathbf{H} = \mathbf{I}_2$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}^{(0)}$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}^{(0)}$.
>
> ``` downlit
> rho <- 1 / sum(y * s)
> left <- diag(2) - rho * s %*% t(y)
> H1 <- left %*% H0 %*% t(left) + rho * s %*% t(s)
> H1
> #>         [,1]   [,2]
> #> [1,]  0.6625 -0.425
> #> [2,] -0.4250  0.650
> drop(H1 %*% y)
> #> [1] 0.25 0.50
> ```
>
> Here $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} = 1.25 > 0$, so $\rho = 0.8$. The updated [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) satisfies $\mathbf{H}^+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}= (0.25, 0.5)$, which is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} = (0.25, 0.5)$, and its smallest [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) is 0.231204, so $\mathbf{H}^+$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite).

> **NOTE:**
>
> *Remark 2* (The curvature condition $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} > 0$).
>
> If the [strict inequality](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) of [Theorem 1 in Convexity Tests in Several Variables](optimization-convexity.llms.md#thm-convex-first-order) holds for distinct [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space), then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} > 0$ for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+ - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}= \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+) - \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$. Add the versions at $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ and at $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+)$:
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+) + f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> > f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+)
> + \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}
> - \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^+) \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}},
> \tag{1}$$
>
> so $0 > -\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}$. For a general $f$, a [line search](optimization-gradient-descent.llms.md#def-line-search) that enforces a curvature condition on the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) (the Wolfe conditions [\[2, Ch. 3\]](#ref-nocedal2006numerical)) guarantees $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} > 0$. Such a step can be found along a [descent direction](optimization-gradient-descent.llms.md#def-descent-direction) when $f$ cannot keep decreasing forever.

# 4 DFP update

> **NOTE:**
>
> **Definition 4 (DFP update, Davidon-Fletcher-Powell update)** Let $\mathbf{H}$, an approximation of the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) [Hessian](vector-calculus-hessian.llms.md#def-hessian), be a $p \times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p$ satisfy $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} > 0$. The **DFP update** of $\mathbf{H}$, also called the **Davidon-Fletcher-Powell update**, is [\[3\]](#ref-fletcher1963rapidly)
>
> $$\mathbf{H}^+
> \stackrel{\text{def}}{=}\mathbf{H}
> - \frac{\mathopen{}\left(\mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{} {\mathopen{}\left(\mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}^{\top}}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}
> + \frac{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}}^{\top}}{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}}
> \tag{2}$$

> **NOTE:**
>
> **Example 4 (A DFP update from the quasi-Newton step)** Continue [Example 2](#exm-quasi-newton-step), with the same $\mathbf{H}$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ that [Example 3](#exm-bfgs-step) uses. This code computes the [DFP update](#def-dfp-update):
>
> Show code
>
> ``` downlit
> h_y <- H0 %*% y
> removed <- h_y %*% t(h_y) / sum(y * h_y)
> added <- s %*% t(s) / sum(y * s)
> H1_dfp <- H0 - removed + added
> H1_dfp
> #>            [,1]       [,2]
> #> [1,]  0.6264706 -0.3941176
> #> [2,] -0.3941176  0.6235294
> drop(H1_dfp %*% y)
> #> [1] 0.25 0.50
> ```
>
> Multiplying $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ by the updated [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) gives $(0.25, 0.5)$, which is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}$. Its smallest [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) is 0.2308796, so it is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). The entries differ from those of the [BFGS update](#def-bfgs-update) in [Example 3](#exm-bfgs-step), although both start from the same three inputs.

> **NOTE:**
>
> **Theorem 1 (The DFP update turns the change in the gradient into the step)** Let $\mathbf{H}^+$ be the [DFP update](#def-dfp-update) of $\mathbf{H}$ for the pair $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$. Then the update turns $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ into $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}$, as a [quasi-Newton method](#def-quasi-newton-method) requires:
>
> $$\mathbf{H}^+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} \tag{3}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \mathbf{H}^+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
> &= \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
> - \frac{\mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}
> \\
> &\quad + \frac{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}}
> && \text{(}\href{#def-dfp-update}{\text{Definition~4}}\text{)}
> \\
> &= \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}
> && \text{(simplify)}
> \\
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}
> && \text{(subtract)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Theorem 2 (The DFP update keeps the matrix positive definite)** Let $\mathbf{H}$ be a $p \times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p$ satisfy $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} > 0$. Then the [DFP update](#def-dfp-update) $\mathbf{H}^+$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite):
>
> $${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathbf{H}^+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} > 0, \quad \forall\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\neq \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} \tag{5}$$

> **NOTE:**
>
> *Proof*. Each term of [Equation 2](#eq-dfp-update) is [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix), so $\mathbf{H}^+$ is too. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\neq \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. Remove from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$ a multiple of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$:
>
> $$c \stackrel{\text{def}}{=}\frac{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}},
> \quad
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}\stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}- c \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
> \tag{6}$$
>
> The [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-quadratic-forms.html#def-quadratic-form) of $\mathbf{H}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}$ gives the first two terms of the update:
>
> $$\begin{aligned}
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} - 2 c \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> \\
> &\quad + c^2 \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
> && \text{(expand)}
> \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} - 2 c \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> \\
> &\quad + c \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> && \text{(value of } c \text{)}
> \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} - c \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> && \text{(add)}
> \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} - \frac{\mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right)\mathclose{}^2}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}
> && \text{(value of } c \text{)}
> \end{aligned}
> \tag{7}$$
>
> The quadratic form of the update is therefore a sum of two terms:
>
> $$\begin{aligned}
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathbf{H}^+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> - \frac{\mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right)\mathclose{}^2}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}
> \\
> &\quad + \frac{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right)\mathclose{}^2}{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}}
> && \text{(}\href{#def-dfp-update}{\text{Definition~4}}\text{)}
> \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}
> + \frac{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right)\mathclose{}^2}{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}}
> && \text{(}\href{#eq-dfp-pd-square}{\text{Equation~7}}\text{)}
> \end{aligned}
> \tag{8}$$
>
> Neither term is negative: the first is a quadratic form of a [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and the second is a [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) divided by a positive number. One of them is positive:
>
> - **If** $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}\neq \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$: the first term is positive, because $\mathbf{H}$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite).
> - **If** $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$: then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= c \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, and $c \neq 0$ because $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\neq \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. The second term is then positive:
>
> $$\begin{aligned}
> \frac{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right)\mathclose{}^2}{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}}
> &= \frac{c^2 \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}^2}{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}}
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= c \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\text{)}
> \\
> &= c^2 \, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}
> && \text{(simplify)}
> \\
> &> 0
> && \text{(} c \neq 0 \text{ and } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} > 0 \text{)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Example 5 (Without the curvature condition, the DFP formula can lose positive definiteness)** Take ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \frac{x_2^2 - x_1^2}{2}$, whose [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is ${(-x_1, x_2)}^{\top}$. The step from ${(1, 0)}^{\top}$ to ${(2, 0)}^{\top}$ is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} = {(1, 0)}^{\top}$, and the gradient changes by $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}= {(-1, 0)}^{\top}$. Here $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}} = -1$, so [Theorem 2](#thm-dfp-positive-definite) does not apply. With $\mathbf{H} = \mathbf{I}_2$, the formula in [Equation 2](#eq-dfp-update) gives
>
> $$\begin{aligned}
> \mathbf{H}^+
> &= \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
> \\
> &\quad - \frac{1}{1} \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}
> + \frac{1}{-1} \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}
> && \text{(use values)}
> \\
> &= \begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}
> && \text{(add)}
> \end{aligned}
> \tag{10}$$
>
> Multiplying $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ by this [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) still gives $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}$. It is not [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), because its first diagonal entry is negative. [Remark 2](#rem-bfgs-curvature) says how a [line search](optimization-gradient-descent.llms.md#def-line-search) avoids such a step.

> **NOTE:**
>
> **Example 6 (DFP repairs a poor starting matrix more slowly than BFGS)** Minimize the [quadratic function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-quadratic-polynomial) of [Example 2](#exm-quasi-newton-step) from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, with [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $1$ at every step. Start from a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) whose second diagonal entry is far too small:
>
> $${{\mathbf{H}}^{(0)}} \stackrel{\text{def}}{=}
> \begin{bmatrix} 1/4 & 0 \\ 0 & 1/100 \end{bmatrix}
> \tag{11}$$
>
> This matrix approximates the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of the [Hessian](vector-calculus-hessian.llms.md#def-hessian), whose second diagonal entry is $4/11$. The first steps therefore barely change the second coordinate.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # Q and b are the matrix and vector of the quasi-Newton step example.
> > dfp_start_entries <- c(1 / 4, 1 / 100)
> > dfp_max_steps <- 100
> > dfp_solution <- solve(Q, b)
> > dfp_methods <- c("BFGS", "DFP")
> > dfp_colours <- c(BFGS = "#0072B2", DFP = "#D55E00")
> > dfp_runs <- list()
> > dfp_counts <- list()
> > for (method in dfp_methods) {
> >   h_run <- diag(dfp_start_entries)
> >   x_run <- c(0, 0)
> >   grad_run <- drop(Q %*% x_run) - b
> >   gap_run <- numeric()
> >   for (iteration in seq_len(dfp_max_steps)) {
> >     error_run <- x_run - dfp_solution
> >     q_error <- drop(Q %*% error_run)
> >     gap_now <- 0.5 * sum(error_run * q_error)
> >     gap_run <- append(gap_run, gap_now)
> >     grad_square <- sum(grad_run^2)
> >     is_done <- sqrt(grad_square) < 1e-8
> >     if (is_done) break
> >     s_run <- -drop(h_run %*% grad_run)
> >     y_run <- drop(Q %*% s_run)
> >     x_run <- x_run + s_run
> >     grad_run <- grad_run + y_run
> >     sy_run <- sum(s_run * y_run)
> >     is_bfgs <- method == "BFGS"
> >     if (is_bfgs) {
> >       left_run <- diag(2) - s_run %*% t(y_run) / sy_run
> >       h_run <- left_run %*% h_run %*% t(left_run)
> >     } else {
> >       hy_run <- h_run %*% y_run
> >       h_run <- h_run - hy_run %*% t(hy_run) / sum(y_run * hy_run)
> >     }
> >     h_run <- h_run + s_run %*% t(s_run) / sy_run
> >   }
> >   dfp_steps <- seq_along(gap_run) - 1
> >   dfp_counts[[method]] <- max(dfp_steps)
> >   dfp_runs[[method]] <- tibble::tibble(step = dfp_steps, gap = gap_run)
> > }
> >
> > dfp_runs |>
> >   dplyr::bind_rows(.id = "method") |>
> >   labelled::set_variable_labels(
> >     method = "Update",
> >     step = "Step",
> >     gap = "Value above the minimum"
> >   ) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = step, y = gap, colour = method, shape = method) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point() +
> >   ggplot2::scale_y_log10() +
> >   ggplot2::scale_colour_manual(values = dfp_colours)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > # The matrix and vector of the quasi-Newton step example.
> > dfp_q = np.array([[4.0, 1.0], [1.0, 3.0]])
> > dfp_b = np.array([1.0, 2.0])
> > dfp_solution = np.linalg.solve(dfp_q, dfp_b)
> > dfp_styles = {"BFGS": ("#0072B2", "o"), "DFP": ("#D55E00", "^")}
> > fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
> > for method, (color, marker) in dfp_styles.items():
> >     h_run = np.diag([1 / 4, 1 / 100])
> >     x_run = np.zeros(2)
> >     grad_run = dfp_q @ x_run - dfp_b
> >     gaps = []
> >     for iteration in range(100):
> >         error_run = x_run - dfp_solution
> >         gap_now = 0.5 * error_run @ dfp_q @ error_run
> >         gaps.append(gap_now)
> >         grad_norm = np.linalg.norm(grad_run)
> >         if grad_norm < 1e-8:
> >             break
> >         s_run = -h_run @ grad_run
> >         y_run = dfp_q @ s_run
> >         x_run = x_run + s_run
> >         grad_run = grad_run + y_run
> >         sy_run = s_run @ y_run
> >         if method == "BFGS":
> >             left_run = np.eye(2) - np.outer(s_run, y_run) / sy_run
> >             h_run = left_run @ h_run @ left_run.T
> >         else:
> >             hy_run = h_run @ y_run
> >             h_run = h_run - np.outer(hy_run, hy_run) / (y_run @ hy_run)
> >         h_run = h_run + np.outer(s_run, s_run) / sy_run
> >     ax.semilogy(gaps, color=color, marker=marker, markersize=4,
> >                 label=method)
> > ax.set_xlabel("Step")
> > ax.set_ylabel("Value above the minimum")
> > ax.legend(title="Update")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Two falling curves on a logarithmic vertical axis, one per method, against the step number. They start together. The blue BFGS curve soon turns down steeply and ends at step 11. The vermilion DFP curve comes down gradually and ends at step 29.](optimization-quasi-newton_files/figure-html/dfp-bfgs-runs-r-1.png)](optimization-quasi-newton_files/figure-html/dfp-bfgs-runs-r-1.png "Figure 3: The difference between the function value and its minimum, at each step of two quasi-Newton runs that start from the same point and the same matrix")
> >
> > ## Python
> >
> > [![Two falling curves on a logarithmic vertical axis, one per method, against the step number. They start together. The blue BFGS curve soon turns down steeply and ends at step 11. The vermilion DFP curve comes down gradually and ends at step 29.](optimization-quasi-newton_files/figure-html/dfp-bfgs-runs-python-1.png)](optimization-quasi-newton_files/figure-html/dfp-bfgs-runs-python-1.png "Figure 3: The difference between the function value and its minimum, at each step of two quasi-Newton runs that start from the same point and the same matrix")
> >
> > Figure 3: The difference between the function value and its [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum), at each step of two [quasi-Newton](#def-quasi-newton-method) runs that start from the same [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) and the same [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix)
>
> In [Figure 3](#fig-dfp-bfgs-runs), the [BFGS](#def-bfgs-update) run needs 11 steps to bring the [Euclidean norm](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) below $10^{-8}$, and the [DFP](#def-dfp-update) run needs 29. Both updates satisfy the [secant condition](#def-secant-condition) at every step. The runs differ only in how fast each update corrects the entry that is too small. Powell [\[4\]](#ref-powell1986bad) studies this setting, a quadratic function of two variables with unit step lengths, and finds that DFP performs far worse than BFGS there. Powell gives this result as a reason why BFGS is often the more suitable method in general.

# 5 Limited-memory BFGS

> **NOTE:**
>
> **Definition 5 (Limited-memory BFGS (L-BFGS))** **Limited-memory BFGS** (**L-BFGS**) [\[2, Ch. 7\]](#ref-nocedal2006numerical) is the [quasi-Newton method](#def-quasi-newton-method) that never forms $\mathbf{H}^{(t)}$. It stores only the $m$ most recent pairs $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}^{(j)}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}^{(j)})$, with $m$ small, such as $5$ or $20$, and obtains $\mathbf{H}^{(t)} \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)})$ implicitly, through a few vector operations, as if the [BFGS update](#def-bfgs-update) for those $m$ pairs were applied to a simple starting [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix), such as a multiple of $\mathbf{I}_p$.

> **NOTE:**
>
> **Example 7 (L-BFGS applies the update without forming the matrix)**  
>
> Continue [Example 3](#exm-bfgs-step) with $m = 1$ stored pair $(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{s}}\vphantom{s}}^{(0)}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}^{(0)})$ and starting [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\mathbf{I}_2$. Below, $\mathbf{H}^+ \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(1)})$ is formed from [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) alone, starting from `H0`, then compared with the [matrix product](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-matrix-mult).
>
> ``` downlit
> g1 <- grad1
> alpha <- rho * sum(s * g1)
> q <- g1 - alpha * y
> r <- drop(H0 %*% q)
> beta <- rho * sum(y * r)
> r <- r + s * (alpha - beta)
> h1_g1 <- H1 %*% g1
> from_matrix <- drop(h1_g1)
> tibble::tibble(from_vectors = r, from_matrix = from_matrix)
> ```
>
> The two columns agree to within 5.6e-17, although the first never forms the matrix. BFGS stores a dense $p \times p$ matrix and spends about $p^2$ operations per iteration; L-BFGS stores $2m$ vectors with $p$ entries and spends about $m p$ operations per iteration, so it remains usable when $p$ is in the millions.

# Definitions on this page

- [Definition 1 (Secant condition)](#def-secant-condition)
- [Definition 2 (Quasi-Newton method)](#def-quasi-newton-method)
- [Definition 3 (BFGS update (Broyden-Fletcher-Goldfarb-Shanno))](#def-bfgs-update)
- [Definition 4 (DFP update, Davidon-Fletcher-Powell update)](#def-dfp-update)
- [Definition 5 (Limited-memory BFGS (L-BFGS))](#def-lbfgs)

Back to top

## References

\[1\]

H. Zhou, “Quasi-Newton methods.” Lecture notes for Biostat 257, Statistical Computing, University of California, Los Angeles, 2025. Accessed: Oct. 26, 2026. \[Online\]. Available: <https://ucla-biostat-257.github.io/2025spring/slides/24-quasinewton/quasinewton.html>

\[2\]

J. Nocedal and S. J. Wright, *Numerical optimization*, 2nd ed. in Springer series in operations research and financial engineering. Springer, 2006. doi: [10.1007/978-0-387-40065-5](https://doi.org/10.1007/978-0-387-40065-5).

\[3\]

R. Fletcher and M. J. D. Powell, “A rapidly convergent descent method for minimization,” *The Computer Journal*, vol. 6, no. 2, pp. 163–168, 1963, doi: [10.1093/comjnl/6.2.163](https://doi.org/10.1093/comjnl/6.2.163).

\[4\]

M. J. D. Powell, “How bad are the BFGS and DFP methods when the objective function is quadratic?” *Mathematical Programming*, vol. 34, no. 1, pp. 34–47, 1986, doi: [10.1007/BF01582161](https://doi.org/10.1007/BF01582161).
