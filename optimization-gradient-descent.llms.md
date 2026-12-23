# Gradient Descent

Code

Published

Last modified: 2026-12-23 13:32:21 (PST)

# 1 Defining gradient descent

> **NOTE:**
>
> **Definition 1 (Gradient descent)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first partial derivatives, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$ be a starting point, and let $s^{(0)}, s^{(1)}, \ldots$ be positive **step lengths**. **Gradient descent** [\[1\]](#ref-wikipedia_gradient_descent) computes, for $t = 0, 1, 2, \ldots$,
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t+1)} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)} - s^{(t)}\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)}).$$

> **NOTE:**
>
> **Example 1 (Fixed steps on a parabola)** For $f(x) = x^2$, $f'(x) = 2x$, so gradient descent with fixed step length $s$ is
>
> $$\begin{aligned}
> x^{(t+1)} &= x^{(t)} - 2 s\,x^{(t)} \\
> &= (1 - 2s)\,x^{(t)},
> \end{aligned}$$
>
> and $x^{(t)} = (1 - 2s)^t x^{(0)}$.
>
> - With $s = 0.25$, $x^{(t)} = 0.5^t x^{(0)}$, which tends to the minimizer $0$.
> - With $s = 0.5$, the first step lands on $0$, since $1 - 2s = 0$.
> - With $s = 1.5$, $x^{(t)} = (-2)^t x^{(0)}$, which moves away from $0$ for any $x^{(0)} \ne 0$: too long a step can make gradient descent fail.

> **NOTE:**
>
> *Remark 1* (Gradient descent as Newton’s method with a simpler Hessian). Gradient descent ([Definition 1](#def-gradient-descent)) is Newton’s method ([Definition 5 in Newton’s Method](optimization-newton.llms.md#def-newton-method)) with the Hessian replaced by $\tfrac{1}{s^{(t)}} \mathbf{I}_p$, so it needs no second derivatives.

> **NOTE:**
>
> **Definition 2 (Gradient ascent)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$ be a starting point, and let $s^{(0)}, s^{(1)}, \ldots$ be positive [step lengths](#def-gradient-descent). **Gradient ascent** [\[1\]](#ref-wikipedia_gradient_descent) repeats, for $t = 0, 1, 2, \ldots$, the update
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t+1)} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)} + s^{(t)}\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)}).$$

> **NOTE:**
>
> **Example 2 (Gradient ascent is gradient descent on the negative function)** Gradient ascent on $f$ takes the same steps as [gradient descent](#def-gradient-descent) on $-f$, since $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} (-f) = -\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f$. In one variable, for $f(x) = -x^2$ the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $f'(x) = -2x$, so gradient ascent with fixed [step length](#def-gradient-descent) $s$ is $x^{(t+1)} = (1 - 2s)\,x^{(t)}$, the iteration of [Example 1](#exm-gradient-descent), which tends to the maximizer $0$ when $0 < s < 1$.

> **NOTE:**
>
> **Definition 3 (Line search)** In gradient descent ([Definition 1](#def-gradient-descent)), a **line search** [\[2\]](#ref-wikipedia_line_search) is a rule that chooses the step length $s^{(t)}$ by examining the values of $f$ along the line $\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)} - s\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)}) : s > 0\right\}\mathclose{}$.

> **NOTE:**
>
> **Definition 4 (Exact line search)** **Exact line search** is the line search ([Definition 3](#def-line-search)) that chooses $s^{(t)}$ to minimize $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)} - s\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)}))$ over $s > 0$.

> **NOTE:**
>
> **Example 3 (Exact line search on a parabola)** For $f(x) = x^2$ and $x^{(t)} = 2$, the derivative is $f'(2) = 4$, so the line is $\mathopen{}\left\{2 - 4s : s > 0\right\}\mathclose{}$ and the values along it are
>
> $$\begin{aligned}
> \phi(s)
> &= f(2 - 4s)
> && \text{(the value at step length } s \text{)}
> \\&= (2 - 4s)^2
> && (f(x) = x^2)
> \end{aligned}$$
>
> $\phi(s) \ge 0$ for every $s$, and
>
> $$\begin{aligned}
> \phi(0.5) &= (2 - 2)^2 \\
> &= 0,
> \end{aligned}$$
>
> so exact line search chooses $s^{(t)} = 0.5$, which lands on the minimizer $x^{(t+1)} = 0$ in one step.

> **NOTE:**
>
> **Definition 5 (Descent direction)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have a gradient $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \stackrel{\text{def}}{=}\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. A [direction](vector-calculus-gradients.llms.md#def-direction) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}$ is a **descent direction** for $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ if $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} < 0$. When $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{p \times 1}$, $-\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ is a descent direction, since $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot (-\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}) = -\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2 < 0$.

> **NOTE:**
>
> **Example 4 (Descent directions for** $x_1^2 + x_2^2$ at ${(1, 0)}^{\top}$) Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + x_2^2$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 0)}^{\top}$, so
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} &= {(2 x_1,\ 2 x_2)}^{\top} \\
> &= {(2, 0)}^{\top}.
> \end{aligned}$$
>
> - $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} = {(-1, 1)}^{\top}$ is a descent direction:
>
>   $$\begin{aligned}
>   \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} &= -2 + 0 \\
>   &= -2 \\
>   &< 0.
>   \end{aligned}$$
>
> - $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} = {(0, 1)}^{\top}$ is not: $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} = 0$.
>
> - $-\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} = {(-2, 0)}^{\top}$ is: $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot (-\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}) = -4 < 0$.

