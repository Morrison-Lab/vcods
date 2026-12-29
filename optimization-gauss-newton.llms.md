# Nonlinear Least Squares

Code

Published

Last modified: 2026-12-29 06:19:51 (PST)

> **NOTE:**
>
> Chapter 10 of Nocedal and Wright [\[1\]](#ref-nocedal2006numerical) covers the method on this page, and the definitions follow it. The proofs, examples, and figures were written for this page.

Fitting a curve to data by [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) means minimizing a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square). When the curve is not linear in its unknown numbers, the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) has no formula, and an [iterative method](optimization-newton.llms.md#def-iterative-method) is needed. Such a sum has a structure that [Newton’s method](optimization-newton.llms.md#def-newton-method) does not use: the first [derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of the residuals already give most of the [Hessian](vector-calculus-hessian.llms.md#def-hessian).

# 1 A sum of squared residuals

> **NOTE:**
>
> **Definition 1 (Nonlinear least squares objective)** Let $r_1, \ldots, r_n$ be [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from $\mathbb{R}^{p}$ to $\mathbb{R}$, called residual functions, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {\mathopen{}\left(r_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}), \ldots, r_n(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right)\mathclose{}}^{\top}$ be the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of their [values](https://morrison-lab.github.io/mcs/chapters/functions.html#def-value). The **nonlinear least squares objective** of these residual functions is half the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of their [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [\[1, Ch. 10\]](#ref-nocedal2006numerical), [\[2\]](#ref-wikipedia_non_linear_least_squares):
>
> $${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{1}{2} \sum_{i=1}^{n} \mathopen{}\left[r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right]\mathclose{}^2 \tag{1}$$

> **NOTE:**
>
> **Example 1 (Fitting a curve to an enzyme reaction)** R’s `Puromycin` data hold the [rate](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) of an enzyme reaction at several concentrations of its substrate, the substance that the enzyme acts on [\[3\]](#ref-bates1988nonlinear). We use the 12 readings from cells treated with the drug puromycin. Reading $i$ has concentration $s_i$, in parts per billion, and rate $y_i$. The Michaelis-Menten curve for such data rises toward a largest rate $x_1$, and it reaches half of that rate at the concentration $x_2$. The residual [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) are the observed rates minus the rates on the curve:
>
> $$r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = y_i- \frac{x_1 s_i}{x_2 + s_i} \tag{2}$$
>
> These functions are not linear in $x_2$. [Figure 1](#fig-enzyme-rates) shows the readings with the curve that minimizes the [objective](#def-nonlinear-least-squares) and with the curve for the guess $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= (100, 200)$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > enzyme <- datasets::Puromycin |>
> >   dplyr::filter(state == "treated") |>
> >   dplyr::mutate(ppb = 1000 * conc)
> > enzyme_start <- list(x1 = 150, x2 = 100)
> > enzyme_fit <- stats::nls(
> >   rate ~ x1 * ppb / (x2 + ppb),
> >   data = enzyme, start = enzyme_start
> > )
> > enzyme_best <- enzyme_fit |>
> >   stats::coef() |>
> >   as.list()
> > enzyme_ppb <- seq(0, 1150, by = 5)
> > enzyme_curves <- tibble::tribble(
> >   ~curve, ~x1, ~x2,
> >   "Least squares", enzyme_best[["x1"]], enzyme_best[["x2"]],
> >   "Guess", 100, 200
> > ) |>
> >   tidyr::expand_grid(ppb = enzyme_ppb) |>
> >   dplyr::mutate(rate = x1 * ppb / (x2 + ppb)) |>
> >   labelled::set_variable_labels(
> >     ppb = "Concentration (parts per billion)",
> >     rate = "Rate (counts per minute, per minute)",
> >     curve = "Curve"
> >   )
> > curve_colors <- c("Least squares" = "#0072B2", "Guess" = "#D55E00")
> > curve_lines <- c("Least squares" = "solid", "Guess" = "dashed")
> >
> > enzyme_curves |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = ppb, y = rate) +
> >   ggplot2::geom_line(ggplot2::aes(color = curve, linetype = curve)) +
> >   ggplot2::geom_point(data = enzyme) +
> >   ggplot2::scale_color_manual(values = curve_colors) +
> >   ggplot2::scale_linetype_manual(values = curve_lines) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > enzyme = r.enzyme
> > enzyme_best = r.enzyme_best
> > enzyme_ppb = np.arange(0, 1151, 5)
> > best_top, best_half = enzyme_best["x1"], enzyme_best["x2"]
> > best_rate = best_top * enzyme_ppb / (best_half + enzyme_ppb)
> > guess_rate = 100 * enzyme_ppb / (200 + enzyme_ppb)
> >
> > fig, ax = plt.subplots(layout="constrained")
> > ax.plot(enzyme_ppb, best_rate, color="#0072B2", label="Least squares")
> > ax.plot(enzyme_ppb, guess_rate, "--", color="#D55E00", label="Guess")
> > ax.plot(enzyme["ppb"], enzyme["rate"], "o", color="black")
> > ax.set_xlabel("Concentration (parts per billion)")
> > ax.set_ylabel("Rate (counts per minute, per minute)")
> > fig.legend(loc="outside lower center", ncols=2)
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Twelve points show the reaction rate rising quickly and then leveling off as the concentration grows from 20 to 1100 parts per billion. The solid blue least squares curve passes through the points and levels off a little above 200. The dashed vermilion curve of the guess lies far below every point and stays under 100.](optimization-gauss-newton_files/figure-html/enzyme-rates-r-1.png)](optimization-gauss-newton_files/figure-html/enzyme-rates-r-1.png "Figure 1: The 12 treated readings of Puromycin, with the curve that minimizes the nonlinear least squares objective and the curve for the guess (100, 200)")
> >
> > ## Python
> >
> > [![Twelve points show the reaction rate rising quickly and then leveling off as the concentration grows from 20 to 1100 parts per billion. The solid blue least squares curve passes through the points and levels off a little above 200. The dashed vermilion curve of the guess lies far below every point and stays under 100.](optimization-gauss-newton_files/figure-html/enzyme-rates-python-1.png)](optimization-gauss-newton_files/figure-html/enzyme-rates-python-1.png "Figure 1: The 12 treated readings of Puromycin, with the curve that minimizes the nonlinear least squares objective and the curve for the guess (100, 200)")
> >
> > Figure 1: The 12 treated readings of `Puromycin`, with the curve that minimizes the [nonlinear least squares objective](#def-nonlinear-least-squares) and the curve for the guess $(100, 200)$

> **NOTE:**
>
> **Theorem 1 (The gradient of a nonlinear least squares objective is the transposed Jacobian matrix times the residuals)** Let $f$ be the [nonlinear least squares objective](#def-nonlinear-least-squares) of $r_1, \ldots, r_n$, let every $r_i$ be [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^{p}$, and let $\mathbf{J}$ be the $n\times p$ [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. Then the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ satisfies
>
> $$\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {\mathbf{J}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \tag{3}$$

> **NOTE:**
>
> *Proof*. For each entry $j$ of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$,
>
> $$\begin{aligned}
> \frac{\partial}{\partial x_j} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}
> &= \frac{\partial}{\partial x_j} \frac{1}{2} \sum_{i=1}^{n} \mathopen{}\left[r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right]\mathclose{}^2
> && \text{(}\href{#def-nonlinear-least-squares}{\text{Definition~1}}\text{)}
> \\
> &= \sum_{i=1}^{n} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \, \frac{\partial}{\partial x_j} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> && \text{(chain rule, term by term)}
> \\
> &= \sum_{i=1}^{n} \mathbf{J}_{ij} \, r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> && \text{(} \mathbf{J}_{ij} = \frac{\partial}{\partial x_j} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \text{)}
> \end{aligned}
> \tag{4}$$
>
> which is entry $j$ of ${\mathbf{J}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$.

> **NOTE:**
>
> **Example 2 (The gradient for the enzyme data)** Differentiating the residual [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of [Example 1](#exm-enzyme-rates) gives [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) $i$ of the [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix):
>
> $$\frac{\partial}{\partial x_1} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = -\frac{s_i}{x_2 + s_i},
> \quad
> \frac{\partial}{\partial x_2} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \frac{x_1 s_i}{(x_2 + s_i)^2}
> \tag{5}$$
>
> At the guess $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= (100, 200)$ every residual is positive, because the dashed curve of [Figure 1](#fig-enzyme-rates) is below every reading. The first [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of $\mathbf{J}$ is negative and the second is positive, so the first entry of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) ${\mathbf{J}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is negative and the second is positive. The [objective](#def-nonlinear-least-squares) therefore decreases when $x_1$ grows, and it also decreases when $x_2$ shrinks. Both changes raise the curve toward the readings.

> **NOTE:**
>
> **Theorem 2 (The Hessian of a nonlinear least squares objective is a Gram matrix plus a term weighted by the residuals)** Let $f$ be the [nonlinear least squares objective](#def-nonlinear-least-squares) of $r_1, \ldots, r_n$, let every $r_i$ have [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) [second partial derivatives](vector-calculus-hessian.llms.md#def-second-partial-derivative) near $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^{p}$, and let $\mathbf{J}$ be the [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. Then the [Hessian](vector-calculus-hessian.llms.md#def-hessian) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is the [Gram matrix](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-gram-matrix) of the [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of $\mathbf{J}$ plus the [weighted sum](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-sum) of the Hessians of the residual [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function):
>
> $${\mathbf{H}_{f}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = {\mathbf{J}}^{\top} \mathbf{J} + \sum_{i=1}^{n} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \, {\mathbf{H}_{r_i}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}
> \tag{6}$$

> **NOTE:**
>
> *Proof*. Entry $(j, k)$ of the [Hessian](vector-calculus-hessian.llms.md#def-hessian) is
>
> $$\begin{aligned}
> \frac{\partial}{\partial x_k} \frac{\partial}{\partial x_j} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}
> &= \frac{\partial}{\partial x_k} \sum_{i=1}^{n} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \, \frac{\partial}{\partial x_j} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> && \text{(}\href{#thm-nls-gradient}{\text{Theorem~1}}\text{)}
> \\
> &= \sum_{i=1}^{n} \frac{\partial}{\partial x_k} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \, \frac{\partial}{\partial x_j} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + \sum_{i=1}^{n} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \, \frac{\partial}{\partial x_k} \frac{\partial}{\partial x_j} r_i(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> && \text{(product rule)}
> \end{aligned}
> \tag{7}$$
>
> The first [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is entry $(j, k)$ of ${\mathbf{J}}^{\top} \mathbf{J}$, and the second is entry $(j, k)$ of the sum in [Equation 6](#eq-nls-hessian).

> **NOTE:**
>
> **Example 3 (The two parts of the Hessian for the enzyme data)** [Table 1](#tbl-nls-hessian) splits each entry of the [Hessian](vector-calculus-hessian.llms.md#def-hessian) for [Example 1](#exm-enzyme-rates) into the two parts of [Theorem 2](#thm-nls-hessian). At the guess $(100, 200)$ the residuals are large, and the second part makes entry $(2, 2)$ of the Hessian negative. The Hessian is therefore not [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) there, and the [Newton step](optimization-newton.llms.md#def-newton-step) need not be a [descent direction](optimization-gradient-descent.llms.md#def-descent-direction). At the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) the residuals are small and have both signs, and the first part is close to the whole Hessian.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # `enzyme` and `enzyme_best` are made in _fig-enzyme-rates.qmd
> > hessian_points <- tibble::tribble(
> >   ~point, ~x1, ~x2,
> >   "Guess", 100, 200,
> >   "Minimizer", enzyme_best[["x1"]], enzyme_best[["x2"]]
> > )
> > part_columns <- c("part", "entry")
> > hessian_points |>
> >   tidyr::expand_grid(enzyme) |>
> >   dplyr::mutate(
> >     residual = rate - x1 * ppb / (x2 + ppb),
> >     d1 = -ppb / (x2 + ppb),
> >     d2 = x1 * ppb / (x2 + ppb)^2,
> >     d12 = ppb / (x2 + ppb)^2,
> >     d22 = -2 * x1 * ppb / (x2 + ppb)^3
> >   ) |>
> >   dplyr::summarize(
> >     .by = point,
> >     gram_11 = sum(d1^2),
> >     gram_12 = sum(d1 * d2),
> >     gram_22 = sum(d2^2),
> >     rest_11 = 0,
> >     rest_12 = sum(residual * d12),
> >     rest_22 = sum(residual * d22)
> >   ) |>
> >   tidyr::pivot_longer(
> >     cols = !point,
> >     names_to = part_columns,
> >     names_sep = "_"
> >   ) |>
> >   tidyr::pivot_wider(names_from = part, values_from = value) |>
> >   dplyr::mutate(
> >     entry = dplyr::recode_values(
> >       entry,
> >       "11" ~ "(1, 1)",
> >       "12" ~ "(1, 2)",
> >       "22" ~ "(2, 2)"
> >     ),
> >     whole = gram + rest
> >   ) |>
> >   dplyr::rename(
> >     "Point" = point,
> >     "Entry" = entry,
> >     "Gram matrix" = gram,
> >     "Residual part" = rest,
> >     "Hessian" = whole
> >   ) |>
> >   knitr::kable(format = "pipe", digits = 3)
> > ```
> >
> > | Point     | Entry  | Gram matrix | Residual part | Hessian |
> > |:----------|:-------|------------:|--------------:|--------:|
> > | Guess     | (1, 1) |       3.441 |         0.000 |   3.441 |
> > | Guess     | (1, 2) |      -0.513 |         1.051 |   0.538 |
> > | Guess     | (2, 2) |       0.104 |        -0.497 |  -0.393 |
> > | Minimizer | (1, 1) |       5.974 |         0.000 |   5.974 |
> > | Minimizer | (1, 2) |      -3.834 |         0.000 |  -3.834 |
> > | Minimizer | (2, 2) |       4.204 |        -0.168 |   4.036 |
> >
> > Table 1: The two parts of the [Hessian](vector-calculus-hessian.llms.md#def-hessian) of the [objective function](#def-nonlinear-least-squares) in [Example 1](#exm-enzyme-rates). Entry $(2, 1)$ equals entry $(1, 2)$.

# 2 The Gauss-Newton method

> **NOTE:**
>
> **Definition 2 (Gauss-Newton step)** Let a [nonlinear least squares objective](#def-nonlinear-least-squares) have the residuals $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}$, and let the [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) $\mathbf{J}$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ have [full column rank](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-full-column-rank). The **Gauss-Newton step** at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is the [Newton step](optimization-newton.llms.md#def-newton-step) with ${\mathbf{J}}^{\top} \mathbf{J}$ in place of the [Hessian](vector-calculus-hessian.llms.md#def-hessian) [\[1, Sec. 10.3\]](#ref-nocedal2006numerical), [\[4\]](#ref-wikipedia_gauss_newton_algorithm):
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\stackrel{\text{def}}{=}-{\mathopen{}\left({\mathbf{J}}^{\top} \mathbf{J}\right)\mathclose{}}^{-1} {\mathbf{J}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \tag{8}$$

> **NOTE:**
>
> **Example 4 (Gauss-Newton steps reach the minimizer from one start and not from another)** [Table 2](#tbl-gauss-newton-run) takes five [Gauss-Newton steps](#def-gauss-newton-step) for the enzyme data of [Example 1](#exm-enzyme-rates) from each of two starts. From $(150, 100)$ the steps approach the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer). From $(100, 200)$ the first step makes $x_2$ negative, which is not a concentration, and after five steps both entries are far from those of the minimizer. [Figure 2](#fig-gauss-newton-run) shows the [objective](#def-nonlinear-least-squares) after each step.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # `enzyme` is made in _fig-enzyme-rates.qmd
> > gauss_newton <- tibble::tribble(
> >   ~start, ~iteration, ~x1, ~x2,
> >   "(150, 100)", 0, 150, 100,
> >   "(100, 200)", 0, 100, 200
> > )
> >
> > for (step in 1:5) {
> >   next_points <- gauss_newton |>
> >     dplyr::filter(iteration == step - 1) |>
> >     tidyr::expand_grid(enzyme) |>
> >     dplyr::mutate(
> >       residual = rate - x1 * ppb / (x2 + ppb),
> >       d1 = -ppb / (x2 + ppb),
> >       d2 = x1 * ppb / (x2 + ppb)^2
> >     ) |>
> >     dplyr::summarize(
> >       .by = c(start, x1, x2),
> >       a11 = sum(d1^2),
> >       a12 = sum(d1 * d2),
> >       a22 = sum(d2^2),
> >       g1 = sum(d1 * residual),
> >       g2 = sum(d2 * residual)
> >     ) |>
> >     dplyr::mutate(
> >       iteration = step,
> >       determinant = a11 * a22 - a12^2,
> >       x1 = x1 - (a22 * g1 - a12 * g2) / determinant,
> >       x2 = x2 - (a11 * g2 - a12 * g1) / determinant
> >     ) |>
> >     dplyr::select("start", "iteration", "x1", "x2")
> >   gauss_newton <- dplyr::bind_rows(gauss_newton, next_points)
> > }
> >
> > gauss_newton <- gauss_newton |>
> >   tidyr::expand_grid(enzyme) |>
> >   dplyr::summarize(
> >     .by = c(start, iteration, x1, x2),
> >     value = sum((rate - x1 * ppb / (x2 + ppb))^2) / 2
> >   )
> >
> > thousands <- list(big.mark = ",")
> > gauss_newton |>
> >   dplyr::arrange(dplyr::desc(start), iteration) |>
> >   dplyr::rename(
> >     "Start" = start,
> >     "Step" = iteration,
> >     "Largest rate" = x1,
> >     "Half-rate concentration" = x2,
> >     "Objective" = value
> >   ) |>
> >   knitr::kable(format = "pipe", digits = 1, format.args = thousands)
> > ```
> >
> > | Start      | Step | Largest rate | Half-rate concentration | Objective |
> > |:-----------|-----:|-------------:|------------------------:|----------:|
> > | (150, 100) |    0 |        150.0 |                   100.0 |  18,345.4 |
> > | (150, 100) |    1 |        212.0 |                    39.0 |   2,412.6 |
> > | (150, 100) |    2 |        208.8 |                    55.8 |     667.8 |
> > | (150, 100) |    3 |        212.0 |                    62.8 |     599.1 |
> > | (150, 100) |    4 |        212.6 |                    64.0 |     597.7 |
> > | (150, 100) |    5 |        212.7 |                    64.1 |     597.7 |
> > | (100, 200) |    0 |        100.0 |                   200.0 |  58,175.9 |
> > | (100, 200) |    1 |        192.2 |                  -357.1 | 405,946.0 |
> > | (100, 200) |    2 |         16.1 |                  -434.0 | 110,169.4 |
> > | (100, 200) |    3 |         -7.5 |                  -897.9 | 148,138.7 |
> > | (100, 200) |    4 |        -71.8 |                 2,028.0 | 156,685.7 |
> > | (100, 200) |    5 |     -2,139.7 |               118,632.2 | 150,170.5 |
> >
> > Table 2: Five [Gauss-Newton steps](#def-gauss-newton-step) from each of two starts, for the data of [Example 1](#exm-enzyme-rates)
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > start_colors <- c("(150, 100)" = "#0072B2", "(100, 200)" = "#D55E00")
> > start_lines <- c("(150, 100)" = "solid", "(100, 200)" = "dashed")
> > start_aes <- ggplot2::aes(color = start, linetype = start)
> > comma_labels <- scales::label_comma()
> > # `gauss_newton` is made in _tbl-gauss-newton-run.qmd
> > gauss_newton |>
> >   labelled::set_variable_labels(
> >     iteration = "Step",
> >     value = "Objective",
> >     start = "Start"
> >   ) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = iteration, y = value) +
> >   ggplot2::geom_line(start_aes) +
> >   ggplot2::geom_point(ggplot2::aes(color = start)) +
> >   ggplot2::scale_y_log10(labels = comma_labels) +
> >   ggplot2::scale_color_manual(values = start_colors) +
> >   ggplot2::scale_linetype_manual(values = start_lines) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > run_indexed = r.gauss_newton.set_index("start")
> > good_run = run_indexed.loc["(150, 100)"]
> > bad_run = run_indexed.loc["(100, 200)"]
> > fig, ax = plt.subplots(layout="constrained")
> > ax.semilogy(good_run["iteration"], good_run["value"], "o-",
> >             color="#0072B2", label="(150, 100)")
> > ax.semilogy(bad_run["iteration"], bad_run["value"], "o--",
> >             color="#D55E00", label="(100, 200)")
> > ax.set_xlabel("Step")
> > ax.set_ylabel("Objective")
> > fig.legend(title="Start", loc="outside lower center", ncols=2)
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Objective, on a logarithmic scale, against the step number from 0 to 5. The solid blue line for the start (150, 100) falls quickly and is level from step 3 on, near 600. The dashed vermilion line for the start (100, 200) jumps up on the first step and stays above 100,000.](optimization-gauss-newton_files/figure-html/gauss-newton-run-r-1.png)](optimization-gauss-newton_files/figure-html/gauss-newton-run-r-1.png "Figure 2: The objective after each Gauss-Newton step from two starts")
> >
> > ## Python
> >
> > [![Objective, on a logarithmic scale, against the step number from 0 to 5. The solid blue line for the start (150, 100) falls quickly and is level from step 3 on, near 600. The dashed vermilion line for the start (100, 200) jumps up on the first step and stays above 100,000.](optimization-gauss-newton_files/figure-html/gauss-newton-run-python-1.png)](optimization-gauss-newton_files/figure-html/gauss-newton-run-python-1.png "Figure 2: The objective after each Gauss-Newton step from two starts")
> >
> > Figure 2: The [objective](#def-nonlinear-least-squares) after each [Gauss-Newton step](#def-gauss-newton-step) from two starts

> **NOTE:**
>
> **Theorem 3 (The Gauss-Newton step solves the least squares problem with linearized residuals)** Let $\mathbf{J}$ be the [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, with [full column rank](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-full-column-rank). Then the [Gauss-Newton step](#def-gauss-newton-step) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is the only [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of half the squared [norm](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) of the linearized residuals $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + \mathbf{J} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}$:
>
> $$\arg \min_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} \in \mathbb{R}^{p}} \frac{1}{2} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + \mathbf{J} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}\right\rVert\mathclose{}}^2 = \mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}\right\}\mathclose{}
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}= {\mathbf{J}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$. The [objective](#def-nonlinear-least-squares) is $\frac{1}{2} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}}^2$, and for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}$,
>
> $$\begin{aligned}
> \frac{1}{2} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + \mathbf{J} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}\right\rVert\mathclose{}}^2
> &= \frac{1}{2} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}}^2 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \cdot \mathbf{J} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} + \frac{1}{2} {\mathopen{}\left\lVert\mathbf{J} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}\right\rVert\mathclose{}}^2
> && \text{(expand the square)}
> \\
> &= \frac{1}{2} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{}}^2 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} + \frac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathopen{}\left({\mathbf{J}}^{\top} \mathbf{J}\right)\mathclose{} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(move } \mathbf{J} \text{ to the other factor)}
> \end{aligned}
> \tag{10}$$
>
> The first [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}$. The [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) ${\mathbf{J}}^{\top} \mathbf{J}$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-pd-gram), because the [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of $\mathbf{J}$ are [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent). The other two terms are the quadratic of [Theorem 3 in Newton’s Method](optimization-newton.llms.md#thm-newton-quadratic) with ${\mathbf{J}}^{\top} \mathbf{J}$ and $-\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ in place of $\mathbf{S}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$. Its only [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) is $-{\mathopen{}\left({\mathbf{J}}^{\top} \mathbf{J}\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$.

> **NOTE:**
>
> **Example 5 (The linearized residuals predict one first step well and the other badly)** [Table 3](#tbl-gauss-newton-linearized) compares, for the first step from each start of [Example 4](#exm-gauss-newton-run), the [objective](#def-nonlinear-least-squares) that the linearized residuals predict with the objective that the step reaches. From $(150, 100)$ the step reaches a much smaller value than the start, though not as small as predicted. From $(100, 200)$ the prediction is nearly as small, but the step reaches a value larger than the start’s. The linearized residuals are accurate only near the start, and that step is long. [Figure 3](#fig-gauss-newton-linearized) shows both objectives along the step from $(150, 100)$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > point_columns <- c("x1", "x2", "value")
> > # `gauss_newton` and `thousands` are made in _tbl-gauss-newton-run.qmd,
> > # and `enzyme` in _fig-enzyme-rates.qmd
> > first_steps <- gauss_newton |>
> >   dplyr::filter(iteration <= 1) |>
> >   tidyr::pivot_wider(
> >     names_from = iteration,
> >     values_from = dplyr::all_of(point_columns)
> >   )
> > first_steps |>
> >   tidyr::expand_grid(enzyme) |>
> >   dplyr::mutate(
> >     residual = rate - x1_0 * ppb / (x2_0 + ppb),
> >     d1 = -ppb / (x2_0 + ppb),
> >     d2 = x1_0 * ppb / (x2_0 + ppb)^2,
> >     predicted = residual + d1 * (x1_1 - x1_0) + d2 * (x2_1 - x2_0)
> >   ) |>
> >   dplyr::summarize(
> >     .by = c(start, value_0, value_1),
> >     predicted = sum(predicted^2) / 2
> >   ) |>
> >   dplyr::select(
> >     "Start" = start,
> >     "Objective at the start" = value_0,
> >     "Predicted after the step" = predicted,
> >     "Reached by the step" = value_1
> >   ) |>
> >   knitr::kable(format = "pipe", digits = 0, format.args = thousands)
> > ```
> >
> > | Start | Objective at the start | Predicted after the step | Reached by the step |
> > |:---|---:|---:|---:|
> > | (150, 100) | 18,345 | 661 | 2,413 |
> > | (100, 200) | 58,176 | 1,094 | 405,946 |
> >
> > Table 3: The [objective](#def-nonlinear-least-squares) before and after the first [Gauss-Newton step](#def-gauss-newton-step), with the value predicted from the linearized residuals
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # `enzyme` is made in _fig-enzyme-rates.qmd,
> > # and `first_steps` in _tbl-gauss-newton-linearized.qmd
> > step_fractions <- seq(0, 1, by = 0.01)
> > good_step <- first_steps |>
> >   dplyr::filter(start == "(150, 100)")
> > linearized_curves <- good_step |>
> >   dplyr::select("x1_0", "x2_0", "x1_1", "x2_1") |>
> >   tidyr::expand_grid(fraction = step_fractions) |>
> >   tidyr::expand_grid(enzyme) |>
> >   dplyr::mutate(
> >     change1 = fraction * (x1_1 - x1_0),
> >     change2 = fraction * (x2_1 - x2_0),
> >     residual = rate - x1_0 * ppb / (x2_0 + ppb),
> >     d1 = -ppb / (x2_0 + ppb),
> >     d2 = x1_0 * ppb / (x2_0 + ppb)^2,
> >     predicted = residual + d1 * change1 + d2 * change2,
> >     reached = rate - (x1_0 + change1) * ppb / (x2_0 + change2 + ppb)
> >   ) |>
> >   dplyr::summarize(
> >     .by = fraction,
> >     Predicted = sum(predicted^2) / 2000,
> >     True = sum(reached^2) / 2000
> >   )
> > linearized_colors <- c("True" = "#0072B2", "Predicted" = "#D55E00")
> > linearized_lines <- c("True" = "solid", "Predicted" = "dashed")
> >
> > linearized_curves |>
> >   tidyr::pivot_longer(cols = !fraction) |>
> >   labelled::set_variable_labels(
> >     fraction = "Fraction of the Gauss-Newton step",
> >     value = "Objective (thousands)",
> >     name = "Objective"
> >   ) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = fraction, y = value, color = name, linetype = name) +
> >   ggplot2::geom_line() +
> >   ggplot2::scale_color_manual(values = linearized_colors) +
> >   ggplot2::scale_linetype_manual(values = linearized_lines) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > linearized_curves = r.linearized_curves
> > fig, ax = plt.subplots(layout="constrained")
> > ax.plot(linearized_curves["fraction"], linearized_curves["Predicted"],
> >         "--", color="#D55E00", label="Predicted")
> > ax.plot(linearized_curves["fraction"], linearized_curves["True"],
> >         color="#0072B2", label="True")
> > ax.set_xlabel("Fraction of the Gauss-Newton step")
> > ax.set_ylabel("Objective (thousands)")
> > fig.legend(loc="outside lower center", ncols=2)
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Two curves of the objective, in thousands, against the fraction of the Gauss-Newton step from (150, 100), from 0 to 1. Both start near 18 and leave with the same slope. The dashed vermilion predicted curve falls all the way to about 0.6. The solid blue true curve falls almost as far and then turns up, ending near 2.4.](optimization-gauss-newton_files/figure-html/gauss-newton-linearized-r-1.png)](optimization-gauss-newton_files/figure-html/gauss-newton-linearized-r-1.png "Figure 3: The objective along the first Gauss-Newton step from (150, 100), with the prediction from the linearized residuals")
> >
> > ## Python
> >
> > [![Two curves of the objective, in thousands, against the fraction of the Gauss-Newton step from (150, 100), from 0 to 1. Both start near 18 and leave with the same slope. The dashed vermilion predicted curve falls all the way to about 0.6. The solid blue true curve falls almost as far and then turns up, ending near 2.4.](optimization-gauss-newton_files/figure-html/gauss-newton-linearized-python-1.png)](optimization-gauss-newton_files/figure-html/gauss-newton-linearized-python-1.png "Figure 3: The objective along the first Gauss-Newton step from (150, 100), with the prediction from the linearized residuals")
> >
> > Figure 3: The [objective](#def-nonlinear-least-squares) along the first [Gauss-Newton step](#def-gauss-newton-step) from $(150, 100)$, with the prediction from the linearized residuals

> **NOTE:**
>
> **Theorem 4 (The Gauss-Newton step is a descent direction)** Let the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ of the [nonlinear least squares objective](#def-nonlinear-least-squares) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ be nonzero, and let the [Jacobian matrix](vector-calculus-derivative-rules.llms.md#def-jacobian-matrix) $\mathbf{J}$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ have [full column rank](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-full-column-rank). Then the [Gauss-Newton step](#def-gauss-newton-step) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is a [descent direction](optimization-gradient-descent.llms.md#def-descent-direction):
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}} < 0 \tag{11}$$

> **NOTE:**
>
> *Proof*. The [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) ${\mathbf{J}}^{\top} \mathbf{J}$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-pd-gram), and so is its [inverse](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#thm-pd-inverse). Therefore
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\delta}}\vphantom{\delta}}
> &= -{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} {\mathopen{}\left({\mathbf{J}}^{\top} \mathbf{J}\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}= {\mathbf{J}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \text{, }\href{#thm-nls-gradient}{\text{Theorem~1}}\text{)}
> \\
> &< 0
> && \text{(the inverse is positive definite and } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\neq \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\text{)}
> \end{aligned}
> \tag{12}$$

> **NOTE:**
>
> **Example 6 (A shorter Gauss-Newton step decreases the objective)** The first [Gauss-Newton step](#def-gauss-newton-step) from $(100, 200)$ in [Example 4](#exm-gauss-newton-run) increases the [objective](#def-nonlinear-least-squares), although [Theorem 4](#thm-gauss-newton-descent) says that it is a [descent direction](optimization-gradient-descent.llms.md#def-descent-direction). The step goes the right way but too far. [Figure 4](#fig-gauss-newton-length) shows the objective along the step. The objective falls at first, and it rises steeply after about a third of the step. A [backtracking line search](optimization-step-length.llms.md#def-backtracking-line-search) along the step would find a length that decreases the objective.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # `enzyme` is made in _fig-enzyme-rates.qmd,
> > # and `first_steps` in _tbl-gauss-newton-linearized.qmd
> > length_fractions <- seq(0, 0.38, by = 0.002)
> > long_step <- first_steps |>
> >   dplyr::filter(start == "(100, 200)")
> > length_curve <- long_step |>
> >   dplyr::select("x1_0", "x2_0", "x1_1", "x2_1") |>
> >   tidyr::expand_grid(fraction = length_fractions) |>
> >   dplyr::mutate(
> >     x1 = x1_0 + fraction * (x1_1 - x1_0),
> >     x2 = x2_0 + fraction * (x2_1 - x2_0)
> >   ) |>
> >   tidyr::expand_grid(enzyme) |>
> >   dplyr::summarize(
> >     .by = fraction,
> >     value = sum((rate - x1 * ppb / (x2 + ppb))^2) / 2000
> >   ) |>
> >   labelled::set_variable_labels(
> >     fraction = "Fraction of the Gauss-Newton step",
> >     value = "Objective (thousands)"
> >   )
> >
> > length_curve |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = fraction, y = value) +
> >   ggplot2::geom_line(color = "#0072B2")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > enzyme_ppb = r.enzyme["ppb"].to_numpy()
> > enzyme_rate = r.enzyme["rate"].to_numpy()
> > long_step = r.long_step.iloc[0]
> > length_fractions = np.arange(0, 0.381, 0.002)[:, np.newaxis]
> > top_change = long_step["x1_1"] - 100
> > half_change = long_step["x2_1"] - 200
> > length_top = 100 + length_fractions * top_change
> > length_half = 200 + length_fractions * half_change
> > length_fit = length_top * enzyme_ppb / (length_half + enzyme_ppb)
> > length_squares = (enzyme_rate - length_fit) ** 2
> > length_value = length_squares.sum(axis=1) / 2000
> >
> > fig, ax = plt.subplots(layout="constrained")
> > ax.plot(length_fractions, length_value, color="#0072B2")
> > ax.set_xlabel("Fraction of the Gauss-Newton step")
> > ax.set_ylabel("Objective (thousands)")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Curve of the objective, in thousands, against the fraction of the Gauss-Newton step taken, from 0 to 0.38. The curve starts near 58 at fraction 0, falls to its lowest value a little after one quarter, and then rises steeply above its starting height.](optimization-gauss-newton_files/figure-html/gauss-newton-length-r-3.png)](optimization-gauss-newton_files/figure-html/gauss-newton-length-r-3.png "Figure 4: The objective of Example 1 along the first Gauss-Newton step from (100, 200). We stop at 0.38 of the step because the steep rise beyond it would hide the dip. ")
> >
> > ## Python
> >
> > [![Curve of the objective, in thousands, against the fraction of the Gauss-Newton step taken, from 0 to 0.38. The curve starts near 58 at fraction 0, falls to its lowest value a little after one quarter, and then rises steeply above its starting height.](optimization-gauss-newton_files/figure-html/gauss-newton-length-python-1.png)](optimization-gauss-newton_files/figure-html/gauss-newton-length-python-1.png "Figure 4: The objective of Example 1 along the first Gauss-Newton step from (100, 200). We stop at 0.38 of the step because the steep rise beyond it would hide the dip. ")
> >
> > Figure 4: The [objective](#def-nonlinear-least-squares) of [Example 1](#exm-enzyme-rates) along the first [Gauss-Newton step](#def-gauss-newton-step) from $(100, 200)$. We stop at 0.38 of the step because the steep rise beyond it would hide the dip.

# 3 Further reading

- Nocedal and Wright [\[1\]](#ref-nocedal2006numerical), Chapter 10, covers the method, including when it [converges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) and what to do when the residuals at the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) are large.
- Bates and Watts [\[3\]](#ref-bates1988nonlinear) is a book on nonlinear regression. R’s [help page for the `Puromycin` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/Puromycin.html) gives it as a source.
- R’s [`nls()`](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/nls.html) function takes [Gauss-Newton steps](#def-gauss-newton-step) by default, and it halves a step that would increase the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square).
- [Quasi-Newton methods](optimization-quasi-newton.llms.md) also avoid [second derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative), for [objectives](optimization-constrained.llms.md#def-objective-function) that are not sums of squares.

# Definitions on this page

- [Definition 1 (Nonlinear least squares objective)](#def-nonlinear-least-squares)
- [Definition 2 (Gauss-Newton step)](#def-gauss-newton-step)

Back to top

## References

\[1\]

J. Nocedal and S. J. Wright, *Numerical optimization*, 2nd ed. in Springer series in operations research and financial engineering. Springer, 2006. doi: [10.1007/978-0-387-40065-5](https://doi.org/10.1007/978-0-387-40065-5).

\[2\]

Wikipedia contributors, “Non-linear least squares — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Non-linear_least_squares>

\[3\]

D. M. Bates and D. G. Watts, *Nonlinear regression analysis and its applications*. in Wiley series in probability and statistics. Wiley, 1988. doi: [10.1002/9780470316757](https://doi.org/10.1002/9780470316757).

\[4\]

Wikipedia contributors, “Gauss–newton algorithm — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Gauss%E2%80%93Newton_algorithm>