> **NOTE:**
>
> **Theorem 1 (A short enough step downhill decreases the function)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first partial derivatives that are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^p$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$ be a point with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \stackrel{\text{def}}{=}\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{p \times 1}$. Then there is an $\bar{s} > 0$ with $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}) < f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ for every $s \in (0, \bar{s})$: a short enough step in the descent direction $-\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ ([Definition 5](#def-descent-direction)) decreases $f$.

> **NOTE:**
>
> *Proof*. Let $h(s) \stackrel{\text{def}}{=}f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}})$. The [inner function](https://morrison-lab.github.io/mcs/functions.html#def-inner-function) $s \mapsto \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}$ has [derivative](vector-calculus-derivative-rules.llms.md#def-vector-valued-derivative) $-{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top}$, so by the [vector chain rule](vector-calculus-derivative-rules.llms.md#thm-chain-vec)
>
> $$\begin{aligned}
> h'(s)
> &= -{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top}\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}),
> && \text{(chain rule)}
> \\
> h'(0)
> &= -{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top}\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> && \text{(set } s = 0 \text{)}
> \\
> &= -\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}
> && \text{(definition of } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \text{)}
> \\
> &= -\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2
> && \text{(squared length)}
> \\
> &< 0.
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{p \times 1} \text{)}
> \end{aligned}$$
>
> Since $h'(0) = \lim_{s \to 0} (h(s) - h(0)) / s$ is negative, taking $\varepsilon= \mathopen{}\left|h'(0)\right|\mathclose{}$ in the definition of the limit gives an $\bar{s} > 0$ such that $(h(s) - h(0)) / s < h'(0) + \mathopen{}\left|h'(0)\right|\mathclose{} = 0$ for $0 < s < \bar{s}$. Multiplying by $s > 0$, $h(s) < h(0)$, that is, $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}) < f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$.

> **NOTE:**
>
> **Example 5 (How short is short enough)** In [Example 1](#exm-gradient-descent), $f(x) = x^2$ at $x \ne 0$ has $g = 2x$, and $f(x - 2 s x) = (1 - 2s)^2 x^2 < x^2$ exactly when $\mathopen{}\left|1 - 2s\right|\mathclose{} < 1$, that is, when $0 < s < 1$. So [Theorem 1](#thm-descent-direction) holds with $\bar{s} = 1$, and the step $s = 1.5$ of that example was too long.
>
> [Figure 1](#fig-descent-direction) plots the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $f(x - 2 s x) / f(x)$ against $s$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > dd_s_dd <- seq(0, 1.6, length.out = 201)
> > dd_ratio_dd <- (1 - 2 * dd_s_dd)^2
> > dd_curve_dd <- tibble::tibble(s = dd_s_dd, ratio = dd_ratio_dd)
> > dd_long_dd <- tibble::tibble(s = 1.5, ratio = 4)
> > dd_aes_dd <- ggplot2::aes(s, ratio)
> > dd_dash_dd <- "dashed"
> > dd_curve_dd |>
> >   ggplot2::ggplot() +
> >   dd_aes_dd +
> >   ggplot2::geom_hline(
> >     yintercept = 1, linetype = dd_dash_dd, colour = "grey50"
> >   ) +
> >   ggplot2::geom_line(colour = "#0072B2") +
> >   ggplot2::geom_point(data = dd_long_dd, colour = "#D55E00", size = 3) +
> >   ggplot2::labs(x = "step length s", y = "f(x - 2sx) / f(x)")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > dd_s_py = np.linspace(0, 1.6, 201)
> > dd_ratio_py = (1 - 2 * dd_s_py)**2
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > ax.plot(dd_s_py, dd_ratio_py, color="#0072B2")
> > ax.axhline(1, linestyle="--", color="grey")
> > ax.plot([1.5], [4], "o", color="#D55E00")
> > ax.set_xlabel("step length s")
> > ax.set_ylabel("f(x - 2sx) / f(x)")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Plot of the ratio (1 - 2 s) squared against the step length s from 0 to 1.6, a blue parabola that falls from 1 at s equal to 0 to 0 at s equal to 0.5 and rises back to 1 at s equal to 1. A dashed grey horizontal line marks the ratio 1. A vermilion circle at s equal to 1.5, where the ratio is 4, lies above the line.](optimization-gradient-descent_files/figure-html/descent-direction-r-1.png)](optimization-gradient-descent_files/figure-html/descent-direction-r-1.png "Figure 1: The ratio f(x - 2 s x) / f(x) = (1 - 2s)^2 of Example 5 (blue) is below 1, so the step decreases f, exactly when 0 < s < 1. The step s = 1.5 (vermilion) is too long, since its ratio is 4.")
> >
> > ## Python
> >
> > [![Plot of the ratio (1 - 2 s) squared against the step length s from 0 to 1.6, a blue parabola that falls from 1 at s equal to 0 to 0 at s equal to 0.5 and rises back to 1 at s equal to 1. A dashed grey horizontal line marks the ratio 1. A vermilion circle at s equal to 1.5, where the ratio is 4, lies above the line.](optimization-gradient-descent_files/figure-html/descent-direction-python-1.png)](optimization-gradient-descent_files/figure-html/descent-direction-python-1.png "Figure 1: The ratio f(x - 2 s x) / f(x) = (1 - 2s)^2 of Example 5 (blue) is below 1, so the step decreases f, exactly when 0 < s < 1. The step s = 1.5 (vermilion) is too long, since its ratio is 4.")
> >
> > Figure 1: The [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $f(x - 2 s x) / f(x) = (1 - 2s)^2$ of [Example 5](#exm-descent-direction) (blue) is below 1, so the step decreases $f$, exactly when $0 < s < 1$. The step $s = 1.5$ (vermilion) is too long, since its ratio is 4.

> **NOTE:**
>
> **Example 6 (Gradient descent zigzags)** Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2} (x_1^2 + b\,x_2^2)$ with $b > 0$, so $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {(x_1,\ b x_2)}^{\top}$ and one gradient step of length $s$ from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ gives ${((1 - s) x_1,\ (1 - b s) x_2)}^{\top}$. For exact line search ([Definition 4](#def-exact-line-search)), let $\phi(s) \stackrel{\text{def}}{=}f$ at that point:
>
> $$\begin{aligned}
> \phi(s)
> &= \tfrac{1}{2} \mathopen{}\left((1 - s)^2 x_1^2 + b (1 - b s)^2 x_2^2\right)\mathclose{},
> && \text{(definition of } f \text{)}
> \\
> \phi'(s)
> &= -(1 - s) x_1^2 - b^2 (1 - b s) x_2^2
> && \text{(chain rule, term by term)}
> \\
> &= -x_1^2 + s\,x_1^2 - b^2 x_2^2 + b^3 s\,x_2^2
> && \text{(expand the products)}
> \\
> &= s\,(x_1^2 + b^3 x_2^2) - (x_1^2 + b^2 x_2^2).
> && \text{(collect the terms in } s \text{)}
> \end{aligned}$$
>
> For $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{2 \times 1}$, $x_1^2 + b^3 x_2^2 > 0$, so $\phi'$ is increasing in $s$ with a single zero, and $\phi$ is minimized at $s^* = \dfrac{x_1^2 + b^2 x_2^2}{x_1^2 + b^3 x_2^2}$. From $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)} = {(b, 1)}^{\top}$:
>
> $$\begin{aligned}
> s^{(0)}
> &= \frac{b^2 + b^2}{b^2 + b^3}
> && \text{(substitute } x_1 = b, x_2 = 1 \text{)}
> \\
> &= \frac{2}{1 + b},
> && \text{(cancel } b^2 \text{)}
> \end{aligned}$$
>
> and, with $r \stackrel{\text{def}}{=}\tfrac{b - 1}{b + 1}$,
>
> $$\begin{aligned}
> 1 - s^{(0)}
> &= \frac{1 + b - 2}{1 + b} \\
> &= r,
> && \text{(common denominator)}
> \\
> 1 - b\,s^{(0)}
> &= \frac{1 + b - 2b}{1 + b} \\
> &= -r,
> && \text{(common denominator)}
> \\
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(1)}
> &= {\mathopen{}\left(r\,b,\ -r \cdot 1\right)\mathclose{}}^{\top} \\
> &= r\,{(b, -1)}^{\top}.
> && \text{(the gradient step from } {(b, 1)}^{\top} \text{)}
> \end{aligned}$$
>
> For $b \ne 1$ the same holds at every step, by [induction](https://morrison-lab.github.io/mcs/proof-writing.html#def-proof-by-induction) (when $b = 1$, $r = 0$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(1)}$ is already the minimizer): if $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)} = {(c\,b,\ \pm c)}^{\top}$ for a number $c \ne 0$, then $s^*$, which depends only on $x_1^2 = c^2 b^2$ and $x_2^2 = c^2$, is again $\tfrac{2}{1 + b}$ (the factor $c^2$ cancels), and the step multiplies the first entry by $r$ and the second by $-r$. So
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)}
> &= {\mathopen{}\left(b\,r^t,\ (-r)^t\right)\mathclose{}}^{\top}, \\
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)})
> &= \tfrac{1}{2} (b^2 + b)\,r^{2t} \\
> &= r^{2t} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}).
> \end{aligned}$$
>
> For $b \ne 1$, exactly one entry changes sign at every step: the second when $b > 1$ (then $r > 0$), and the first when $b < 1$ (then $r < 0$). So the iterates zigzag toward the minimizer $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{2 \times 1}$.
>
> - With $b = 3$, $r = \tfrac{1}{2}$: $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(1)} = {(1.5, -0.5)}^{\top}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(2)} = {(0.75, 0.25)}^{\top}$, and $f$ falls from $6$ to $1.5$ to $0.375$, a quarter at each step.
> - With $b = 1$, $r = 0$ and one step reaches the minimizer.
> - With $b = 0.01$, $r^2 = (0.99 / 1.01)^2 \approx 0.96$, so $f$ shrinks by only about $4\%$ per step. Newton’s method reaches the minimizer of any such $f$ in one step ([Theorem 3 in Newton’s Method](optimization-newton.llms.md#thm-newton-quadratic)).

> **NOTE:**
>
> Show code
>
> ``` downlit
> gz_x1_gz <- seq(-0.5, 3.5, length.out = 201)
> gz_x2_gz <- seq(-1, 1.2, length.out = 201)
> gz_grid_gz <- expand.grid(x1 = gz_x1_gz, x2 = gz_x2_gz)
> gz_grid_gz$f <- 0.5 * (gz_grid_gz$x1^2 + 3 * gz_grid_gz$x2^2)
> gz_steps_gz <- 0:3
> gz_path_x1_gz <- 3 * 0.5^gz_steps_gz
> gz_path_x2_gz <- c(1, -0.5, 0.25, -0.125)
> gz_path_gz <- tibble::tibble(x1 = gz_path_x1_gz, x2 = gz_path_x2_gz)
> gz_origin_gz <- tibble::tibble(x1 = 0, x2 = 0)
> gz_aes_gz <- ggplot2::aes(x1, x2)
> gz_aes_z_gz <- ggplot2::aes(z = f)
> gz_breaks_gz <- c(0.25, 1, 2.25, 4, 6)
> ggplot2::ggplot(gz_grid_gz, gz_aes_gz) +
>   ggplot2::geom_contour(
>     gz_aes_z_gz, colour = "grey60", breaks = gz_breaks_gz
>   ) +
>   ggplot2::geom_path(data = gz_path_gz, colour = "#0072B2") +
>   ggplot2::geom_point(data = gz_path_gz, colour = "#0072B2", size = 3) +
>   ggplot2::geom_point(
>     data = gz_origin_gz, colour = "#D55E00", size = 3, shape = 17
>   ) +
>   ggplot2::labs(x = "x1", y = "x2")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> gz_x1_gz, gz_x2_gz = np.meshgrid(np.linspace(-0.5, 3.5, 201),
>                                  np.linspace(-1, 1.2, 201))
> gz_f_gz = 0.5 * (gz_x1_gz**2 + 3 * gz_x2_gz**2)
> gz_path_x1_gz = 3 * 0.5 ** np.arange(4)
> gz_path_x2_gz = np.array([1, -0.5, 0.25, -0.125])
> fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
> ax.contour(gz_x1_gz, gz_x2_gz, gz_f_gz, levels=[0.25, 1, 2.25, 4, 6],
>            colors="grey")
> ax.plot(gz_path_x1_gz, gz_path_x2_gz, "o-", color="#0072B2")
> ax.plot(0, 0, "^", color="#D55E00", markersize=8)
> ax.set_xlabel("x1")
> ax.set_ylabel("x2")
> plt.show();
> ```
>
> ## R
>
> [![Plot over the plane of nested elliptical level curves of f of x equal to one half of x1 squared plus 3 x2 squared, in grey, elongated along the x1 axis. A blue path of line segments with circles starts at the point (3, 1), then goes to (1.5, -0.5), (0.75, 0.25), and (0.375, -0.125), crossing the x1 axis at every step and closing in on the origin, which is marked by a vermilion triangle.](optimization-gradient-descent_files/figure-html/gd-zigzag-r-3.png)](optimization-gradient-descent_files/figure-html/gd-zigzag-r-3.png "Figure 2: The first four iterates of gradient descent with exact line search on f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2} (x_1^2 + 3 x_2^2) from {(3, 1)}^{\top} (Example 6 with b = 3), drawn over the level curves of f. The second entry changes sign at every step, so the path zigzags across the long axis of the ellipses toward the minimizer \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} (triangle).")
>
> ## Python
>
> [![Plot over the plane of nested elliptical level curves of f of x equal to one half of x1 squared plus 3 x2 squared, in grey, elongated along the x1 axis. A blue path of line segments with circles starts at the point (3, 1), then goes to (1.5, -0.5), (0.75, 0.25), and (0.375, -0.125), crossing the x1 axis at every step and closing in on the origin, which is marked by a vermilion triangle.](optimization-gradient-descent_files/figure-html/gd-zigzag-python-1.png)](optimization-gradient-descent_files/figure-html/gd-zigzag-python-1.png "Figure 2: The first four iterates of gradient descent with exact line search on f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2} (x_1^2 + 3 x_2^2) from {(3, 1)}^{\top} (Example 6 with b = 3), drawn over the level curves of f. The second entry changes sign at every step, so the path zigzags across the long axis of the ellipses toward the minimizer \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} (triangle).")
>
> Figure 2: The first four [iterates](optimization-newton.llms.md#def-iterate) of [gradient descent](#def-gradient-descent) with [exact line search](#def-exact-line-search) on $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2} (x_1^2 + 3 x_2^2)$ from ${(3, 1)}^{\top}$ ([Example 6](#exm-gd-zigzag) with $b = 3$), drawn over the [level curves](vector-calculus-gradients.llms.md#def-level-curve) of $f$. The second entry changes sign at every step, so the path zigzags across the long axis of the [ellipses](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-ellipse) toward the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ (triangle).

> **NOTE:**
>
> Show code
>
> ``` downlit
> gz_x1_sf <- seq(-0.5, 3.5, length.out = 101)
> gz_x2_sf <- seq(-1, 1.2, length.out = 101)
> gz_grid_sf <- tidyr::expand_grid(x1 = gz_x1_sf, x2 = gz_x2_sf)
> gz_value_sf <- 0.5 * (gz_grid_sf$x1^2 + 3 * gz_grid_sf$x2^2)
> gz_n2_sf <- length(gz_x2_sf)
> gz_z_sf <- matrix(gz_value_sf, nrow = gz_n2_sf)
> gz_steps_sf <- 0:3
> gz_path_x1_sf <- 3 * 0.5^gz_steps_sf
> gz_path_x2_sf <- c(1, -0.5, 0.25, -0.125)
> gz_path_sf <- tibble::tibble(x1 = gz_path_x1_sf, x2 = gz_path_x2_sf)
> gz_path_sf$z <- 0.5 * (gz_path_sf$x1^2 + 3 * gz_path_sf$x2^2)
> gz_origin_sf <- tibble::tibble(x1 = 0, x2 = 0, z = 0)
> gz_line_sf <- list(color = "#0072B2", width = 5)
> gz_dot_sf <- list(color = "#0072B2", size = 4)
> gz_mark_sf <- list(color = "#D55E00", size = 6, symbol = "diamond")
> gz_stops_sf <- c(0, 1)
> gz_cols_sf <- c("#E5E5E5", "#808080")
> gz_scale_sf <- list(gz_stops_sf, gz_cols_sf)
> gz_eye_sf <- list(x = 1.6, y = -1.6, z = 0.9)
> gz_camera_sf <- list(eye = gz_eye_sf)
> gz_xaxis_sf <- list(title = "x1")
> gz_yaxis_sf <- list(title = "x2")
> gz_zaxis_sf <- list(title = "f(x)")
> gz_scene_sf <- list(
>   xaxis = gz_xaxis_sf,
>   yaxis = gz_yaxis_sf,
>   zaxis = gz_zaxis_sf,
>   camera = gz_camera_sf,
>   aspectmode = "cube"
> )
> gz_legend_sf <- list(orientation = "h")
> plotly::plot_ly() |>
>   plotly::add_surface(
>     x = gz_x1_sf,
>     y = gz_x2_sf,
>     z = gz_z_sf,
>     colorscale = gz_scale_sf,
>     showscale = FALSE,
>     opacity = 0.7
>   ) |>
>   plotly::add_trace(
>     data = gz_path_sf,
>     x = ~x1,
>     y = ~x2,
>     z = ~z,
>     type = "scatter3d",
>     mode = "lines+markers",
>     line = gz_line_sf,
>     marker = gz_dot_sf,
>     name = "iterates"
>   ) |>
>   plotly::add_markers(
>     data = gz_origin_sf,
>     x = ~x1,
>     y = ~x2,
>     z = ~z,
>     marker = gz_mark_sf,
>     name = "minimizer"
>   ) |>
>   plotly::layout(scene = gz_scene_sf, legend = gz_legend_sf)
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
>     "Surface plot of f of x equal to one half of x1 squared plus 3 x2 squared "
>     "over x1 from -0.5 to 3.5 and x2 from -1 to 1.2, a bowl that is steeper "
>     "along the x2 axis than along the x1 axis. A blue path of line segments "
>     "with circles lies on the bowl. It starts at the point (3, 1), then goes to "
>     "(1.5, -0.5), (0.75, 0.25), and (0.375, -0.125), alternating between the "
>     "two sides of the valley floor and descending toward the origin, which is "
>     "marked by a vermilion diamond at the bottom of the bowl."
> )
>
> gz_x1_3d = np.linspace(-0.5, 3.5, 101)
> gz_x2_3d = np.linspace(-1, 1.2, 101)
> gz_xx_3d, gz_yy_3d = np.meshgrid(gz_x1_3d, gz_x2_3d)
> gz_f_3d = 0.5 * (gz_xx_3d**2 + 3 * gz_yy_3d**2)
> gz_path_x1_3d = 3 * 0.5 ** np.arange(4)
> gz_path_x2_3d = np.array([1, -0.5, 0.25, -0.125])
> gz_path_f_3d = 0.5 * (gz_path_x1_3d**2 + 3 * gz_path_x2_3d**2)
> fig = go.Figure(data=[
>     go.Surface(
>         x=gz_x1_3d,
>         y=gz_x2_3d,
>         z=gz_f_3d,
>         colorscale=[[0, "#E5E5E5"], [1, "#808080"]],
>         showscale=False,
>         opacity=0.6,
>         showlegend=False,
>     ),
>     go.Scatter3d(x=gz_path_x1_3d, y=gz_path_x2_3d, z=gz_path_f_3d,
>                  mode="lines+markers",
>                  line=dict(color="#0072B2", width=5),
>                  marker=dict(color="#0072B2", size=4),
>                  name="iterates"),
>     go.Scatter3d(x=[0], y=[0], z=[0], mode="markers",
>                  marker=dict(color="#D55E00", size=4, symbol="diamond"),
>                  name="minimizer"),
> ])
> fig.update_layout(
>     scene=dict(
>         xaxis_title="x1",
>         yaxis_title="x2",
>         zaxis_title="f(x)",
>         camera=dict(eye=dict(x=1.6, y=-1.6, z=0.9)),
>         aspectmode="cube",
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
> Figure 3: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2} (x_1^2 + 3 x_2^2)$, the surface whose [level curves](vector-calculus-gradients.llms.md#def-level-curve) are in [Figure 2](#fig-gd-zigzag), with the same four [iterates](optimization-newton.llms.md#def-iterate) of [gradient descent](#def-gradient-descent) lifted onto it. The surface is steeper along the $x_2$ axis than along the $x_1$ axis, so each step overshoots the bottom of the valley and the path zigzags down toward the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ (diamond).

> **NOTE:**
>
> **Exercise 1 (The gradient before and after an exact step)** Let ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = \tfrac{1}{2} x_1^2 + 2 x_2^2$ for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {\mathopen{}\left(x_1, x_2\right)\mathclose{}}^{\top}$. [Exact line search](#def-exact-line-search) from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} = {\mathopen{}\left(4, 1\right)\mathclose{}}^{\top}$ goes to ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(1)}} = {\mathopen{}\left(2.4, -0.6\right)\mathclose{}}^{\top}$ ([Example 6](#exm-gd-zigzag) with a factor of $4$).
>
> What is the [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) of the [gradients](vector-calculus-gradients.llms.md#def-vector-derivative) at these two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space)?

> **NOTE:**
>
> *Solution 1*. Differentiate $f$ in each input:
>
> $$\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = {\mathopen{}\left(x_1, 4 x_2\right)\mathclose{}}^{\top}
> \tag{1}$$
>
> So:
>
> $$\begin{aligned}
> &\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}\right)\mathclose{}} \cdot \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(1)}}\right)\mathclose{}}
> \\
> &= {\mathopen{}\left(4, 4\right)\mathclose{}}^{\top} \cdot {\mathopen{}\left(2.4, -2.4\right)\mathclose{}}^{\top}
> && \text{(gradients at the two points)}
> \\
> &= 9.6 - 9.6
> && \text{(definition of the dot product)}
> \\
> &= 0
> && \text{(subtract)}
> \end{aligned}
> \tag{2}$$
>
> The two [gradients](vector-calculus-gradients.llms.md#def-vector-derivative) are [orthogonal](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-orthogonal-vectors).

> **NOTE:**
>
> **Theorem 2 (Consecutive gradients of exact line search are orthogonal)** Let $f$ have [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative) that are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^{p}$. Suppose that [exact line search](#def-exact-line-search) goes from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}$ to ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}}$. Then the [gradients](vector-calculus-gradients.llms.md#def-vector-derivative) of $f$ at the two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) are [orthogonal](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-orthogonal-vectors):
>
> $$\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} \cdot \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}}\right)\mathclose{}} = 0
> \tag{3}$$

> **NOTE:**
>
> *Proof*. Let $\phi$ give the value of $f$ after a step with [step length](#def-gradient-descent) $s$ from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}$:
>
> $$\phi\mathopen{}\left(s\right)\mathclose{} \stackrel{\text{def}}{=}{f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\, \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}}\right)\mathclose{}}
> \tag{4}$$
>
> The [inner function](https://morrison-lab.github.io/mcs/functions.html#def-inner-function) of $s$ has the [derivative](vector-calculus-derivative-rules.llms.md#def-vector-valued-derivative) $-{\mathopen{}\left(\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}}\right)\mathclose{}}^{\top}$. By the [vector chain rule](vector-calculus-derivative-rules.llms.md#thm-chain-vec):
>
> $$\phi'\mathopen{}\left(s\right)\mathclose{}
> = -\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} \cdot \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\, \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}}\right)\mathclose{}}
> \tag{5}$$
>
> [Exact line search](#def-exact-line-search) chooses the step length ${{s}^{(t)}} > 0$ at which $\phi$ is smallest. So ${{s}^{(t)}}$ is a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) of $\phi$ on an [open interval](https://morrison-lab.github.io/mcs/sets.html#def-open-interval), where [the derivative of](optimization-optimality.llms.md#thm-fermat) $\phi$ is zero. For $s= {{s}^{(t)}}$, the second [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) in [Equation 5](#eq-line-search-slope) is the gradient at ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}}$:
>
> $$\begin{aligned}
> 0
> &= \phi'\mathopen{}\left({{s}^{(t)}}\right)\mathclose{}
> && \text{(minimizer)}
> \\
> &= -\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} \cdot \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}}\right)\mathclose{}}
> && \text{(} {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}} = {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - {{s}^{(t)}} \, \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}\right)\mathclose{}} \text{)}
> \end{aligned}
> \tag{6}$$
>
> Multiply both sides by $-1$.

> **NOTE:**
>
> **Example 7 (Right-angle turns, with and without exact line search)** Each step of [gradient descent](#def-gradient-descent) goes in the [direction](vector-calculus-gradients.llms.md#def-direction) of a negative [gradient](vector-calculus-gradients.llms.md#def-vector-derivative). So by [Theorem 2](#thm-line-search-orthogonal), a path of [exact line search](#def-exact-line-search) turns by a right [angle](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-angle) at every [iterate](optimization-newton.llms.md#def-iterate).
>
> A path with a fixed [step length](#def-gradient-descent) need not. For the function of [Exercise 1](#exr-line-search-gradients), the fixed value $s= 0.3$ takes ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} = {\mathopen{}\left(4, 1\right)\mathclose{}}^{\top}$ to ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(1)}} = {\mathopen{}\left(2.8, -0.2\right)\mathclose{}}^{\top}$. There, $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {f\mathopen{}\left({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(1)}}\right)\mathclose{}} = {\mathopen{}\left(2.8, -0.8\right)\mathclose{}}^{\top}$. Its [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) with the first gradient, ${\mathopen{}\left(4, 4\right)\mathclose{}}^{\top}$, is $11.2 - 3.2 = 8$, not $0$. [Figure 4](#fig-line-search-orthogonal) draws both paths.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > steps_lo <- 0:4
> > exact_lo <- tibble::tibble(
> >   `first input, x1` = 4 * 0.6^steps_lo,
> >   `second input, x2` = (-0.6)^steps_lo,
> >   rule = "exact line search"
> > )
> > fixed_lo <- tibble::tibble(
> >   `first input, x1` = 4 * 0.7^steps_lo,
> >   `second input, x2` = (-0.2)^steps_lo,
> >   rule = "fixed length 0.3"
> > )
> > paths_lo <- dplyr::bind_rows(exact_lo, fixed_lo)
> > x1_lo <- seq(-0.3, 4.3, length.out = 201)
> > x2_lo <- seq(-0.9, 1.2, length.out = 201)
> > grid_lo <- tidyr::expand_grid(
> >   `first input, x1` = x1_lo, `second input, x2` = x2_lo
> > )
> > grid_lo <- dplyr::mutate(
> >   grid_lo, f = (`first input, x1`^2 + 4 * `second input, x2`^2) / 2
> > )
> > levels_lo <- 10 * 0.36^steps_lo
> > colours_lo <- c("#0072B2", "#D55E00")
> > grid_lo |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `first input, x1`, y = `second input, x2`) +
> >   ggplot2::geom_contour(
> >     ggplot2::aes(z = f), colour = "grey60", breaks = levels_lo
> >   ) +
> >   ggplot2::geom_path(ggplot2::aes(colour = rule), data = paths_lo) +
> >   ggplot2::geom_point(
> >     ggplot2::aes(colour = rule, shape = rule), data = paths_lo, size = 2.5
> >   ) +
> >   ggplot2::scale_colour_manual(values = colours_lo) +
> >   ggplot2::labs(colour = NULL, shape = NULL) +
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
> > steps_lo = np.arange(5)
> > x1_lo = np.linspace(-0.3, 4.3, 201)
> > x2_lo = np.linspace(-0.9, 1.2, 201)
> > grid1_lo, grid2_lo = np.meshgrid(x1_lo, x2_lo)
> > f_lo = (grid1_lo**2 + 4 * grid2_lo**2) / 2
> > fig, ax = plt.subplots(figsize=(7, 3.5), layout="constrained")
> > levels_lo = np.sort(10 * 0.36**steps_lo)
> > ax.contour(x1_lo, x2_lo, f_lo, levels=levels_lo, colors="grey")
> > ax.plot(4 * 0.6**steps_lo, (-0.6) ** steps_lo, "o-", color="#0072B2",
> >         label="exact line search")
> > ax.plot(4 * 0.7**steps_lo, (-0.2) ** steps_lo, "^-", color="#D55E00",
> >         label="fixed length 0.3")
> > ax.set_aspect("equal")
> > ax.set_xlabel("first input, x1")
> > ax.set_ylabel("second input, x2")
> > fig.legend(loc="outside lower center", ncol=2)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot over the plane of nested elliptical level curves of one half of x1 squared plus 4 x2 squared, in grey, elongated along the x1 axis. Two paths start at the point (4, 1) in the same direction, down and to the left. The blue path with circles, exact line search, goes on until it touches a level curve at (2.4, -0.6), and turns by a right angle there and at every later point. The first step of the vermilion path with triangles, a fixed step length of 0.3, ends at (2.8, -0.2), before it touches a level curve, and the path bends there by less than a right angle.](optimization-gradient-descent_files/figure-html/line-search-orthogonal-r-1.png)](optimization-gradient-descent_files/figure-html/line-search-orthogonal-r-1.png "Figure 4: Four steps of gradient descent from {\mathopen{}\left(4, 1\right)\mathclose{}}^{\top} on the function of Exercise 1, over the level curves chosen to pass through the iterates of exact line search. Each step of exact line search (blue, round markers) ends where it touches a level curve, and the next step is at a right angle to it. The other path (vermilion, triangles) uses s= 0.3 at every step. It starts along the same line, and then bends by less than a right angle.")
> >
> > ## Python
> >
> > [![Plot over the plane of nested elliptical level curves of one half of x1 squared plus 4 x2 squared, in grey, elongated along the x1 axis. Two paths start at the point (4, 1) in the same direction, down and to the left. The blue path with circles, exact line search, goes on until it touches a level curve at (2.4, -0.6), and turns by a right angle there and at every later point. The first step of the vermilion path with triangles, a fixed step length of 0.3, ends at (2.8, -0.2), before it touches a level curve, and the path bends there by less than a right angle.](optimization-gradient-descent_files/figure-html/line-search-orthogonal-python-1.png)](optimization-gradient-descent_files/figure-html/line-search-orthogonal-python-1.png "Figure 4: Four steps of gradient descent from {\mathopen{}\left(4, 1\right)\mathclose{}}^{\top} on the function of Exercise 1, over the level curves chosen to pass through the iterates of exact line search. Each step of exact line search (blue, round markers) ends where it touches a level curve, and the next step is at a right angle to it. The other path (vermilion, triangles) uses s= 0.3 at every step. It starts along the same line, and then bends by less than a right angle.")
> >
> > Figure 4: Four steps of [gradient descent](#def-gradient-descent) from ${\mathopen{}\left(4, 1\right)\mathclose{}}^{\top}$ on the function of [Exercise 1](#exr-line-search-gradients), over the [level curves](vector-calculus-gradients.llms.md#def-level-curve) chosen to pass through the [iterates](optimization-newton.llms.md#def-iterate) of [exact line search](#def-exact-line-search). Each step of exact line search (blue, round markers) ends where it touches a level curve, and the next step is at a right [angle](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-angle) to it. The other path (vermilion, triangles) uses $s= 0.3$ at every step. It starts along the same line, and then bends by less than a right angle.

# 2 Following the gradient flow

> **NOTE:**
>
> **Definition 6 (Gradient flow)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative). A **gradient flow** of $f$ is a [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) curve $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}: [0, \infty) \to \mathbb{R}^p$ that satisfies
>
> $$\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = -\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)).$$

> **NOTE:**
>
> **Example 8 (Gradient descent follows the gradient flow)** Let $f(x) = \tfrac{1}{2} x^2$ on $\mathbb{R}$, so $\frac{\partial}{\partial x} f(x) = x$. The gradient flow ([Definition 6](#def-gradient-flow)) from $x(0) = x_0$ solves $\frac{d x(t)}{d t} = -x(t)$, whose solution is
>
> $$x(t) = x_0\,{\operatorname{exp}\mathopen{}\left\{-t\right\}\mathclose{}}.$$
>
> [Gradient descent](#def-gradient-descent) with a fixed [step length](#def-gradient-descent) $s$ multiplies $x$ by $1 - s$ at each step, so after $k$ steps it has reached time $t = ks$ with
>
> $${{x}^{(k)}} = x_0\,(1 - s)^k.$$
>
> Start at $x_0 = 1$ and run to time $t = 1$:
>
> ## R
>
> ``` downlit
> x0_gf <- 1
> t_gf <- 1
> s_gf <- c(0.5, 0.01)
> descent_gf <- x0_gf * (1 - s_gf)^(t_gf / s_gf)
> flow_gf <- x0_gf * exp(-t_gf)
> values_gf <- c(descent_gf, flow = flow_gf)
> round(values_gf, 4)
> #>                 flow 
> #> 0.2500 0.3660 0.3679
> ```
>
> ## Python
>
> ``` python
> import numpy as np
>
> x0_gf, t_gf = 1.0, 1.0
> s_gf = np.array([0.5, 0.01])
> descent_gf = x0_gf * (1 - s_gf) ** (t_gf / s_gf)
> flow_gf = x0_gf * np.exp(-t_gf)
> print(np.round(np.append(descent_gf, flow_gf), 4));
> #> [0.25   0.366  0.3679]
> ```
>
> With [step length](#def-gradient-descent) $s= 0.5$ the descent reaches 0.25, and with $s= 0.01$ it reaches 0.366, against 0.3679 for the flow. The smaller the step length, the closer the descent stays to the flow.

> **NOTE:**
>
> *Remark 2* (Gradient descent is Euler’s method for the gradient flow). [Gradient descent](#def-gradient-descent) with a fixed [step length](#def-gradient-descent) $s$ updates ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}} = {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}} - s\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}})$. This is Euler’s method with time step $s$ for the [gradient flow](#def-gradient-flow) equation.
>
> For a [linear function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-linear-function) $f$, the flow moves along the negative [normal vector](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-normal-vector).
>
> By the [level sets of a linear function](vector-calculus-gradients.llms.md#thm-level-sets-linear), that [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) is [orthogonal](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-orthogonal-vectors) to every [level set](vector-calculus-gradients.llms.md#def-level-set), so the flow is too.

# 3 Stopping the descent

> **NOTE:**
>
> **Definition 7 (Relative change stopping criterion)** Let $f$ and ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}, {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(1)}}, \ldots$ be as in [gradient descent](#def-gradient-descent), and let $\epsilon > 0$. The **relative change stopping criterion** with tolerance $\epsilon$ stops the iteration at the first $t$ for which $f({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}) \ne 0$ and
>
> $$\frac{\mathopen{}\left|f({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}}) - f({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}})\right|\mathclose{}}{\mathopen{}\left|f({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}})\right|\mathclose{}} < \epsilon.$$

> **NOTE:**
>
> **Example 9 (Stopping a descent on** $f(x) = x^2 + 1$) Let $f(x) = x^2 + 1$. Run [gradient descent](#def-gradient-descent) on $f$ from ${{x}^{(0)}} = 2$ with [step length](#def-gradient-descent) $s= 0.25$, and stop at tolerance $\epsilon = 0.01$. Each step [maps](https://morrison-lab.github.io/mcs/functions.html#def-function) $x$ to $x - 0.25 \cdot 2x = x/2$:
>
> ## R
>
> ``` downlit
> x_rc <- 2
> tol_rc <- 0.01
> for (t_rc in 0:100) {
>   x_next_rc <- x_rc - 0.25 * 2 * x_rc
>   cost_rc <- x_rc^2 + 1
>   cost_next_rc <- x_next_rc^2 + 1
>   diff_rc <- cost_next_rc - cost_rc
>   change_rc <- abs(diff_rc) / cost_rc
>   below_tol_rc <- change_rc < tol_rc
>   if (below_tol_rc) break
>   x_rc <- x_next_rc
> }
> c(t = t_rc, change = change_rc)
> #>           t      change 
> #> 5.000000000 0.002918288
> ```
>
> ## Python
>
> ``` python
> f_rc = lambda x: x**2 + 1
> x_rc, tol_rc = 2.0, 0.01
> for t_rc in range(101):
>     x_next_rc = x_rc - 0.25 * 2 * x_rc
>     change_rc = abs(f_rc(x_next_rc) - f_rc(x_rc)) / abs(f_rc(x_rc))
>     if change_rc < tol_rc:
>         break
>     x_rc = x_next_rc
> print(t_rc, change_rc);
> #> 5 0.0029182879377431907
> ```
>
> The criterion first holds at $t = 5$, where the relative change is 0.00292.

# Definitions on this page

- [Definition 1 (Gradient descent)](#def-gradient-descent)
- [Definition 2 (Gradient ascent)](#def-gradient-ascent)
- [Definition 3 (Line search)](#def-line-search)
- [Definition 4 (Exact line search)](#def-exact-line-search)
- [Definition 5 (Descent direction)](#def-descent-direction)
- [Definition 6 (Gradient flow)](#def-gradient-flow)
- [Definition 7 (Relative change stopping criterion)](#def-relative-change-stopping-criterion)

Back to top

## References

\[1\]

Wikipedia contributors, “Gradient descent — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Gradient_descent>

\[2\]

Wikipedia contributors, “Line search — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Line_search>
