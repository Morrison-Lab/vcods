# Gradient Descent

Code

Published

Last modified: 2026-12-22 11:41:26 (PST)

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
> What is the [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) of the [gradients](vector-calculus-gradients.llms.md#def-gradient) at these two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space)?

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
> The two [gradients](vector-calculus-gradients.llms.md#def-gradient) are [orthogonal](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-orthogonal-vectors).

> **NOTE:**
>
> **Theorem 2 (Consecutive gradients of exact line search are orthogonal)** Let $f$ have [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative) that are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^{p}$. Suppose that [exact line search](#def-exact-line-search) goes from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t)}}$ to ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}}$. Then the [gradients](vector-calculus-gradients.llms.md#def-gradient) of $f$ at the two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) are [orthogonal](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-orthogonal-vectors):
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
> [Exact line search](#def-exact-line-search) chooses the step length ${{s}^{(t)}} > 0$ at which $\phi$ is smallest. So ${{s}^{(t)}}$ is a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) of $\phi$ on an [open interval](https://morrison-lab.github.io/mcs/sets.html#def-open-interval), where [the derivative of](optimization-optimality.llms.md#thm-fermat) $\phi$ is zero. For $s= {{s}^{(t)}}$, the second [gradient](vector-calculus-gradients.llms.md#def-gradient) in [Equation 5](#eq-line-search-slope) is the gradient at ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(t+1)}}$:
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
> **Example 7 (Right-angle turns, with and without exact line search)** Each step of [gradient descent](#def-gradient-descent) goes in the [direction](vector-calculus-gradients.llms.md#def-direction) of a negative [gradient](vector-calculus-gradients.llms.md#def-gradient). So by [Theorem 2](#thm-line-search-orthogonal), a path of [exact line search](#def-exact-line-search) turns by a right [angle](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-angle) at every [iterate](optimization-newton.llms.md#def-iterate).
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

# 4 Recognizing hard cost surfaces

> **NOTE:**
>
> **Definition 8 (Rosenbrock function)** The **Rosenbrock function** on $\mathbb{R}^2$ is
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \stackrel{\text{def}}{=}100\mathopen{}\left(x_2 - x_1^2\right)\mathclose{}^2 + \mathopen{}\left(1 - x_1\right)\mathclose{}^2,
> \qquad \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(x_1, x_2)}^{\top}.$$
>
> It is a standard test problem for optimizers [\[3\]](#ref-wikipedia_rosenbrock_function).

> **NOTE:**
>
> **Example 10 (Values of the Rosenbrock function)** We evaluate the [Rosenbrock function](#def-rosenbrock-function) at the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $(1, 1)$, at the origin, and at the standard starting point $(-1.2, 1)$. Then we evaluate it along the curve $x_2 = x_1^2$, which is the floor of a narrow, curved valley.
>
> ## R
>
> ``` downlit
> rosenbrock_rf <- function(x1, x2) 100 * (x2 - x1^2)^2 + (1 - x1)^2
>
> points_rf <- list(minimizer = c(1, 1), origin = c(0, 0), start = c(-1.2, 1))
> sapply(points_rf, function(p) round(rosenbrock_rf(p[1], p[2]), 3))
> #> minimizer    origin     start 
> #>       0.0       1.0      24.2
>
> # On the curve x2 = x1^2 the first term vanishes, leaving (1 - x1)^2.
> x_curve_rf <- c(-1, 0, 0.5, 1, 2)
> rbind(
>   on_curve = rosenbrock_rf(x_curve_rf, x_curve_rf^2),
>   formula = (1 - x_curve_rf)^2
> )
> #>          [,1] [,2] [,3] [,4] [,5]
> #> on_curve    4    1 0.25    0    1
> #> formula     4    1 0.25    0    1
> ```
>
> ## Python
>
> ``` python
> import numpy as np
>
> def rosenbrock_rf(x1, x2):
>     return 100 * (x2 - x1 ** 2) ** 2 + (1 - x1) ** 2
>
> points_rf = {"minimizer": (1, 1), "origin": (0, 0), "start": (-1.2, 1)}
> print({name: round(rosenbrock_rf(*p), 3) for name, p in points_rf.items()})
> #> {'minimizer': 0, 'origin': 1, 'start': 24.2}
>
> # On the curve x2 = x1^2 the first term vanishes, leaving (1 - x1)^2.
> x_curve_rf = np.array([-1.0, 0.0, 0.5, 1.0, 2.0])
> print("on_curve:", rosenbrock_rf(x_curve_rf, x_curve_rf ** 2))
> #> on_curve: [4.   1.   0.25 0.   1.  ]
> print("formula: ", (1 - x_curve_rf) ** 2)
> #> formula:  [4.   1.   0.25 0.   1.  ]
> ```
>
> The [function](https://morrison-lab.github.io/mcs/functions.html#def-function) is $0$ at $(1, 1)$ and positive everywhere else, because both of its parts are non-negative and vanish together only when $x_1 = 1$ and $x_2 = 1$. So $(1, 1)$ is the [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer). At the starting point the [value](https://morrison-lab.github.io/mcs/functions.html#def-value) is 24.2, mostly from the first [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term), because $(-1.2, 1)$ is off the curve $x_2 = x_1^2$. On the curve the function is $(1 - x_1)^2$, which varies slowly compared with the steep walls.

> **NOTE:**
>
> Show code
>
> ``` downlit
> library(ggplot2)
> rf_grid <- expand.grid(
>   x1 = seq(-2, 2, length.out = 201),
>   x2 = seq(-1, 3, length.out = 201)
> )
> rf_grid$f <- rosenbrock_rf(rf_grid$x1, rf_grid$x2)
> rf_points <- data.frame(
>   name = names(points_rf),
>   x1 = sapply(points_rf, `[`, 1),
>   x2 = sapply(points_rf, `[`, 2)
> )
> rf_curve <- data.frame(x1 = seq(-2, 1.7, length.out = 200))
> rf_curve$x2 <- rf_curve$x1^2
> ggplot(rf_grid, aes(x1, x2)) +
>   geom_contour(
>     aes(z = f),
>     colour = "grey60",
>     breaks = c(1, 3, 10, 30, 100, 300, 1000)
>   ) +
>   geom_line(data = rf_curve, linetype = "dashed") +
>   geom_point(aes(colour = name, shape = name), data = rf_points, size = 3) +
>   scale_colour_manual(
>     values = c(minimizer = "#0072B2", origin = "#009E73", start = "#D55E00")
>   ) +
>   scale_shape_manual(values = c(minimizer = 16, origin = 15, start = 17)) +
>   coord_cartesian(xlim = c(-2, 2), ylim = c(-1, 3)) +
>   labs(x = "x1", y = "x2", colour = NULL, shape = NULL) +
>   theme(legend.position = "bottom")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> g1_rf, g2_rf = np.meshgrid(np.linspace(-2, 2, 201), np.linspace(-1, 3, 201))
> fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> ax.contour(g1_rf, g2_rf, rosenbrock_rf(g1_rf, g2_rf), levels=[1, 3, 10, 30, 100, 300, 1000], colors="grey")
> t_rf = np.linspace(-2, 1.7, 200)
> ax.plot(t_rf, t_rf ** 2, color="black", linestyle="--")
> style_rf = {"minimizer": ("#0072B2", "o"), "origin": ("#009E73", "s"), "start": ("#D55E00", "^")}
> for name, p in points_rf.items():
>     ax.plot(*p, color=style_rf[name][0], marker=style_rf[name][1], linestyle="", markersize=8, label=name)
> ax.set_xlim(-2, 2)
> #> (-2.0, 2.0)
> ax.set_ylim(-1, 3)
> #> (-1.0, 3.0)
> ax.set_xlabel("x1")
> ax.set_ylabel("x2")
> fig.legend(loc="outside lower center", ncol=3)
> plt.show()
> ```
>
> ## R
>
> [![Contour plot of the Rosenbrock function over first coordinates from -2 to 2 and second coordinates from -1 to 3. The contours are nested curved bands around a narrow parabola-shaped valley along the dashed curve x2 equals x1 squared, with steep walls on both sides. Three marked points, each with its own colour and shape: the minimizer at (1, 1) on the valley floor, a blue circle, the origin on the valley floor, a green square, and the standard starting point (-1.2, 1), an orange triangle, on the left, just outside the dashed curve.](optimization-gradient-descent_files/figure-html/rosenbrock-contours-r-1.png)](optimization-gradient-descent_files/figure-html/rosenbrock-contours-r-1.png "Figure 5: Level curves of the Rosenbrock function, with the curve x_2 = x_1^2 (dashed) along the floor of the valley. The minimizer, the origin and the starting point are marked.")
>
> ## Python
>
> [![Contour plot of the Rosenbrock function over first coordinates from -2 to 2 and second coordinates from -1 to 3. The contours are nested curved bands around a narrow parabola-shaped valley along the dashed curve x2 equals x1 squared, with steep walls on both sides. Three marked points, each with its own colour and shape: the minimizer at (1, 1) on the valley floor, a blue circle, the origin on the valley floor, a green square, and the standard starting point (-1.2, 1), an orange triangle, on the left, just outside the dashed curve.](optimization-gradient-descent_files/figure-html/rosenbrock-contours-python-1.png)](optimization-gradient-descent_files/figure-html/rosenbrock-contours-python-1.png "Figure 5: Level curves of the Rosenbrock function, with the curve x_2 = x_1^2 (dashed) along the floor of the valley. The minimizer, the origin and the starting point are marked.")
>
> Figure 5: [Level curves](vector-calculus-gradients.llms.md#def-level-curve) of the [Rosenbrock function](#def-rosenbrock-function), with the curve $x_2 = x_1^2$ (dashed) along the floor of the valley. The [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), the origin and the starting point are marked.

> **NOTE:**
>
> Show code
>
> ``` downlit
> rf_x1_sf <- seq(-2, 2, length.out = 101)
> rf_x2_sf <- seq(-1, 3, length.out = 101)
> rf_grid_sf <- tidyr::expand_grid(x1 = rf_x1_sf, x2 = rf_x2_sf)
> rf_value_sf <- 100 * (rf_grid_sf$x2 - rf_grid_sf$x1^2)^2
> rf_value_sf <- rf_value_sf + (1 - rf_grid_sf$x1)^2
> rf_n2_sf <- length(rf_x2_sf)
> rf_z_sf <- matrix(rf_value_sf, nrow = rf_n2_sf)
> rf_p_name_sf <- c("minimizer", "origin", "start")
> rf_p_x1_sf <- c(1, 0, -1.2)
> rf_p_x2_sf <- c(1, 0, 1)
> rf_p_color_sf <- c("#0072B2", "#009E73", "#D55E00")
> rf_p_symbol_sf <- c("circle", "square", "diamond")
> rf_pts_sf <- tibble::tibble(
>   name = rf_p_name_sf,
>   x1 = rf_p_x1_sf,
>   x2 = rf_p_x2_sf,
>   color = rf_p_color_sf,
>   symbol = rf_p_symbol_sf
> )
> rf_pz_sf <- 100 * (rf_pts_sf$x2 - rf_pts_sf$x1^2)^2
> rf_pts_sf$z <- rf_pz_sf + (1 - rf_pts_sf$x1)^2
> rf_marker_sf <- list(color = ~color, size = 6, symbol = ~symbol)
> rf_c_x1_sf <- seq(-1.7, 1.7, length.out = 200)
> rf_curve_sf <- tibble::tibble(x1 = rf_c_x1_sf)
> rf_curve_sf$x2 <- rf_curve_sf$x1^2
> rf_curve_sf$z <- (1 - rf_curve_sf$x1)^2
> rf_dash_sf <- list(color = "black", dash = "dash", width = 4)
> rf_stops_sf <- c(0, 1)
> rf_cols_sf <- c("#E5E5E5", "#808080")
> rf_scale_sf <- list(rf_stops_sf, rf_cols_sf)
> rf_eye_sf <- list(x = 1.6, y = -1.6, z = 0.9)
> rf_camera_sf <- list(eye = rf_eye_sf)
> rf_xaxis_sf <- list(title = "x1")
> rf_yaxis_sf <- list(title = "x2")
> rf_zaxis_sf <- list(title = "f(x)")
> rf_scene_sf <- list(
>   xaxis = rf_xaxis_sf,
>   yaxis = rf_yaxis_sf,
>   zaxis = rf_zaxis_sf,
>   camera = rf_camera_sf
> )
> rf_legend_sf <- list(orientation = "h")
> plotly::plot_ly() |>
>   plotly::add_surface(
>     x = rf_x1_sf,
>     y = rf_x2_sf,
>     z = rf_z_sf,
>     colorscale = rf_scale_sf,
>     showscale = FALSE,
>     opacity = 0.7
>   ) |>
>   plotly::add_trace(
>     data = rf_curve_sf,
>     x = ~x1,
>     y = ~x2,
>     z = ~z,
>     type = "scatter3d",
>     mode = "lines",
>     line = rf_dash_sf,
>     name = "valley floor"
>   ) |>
>   plotly::add_markers(
>     data = rf_pts_sf,
>     x = ~x1,
>     y = ~x2,
>     z = ~z,
>     text = ~name,
>     hoverinfo = "text",
>     showlegend = FALSE,
>     marker = rf_marker_sf
>   ) |>
>   plotly::layout(scene = rf_scene_sf, legend = rf_legend_sf)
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
>     "Surface plot of the Rosenbrock function over first coordinates from -2 to "
>     "2 and second coordinates from -1 to 3. The surface is a long curved valley "
>     "with steep walls on both sides, floored by a narrow parabola-shaped "
>     "channel along the dashed curve x2 equals x1 squared. Three marked points "
>     "lie on the surface. The minimizer at (1, 1) on the valley floor is a blue "
>     "circle, the origin on the valley floor is a green square, and the standard "
>     "starting point (-1.2, 1) is an orange diamond, on the left wall just "
>     "outside the channel."
> )
>
> rf_x1_3d = np.linspace(-2, 2, 101)
> rf_x2_3d = np.linspace(-1, 3, 101)
> rf_xx_3d, rf_yy_3d = np.meshgrid(rf_x1_3d, rf_x2_3d)
>
>
> def rf_f_3d(x1, x2):
>     return 100 * (x2 - x1**2) ** 2 + (1 - x1) ** 2
>
>
> rf_curve_x1_3d = np.linspace(-1.7, 1.7, 200)
> rf_curve_x2_3d = rf_curve_x1_3d**2
> rf_points_3d = {
>     "minimizer": ("#0072B2", "circle", (1, 1)),
>     "origin": ("#009E73", "square", (0, 0)),
>     "start": ("#D55E00", "diamond", (-1.2, 1)),
> }
> fig = go.Figure(data=[
>     go.Surface(
>         x=rf_x1_3d,
>         y=rf_x2_3d,
>         z=rf_f_3d(rf_xx_3d, rf_yy_3d),
>         colorscale=[[0, "#E5E5E5"], [1, "#808080"]],
>         showscale=False,
>         opacity=0.6,
>         showlegend=False,
>     ),
>     go.Scatter3d(x=rf_curve_x1_3d, y=rf_curve_x2_3d,
>                  z=rf_f_3d(rf_curve_x1_3d, rf_curve_x2_3d),
>                  mode="lines",
>                  line=dict(color="black", width=3, dash="dash"),
>                  showlegend=False),
> ])
> for name, (color, symbol, p) in rf_points_3d.items():
>     fig.add_trace(go.Scatter3d(
>         x=[p[0]], y=[p[1]], z=[rf_f_3d(*p)], mode="markers",
>         marker=dict(color=color, size=4, symbol=symbol), name=name));
> fig.update_layout(
>     scene=dict(
>         xaxis_title="x1",
>         yaxis_title="x2",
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
> Figure 6: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of the [Rosenbrock function](#def-rosenbrock-function), the surface whose [level curves](vector-calculus-gradients.llms.md#def-level-curve) are in [Figure 5](#fig-rosenbrock-function), with the curve $x_2 = x_1^2$ (dashed) along the bottom of the valley. The [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), the origin and the starting point are marked.

> **NOTE:**
>
> **Definition 9 (Basin of attraction)** For given [step lengths](#def-gradient-descent), the **basin of attraction** of a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ under [gradient descent](#def-gradient-descent) is the [set](https://morrison-lab.github.io/mcs/sets.html#def-set) of starting points ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$ from which the [iterates](optimization-newton.llms.md#def-iterate) [converge](optimization-newton.llms.md#def-vector-sequence-limit) to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ [\[4\]](#ref-wikipedia_attractor).

> **NOTE:**
>
> **Example 11 (Basins of a double-well function)** Let $f(x) = x^4 - 2x^2$, so $\frac{\partial}{\partial x} f(x) = 4x(x - 1)(x + 1)$ and the [stationary points](optimization-optimality.llms.md#def-stationary-point) are $-1$, $0$ and $1$. Both $-1$ and $1$ are [local minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), with $f(\pm 1) = -1$, and $0$ is a [local maximizer](optimization-optimality.llms.md#def-local-maximizer). We run [gradient descent](#def-gradient-descent) with the fixed [step length](#def-gradient-descent) $s= 0.05$ for 200 steps from the starting points $-1.5$, $-0.5$, $-0.1$, $0.1$, $0.5$, $1.5$ and $3$, and for three steps from ${{x}^{(0)}} = 4$.
>
> ## R
>
> ``` downlit
> basin_step_bs <- 0.05
> basin_starts_bs <- c(-1.5, -0.5, -0.1, 0.1, 0.5, 1.5, 3)
>
> # 200 steps from every starting point at once.
> basin_final_bs <- basin_starts_bs
> for (i in 1:200) {
>   basin_slope_bs <- 4 * basin_final_bs^3 - 4 * basin_final_bs
>   basin_final_bs <- basin_final_bs - basin_step_bs * basin_slope_bs
> }
> basin_end_bs <- signif(basin_final_bs, 3)
> tibble::tibble(start = basin_starts_bs, end = basin_end_bs)
> ```
>
> ``` downlit
>
> # The first step from 3.
> basin_from_three_bs <- 3 - basin_step_bs * (4 * 3^3 - 4 * 3)
>
> # Three steps from 4: the iterates grow in size.
> basin_far_bs <- numeric(4)
> basin_far_bs[1] <- 4
> for (i in 1:3) {
>   basin_slope_bs <- 4 * basin_far_bs[i]^3 - 4 * basin_far_bs[i]
>   basin_far_bs[i + 1] <- basin_far_bs[i] - basin_step_bs * basin_slope_bs
> }
> signif(basin_far_bs, 3)
> #> [1]       4.0      -8.0      92.8 -160000.0
> ```
>
> ## Python
>
> ``` python
> basin_step_bs = 0.05
>
> def basin_next_bs(x):
>     return x - basin_step_bs * (4 * x ** 3 - 4 * x)
>
> def basin_gd_bs(x0, n_steps=200):
>     x = x0
>     for _ in range(n_steps):
>         x = basin_next_bs(x)
>     return x
>
> basin_starts_bs = [-1.5, -0.5, -0.1, 0.1, 0.5, 1.5, 3]
> for start in basin_starts_bs:
>     print(start, float(f"{basin_gd_bs(start):.3g}"))
> #> -1.5 -1.0
> #> -0.5 -1.0
> #> -0.1 -1.0
> #> 0.1 1.0
> #> 0.5 1.0
> #> 1.5 1.0
> #> 3 -1.0
>
> # Three steps from 4: the iterates grow in size.
> basin_far_bs = [4.0]
> for _ in range(3):
>     basin_far_bs.append(basin_next_bs(basin_far_bs[-1]))
> print([float(f"{v:.3g}") for v in basin_far_bs])
> #> [4.0, -8.0, 92.8, -160000.0]
> ```
>
> Each of the six starts between $-1.5$ and $1.5$ ends at $-1$ or $1$, whichever lies on its own side of $0$, so for these starts the sign of the starting point decides which of the two the run reaches. A run from $0$ itself never moves, because $\frac{\partial}{\partial x} f(0) = 0$. The [basin of attraction](#def-basin-of-attraction) of $1$ is not all of $(0, \infty)$: the first step from ${{x}^{(0)}} = 3$ lands at $-1.8$, on the other side of $0$, and the run ends at $-1$. From ${{x}^{(0)}} = 4$ the [iterates](optimization-newton.llms.md#def-iterate), starting with ${{x}^{(0)}}$ itself, are $4$, $-8$, $92.8$ and $-1.6\times 10^{5}$, which grow in [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) at every step shown. Both of these starts are far from $0$, where the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is large and so the step $s\frac{\partial}{\partial x} f(x)$ is long. From ${{x}^{(0)}} = 3$ that step is $96\,s$ long, so the first step stays on the positive side of $0$ only when $s$ is below $0.03125$. So the basin of $1$ depends on $s$, and with $s= 0.05$ the basin is not a half-line.

> **NOTE:**
>
> Show code
>
> ``` downlit
> # Uses basin_step_bs and basin_starts_bs from the example above.
> basin_runs_bf <- matrix(0, nrow = 31, ncol = 6)
> basin_runs_bf[1, ] <- basin_starts_bs[1:6]
> for (i in 1:30) {
>   basin_prev_bf <- basin_runs_bf[i, ]
>   basin_slope_bf <- 4 * basin_prev_bf^3 - 4 * basin_prev_bf
>   basin_runs_bf[i + 1, ] <- basin_prev_bf - basin_step_bs * basin_slope_bf
> }
> basin_side_bf <- ifelse(
>   basin_starts_bs[1:6] > 0, "start above 0", "start below 0"
> )
> basin_x_bf <- as.vector(basin_runs_bf)
> basin_side_all_bf <- rep(basin_side_bf, each = 31)
> basin_paths_bf <- tibble::tibble(x = basin_x_bf, side = basin_side_all_bf)
> basin_paths_bf$cost <- basin_paths_bf$x^4 - 2 * basin_paths_bf$x^2
> basin_grid_bf <- seq(-1.6, 1.6, length.out = 321)
> basin_curve_bf <- tibble::tibble(
>   x = basin_grid_bf, cost = basin_grid_bf^4 - 2 * basin_grid_bf^2
> )
> basin_colours_bf <- c("start above 0" = "#0072B2", "start below 0" = "#D55E00")
> ggplot2::ggplot(basin_curve_bf, ggplot2::aes(x, cost)) +
>   ggplot2::geom_line(colour = "grey60") +
>   ggplot2::geom_point(
>     data = basin_paths_bf,
>     ggplot2::aes(colour = side, shape = side), alpha = 0.7
>   ) +
>   ggplot2::scale_colour_manual(values = basin_colours_bf) +
>   ggplot2::labs(x = "x", y = "f(x)", colour = NULL, shape = NULL) +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> def basin_cost_bf(x):
>     return x ** 4 - 2 * x ** 2
>
> fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> grid_bf = np.linspace(-1.6, 1.6, 321)
> ax.plot(grid_bf, basin_cost_bf(grid_bf), color="grey")
> #> [<matplotlib.lines.Line2D object at 0x7f4e2fc96fd0>]
> for start in sorted(basin_starts_bs[:6], reverse=True):
>     x = [start]
>     for _ in range(30):
>         x.append(basin_next_bs(x[-1]))
>     x = np.array(x)
>     above = start > 0
>     ax.plot(x, basin_cost_bf(x), linestyle="", alpha=0.7,
>             color="#0072B2" if above else "#D55E00",
>             marker="o" if above else "^",
>             label=("start above 0" if above else "start below 0")
>             if abs(start) == 0.1 else None)
> #> [<matplotlib.lines.Line2D object at 0x7f4e2fc97110>]
> #> [<matplotlib.lines.Line2D object at 0x7f4e2fc97250>]
> #> [<matplotlib.lines.Line2D object at 0x7f4e2fc97390>]
> #> [<matplotlib.lines.Line2D object at 0x7f4e2fc974d0>]
> #> [<matplotlib.lines.Line2D object at 0x7f4e2fc97610>]
> #> [<matplotlib.lines.Line2D object at 0x7f4e2fc97750>]
> ax.set_xlabel("x")
> #> Text(0.5, 0, 'x')
> ax.set_ylabel("f(x)")
> #> Text(0, 0.5, 'f(x)')
> fig.legend(loc="outside lower center", ncol=2)
> #> <matplotlib.legend.Legend object at 0x7f4e2fc97890>
> plt.show()
> ```
>
> ## R
>
> [![Plot of the double-well function x to the fourth minus 2 x squared for x from -1.6 to 1.6, a grey W-shaped curve with minima of -1 at x of -1 and 1 and a local maximum of 0 at x of 0. Points mark the gradient descent iterates from six starting values, three positive and three negative. Positive starts, drawn as blue circles, slide down the right well to 1. Negative starts, drawn as orange triangles, slide down the left well to -1.](optimization-gradient-descent_files/figure-html/basin-iterates-r-1.png)](optimization-gradient-descent_files/figure-html/basin-iterates-r-1.png "Figure 7: Gradient descent with step length 0.05 on the double-well function of Example 11, from six starting points between -1.5 and 1.5. Each run settles at the local minimizer on its own side of the local maximizer at 0.")
>
> ## Python
>
> [![Plot of the double-well function x to the fourth minus 2 x squared for x from -1.6 to 1.6, a grey W-shaped curve with minima of -1 at x of -1 and 1 and a local maximum of 0 at x of 0. Points mark the gradient descent iterates from six starting values, three positive and three negative. Positive starts, drawn as blue circles, slide down the right well to 1. Negative starts, drawn as orange triangles, slide down the left well to -1.](optimization-gradient-descent_files/figure-html/basin-iterates-python-1.png)](optimization-gradient-descent_files/figure-html/basin-iterates-python-1.png "Figure 7: Gradient descent with step length 0.05 on the double-well function of Example 11, from six starting points between -1.5 and 1.5. Each run settles at the local minimizer on its own side of the local maximizer at 0.")
>
> Figure 7: [Gradient descent](#def-gradient-descent) with [step length](#def-gradient-descent) $0.05$ on the double-well [function](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Example 11](#exm-basin-of-attraction), from six starting points between $-1.5$ and $1.5$. Each run settles at the [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) on its own side of the [local maximizer](optimization-optimality.llms.md#def-local-maximizer) at $0$.

> **NOTE:**
>
> **Proposition 1 (Divergence of gradient descent on the double-well function)** Let $f(x) = x^4 - 2x^2$, and run [gradient descent](#def-gradient-descent) with a fixed [step length](#def-gradient-descent) $s> 0$. If ${{x}^{(0)}}$ satisfies
>
> $${{x}^{(0)}}^2 > 1 + \frac{1}{2s},$$
>
> then $\mathopen{}\left|{{x}^{(t)}}\right|\mathclose{} \to \infty$ as $t \to \infty$.

> **NOTE:**
>
> *Proof*. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $\frac{\partial}{\partial x} f(x) = 4x^3 - 4x$, so one step of [gradient descent](#def-gradient-descent) gives
>
> $$\begin{aligned}
> {{x}^{(t+1)}}
> &= {{x}^{(t)}} - s\,\mathopen{}\left(4 {{x}^{(t)}}^3 - 4 {{x}^{(t)}}\right)\mathclose{}
> && \text{(gradient descent step)}
> \\
> &= -{{x}^{(t)}}\,\mathopen{}\left(4s{{x}^{(t)}}^2 - 4s- 1\right)\mathclose{}.
> && \text{(factor out } -{{x}^{(t)}} \text{)}
> \end{aligned}$$
>
> Write $m(x) \stackrel{\text{def}}{=}4sx^2 - 4s- 1$. Then $\mathopen{}\left|{{x}^{(t+1)}}\right|\mathclose{} = \mathopen{}\left|{{x}^{(t)}}\right|\mathclose{}\, m({{x}^{(t)}})$ whenever $m({{x}^{(t)}}) \ge 0$. Now $m(x) > 1$ exactly when $x^2 > 1 + 1 / (2s)$, and $m(x)$ increases with $x^2$. So if ${{x}^{(t)}}$ satisfies the condition, then $\mathopen{}\left|{{x}^{(t+1)}}\right|\mathclose{} > \mathopen{}\left|{{x}^{(t)}}\right|\mathclose{}$, and ${{x}^{(t+1)}}$ satisfies it too. By [induction](https://morrison-lab.github.io/mcs/proof-writing.html#def-proof-by-induction) on $t$, every [iterate](optimization-newton.llms.md#def-iterate) satisfies it. Since $\mathopen{}\left|{{x}^{(t)}}\right|\mathclose{}$ increases at every step, ${{x}^{(t)}}^2 \ge {{x}^{(0)}}^2$, and so $m({{x}^{(t)}}) \ge m({{x}^{(0)}}) > 1$. Hence $\mathopen{}\left|{{x}^{(t)}}\right|\mathclose{} \ge m({{x}^{(0)}})^t \mathopen{}\left|{{x}^{(0)}}\right|\mathclose{}$, which tends to $\infty$.

> **NOTE:**
>
> **Corollary 1 (Basins of the double-well function are bounded)** Let $f(x) = x^4 - 2x^2$, and run [gradient descent](#def-gradient-descent) with a fixed [step length](#def-gradient-descent) $s> 0$. Every start ${{x}^{(0)}}$ in the [basin of attraction](#def-basin-of-attraction) of a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) of $f$ satisfies
>
> $${{x}^{(0)}}^2 \le 1 + \frac{1}{2s}.$$

> **NOTE:**
>
> *Proof*. The [iterates](optimization-newton.llms.md#def-iterate) from a start in the basin [converge](optimization-newton.llms.md#def-vector-sequence-limit) to a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), so they do not [diverge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-diverges-to-infinity) $\infty$. By [Proposition 1](#prp-double-well-divergence), the start therefore does not satisfy ${{x}^{(0)}}^2 > 1 + 1 / (2s)$.

> **NOTE:**
>
> **Example 12 (Divergent starts on the double-well function for three step lengths)** For $f(x) = x^4 - 2x^2$, [Proposition 1](#prp-double-well-divergence) says that [gradient descent](#def-gradient-descent) [diverges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-diverges-to-infinity) $\infty$ from every start with $\mathopen{}\left|{{x}^{(0)}}\right|\mathclose{}$ above $\sqrt{1 + 1 / (2s)}$. This [bound](https://morrison-lab.github.io/mcs/sets.html#def-bound) is $7.14$ for $s= 0.01$, $3.32$ for $s= 0.05$, and $2.45$ for $s= 0.1$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $4x^3 - 4x$ is unbounded, as is the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $12x^2 - 4$, so the step $s\frac{\partial}{\partial x} f(x)$ grows without bound with $x$, and a far start overshoots. By [Proposition 1](#prp-double-well-divergence), every fixed [step length](#def-gradient-descent) fails to [converge](optimization-newton.llms.md#def-vector-sequence-limit) from some starts. A larger step length lowers the bound, so more starts are guaranteed to diverge. By [Corollary 1](#cor-double-well-basin-bound), each [basin of attraction](#def-basin-of-attraction) lies within the same [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval), which narrows as $s$ grows. In the earlier [basin example](#exm-basin-of-attraction), $s= 0.05$, and the start $4$ lies above the bound $3.32$, which is why its [iterates](optimization-newton.llms.md#def-iterate) grow. [Figure 8](#fig-double-well-divergence) shows the three bounds.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > dwf_step_fg <- c(0.01, 0.05, 0.1)
> > dwf_cut_fg <- sqrt(1 + 1 / (2 * dwf_step_fg))
> > dwf_level_fg <- factor(dwf_step_fg)
> > dwf_bars_fg <- tibble::tibble(step = dwf_level_fg, cut = dwf_cut_fg)
> > dwf_aes_fg <- ggplot2::aes(y = step)
> > dwf_mid_fg <- ggplot2::aes(x = -cut, xend = cut, yend = step)
> > dwf_left_fg <- ggplot2::aes(x = -8, xend = -cut, yend = step)
> > dwf_right_fg <- ggplot2::aes(x = cut, xend = 8, yend = step)
> > dwf_bars_fg |>
> >   ggplot2::ggplot() +
> >   dwf_aes_fg +
> >   ggplot2::geom_segment(dwf_mid_fg, colour = "#0072B2", linewidth = 4) +
> >   ggplot2::geom_segment(dwf_left_fg, colour = "#D55E00", linewidth = 4) +
> >   ggplot2::geom_segment(dwf_right_fg, colour = "#D55E00", linewidth = 4) +
> >   ggplot2::geom_vline(xintercept = 4, linetype = "dotted") +
> >   ggplot2::labs(x = "starting point", y = "step length")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > dwf_step_py = [0.01, 0.05, 0.1]
> > fig, ax = plt.subplots(figsize=(6, 3), layout="constrained")
> > for dwf_i_py, dwf_s_py in enumerate(dwf_step_py):
> >     dwf_cut_py = np.sqrt(1 + 1 / (2 * dwf_s_py))
> >     ax.plot([-dwf_cut_py, dwf_cut_py], [dwf_i_py] * 2, color="#0072B2",
> >             lw=8, solid_capstyle="butt")
> >     ax.plot([-8, -dwf_cut_py], [dwf_i_py] * 2, color="#D55E00", lw=8,
> >             solid_capstyle="butt")
> >     ax.plot([dwf_cut_py, 8], [dwf_i_py] * 2, color="#D55E00", lw=8,
> >             solid_capstyle="butt")
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fc19bd0>]
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fc1a210>]
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fc1a850>]
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fc1a710>]
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fc1a5d0>]
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fc1a490>]
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fc1a350>]
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fd5a490>]
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fd5afd0>]
> > ax.axvline(4, linestyle=":", color="black")
> > #> <matplotlib.lines.Line2D object at 0x7f4e2fd5b610>
> > ax.set_yticks(range(3), [str(s) for s in dwf_step_py])
> > #> [<matplotlib.axis.YTick object at 0x7f4e2fc18a50>, <matplotlib.axis.YTick object at 0x7f4e2fd5b390>, <matplotlib.axis.YTick object at 0x7f4e2fd5bc50>]
> > ax.set_xlabel("starting point")
> > #> Text(0.5, 0, 'starting point')
> > ax.set_ylabel("step length")
> > #> Text(0, 0.5, 'step length')
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Three horizontal bars on a number line from -8 to 8, one for each step length 0.01, 0.05 and 0.1. Each bar has a blue middle part, where the result gives no guarantee, and vermilion end parts beyond plus and minus the bound, where divergence is guaranteed. The bound is about 7.1 for 0.01, 3.3 for 0.05 and 2.5 for 0.1, so the vermilion parts grow as the step length grows. A vertical dotted line at 4 lies in the vermilion part for 0.05 and 0.1 and in the blue part for 0.01.](optimization-gradient-descent_files/figure-html/double-well-divergence-fig-r-1.png)](optimization-gradient-descent_files/figure-html/double-well-divergence-fig-r-1.png "Figure 8: For each step length, the vermilion parts mark the starting points x with \mathopen{}\left|x\right|\mathclose{} > \sqrt{1 + 1 / (2s)}, from which Proposition 1 guarantees divergence; the blue part is the rest, where it gives no guarantee. The dotted line is the start 4 of the earlier basin example.")
> >
> > ## Python
> >
> > [![Three horizontal bars on a number line from -8 to 8, one for each step length 0.01, 0.05 and 0.1. Each bar has a blue middle part, where the result gives no guarantee, and vermilion end parts beyond plus and minus the bound, where divergence is guaranteed. The bound is about 7.1 for 0.01, 3.3 for 0.05 and 2.5 for 0.1, so the vermilion parts grow as the step length grows. A vertical dotted line at 4 lies in the vermilion part for 0.05 and 0.1 and in the blue part for 0.01.](optimization-gradient-descent_files/figure-html/double-well-divergence-fig-python-1.png)](optimization-gradient-descent_files/figure-html/double-well-divergence-fig-python-1.png "Figure 8: For each step length, the vermilion parts mark the starting points x with \mathopen{}\left|x\right|\mathclose{} > \sqrt{1 + 1 / (2s)}, from which Proposition 1 guarantees divergence; the blue part is the rest, where it gives no guarantee. The dotted line is the start 4 of the earlier basin example.")
> >
> > Figure 8: For each [step length](#def-gradient-descent), the vermilion parts mark the starting points $x$ with $\mathopen{}\left|x\right|\mathclose{} > \sqrt{1 + 1 / (2s)}$, from which [Proposition 1](#prp-double-well-divergence) guarantees divergence; the blue part is the rest, where it gives no guarantee. The dotted line is the start $4$ of the earlier [basin example](#exm-basin-of-attraction).

> **NOTE:**
>
> **Definition 10 (Plateau)** Let $f : \mathbb{R}^p \to \mathbb{R}$ be a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) with a [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) at every point of a region, and let $\epsilon > 0$ be a tolerance. The region is a **plateau** of $f$ if the [Euclidean norm](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-norm) of the gradient satisfies
>
> $$0 < \mathopen{}\left\lVert\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{} < \epsilon$$
>
> at every point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ of the region. The function is then nearly flat on the region, and the region contains no [stationary point](optimization-optimality.llms.md#def-stationary-point).

> **NOTE:**
>
> **Example 13 (A cost with no stationary point)**  
>
> Let $f(x) = \log\mathopen{}\left(1 + \text{e}^{-x}\right)\mathclose{}$. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $\frac{\partial}{\partial x} f(x) = -1 / (1 + \text{e}^{x})$, which is negative for every $x$, so $f$ has no [stationary point](optimization-optimality.llms.md#def-stationary-point) at all.
>
> At $x = 0$ the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) has size $0.5$. At $x = 10$ it has size $4.54\times 10^{-5}$, which is small but not zero. A step of [gradient descent](#def-gradient-descent) subtracts the gradient times the [step length](#def-gradient-descent). The gradient is negative, so the [iterates](optimization-newton.llms.md#def-iterate) keep moving to the right, more and more slowly. With tolerance $\epsilon = 10^{-4}$, the region $x \ge 10$ is a plateau ([Definition 10](#def-plateau)). A run that enters this plateau has not converged; the run has only slowed down.

> **NOTE:**
>
> Show code
>
> ``` downlit
> plateau_grid_pf <- seq(-5, 15, length.out = 401)
> plateau_exp_pf <- exp(plateau_grid_pf)
> plateau_size_pf <- 1 / (1 + plateau_exp_pf)
> plateau_curve_pf <- tibble::tibble(x = plateau_grid_pf, size = plateau_size_pf)
> plateau_marks_x_pf <- c(0, 10)
> plateau_marks_exp_pf <- exp(plateau_marks_x_pf)
> plateau_marks_size_pf <- 1 / (1 + plateau_marks_exp_pf)
> plateau_marks_pf <- tibble::tibble(
>   x = plateau_marks_x_pf, size = plateau_marks_size_pf
> )
> plateau_aes_pf <- ggplot2::aes(x, size)
> ggplot2::ggplot(plateau_curve_pf, plateau_aes_pf) +
>   ggplot2::geom_line(colour = "#0072B2") +
>   ggplot2::geom_point(
>     data = plateau_marks_pf, colour = "#D55E00", shape = 17, size = 3
>   ) +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(x = "x", y = "Size of the gradient (log scale)")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> plateau_grid_pf = np.linspace(-5, 15, 401)
> plateau_marks_pf = np.array([0, 10])
> fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> ax.plot(plateau_grid_pf, 1 / (1 + np.exp(plateau_grid_pf)), color="#0072B2")
> #> [<matplotlib.lines.Line2D object at 0x7f4e2fb16ad0>]
> ax.plot(plateau_marks_pf, 1 / (1 + np.exp(plateau_marks_pf)),
>         color="#D55E00", marker="^", markersize=8, linestyle="")
> #> [<matplotlib.lines.Line2D object at 0x7f4e2fb16c10>]
> ax.set_yscale("log")
> ax.set_xlabel("x")
> #> Text(0.5, 0, 'x')
> ax.set_ylabel("Size of the gradient (log scale)")
> #> Text(0, 0.5, 'Size of the gradient (log scale)')
> plt.show()
> ```
>
> ## R
>
> [![Plot of the size of the gradient of the function log of 1 plus e to the minus x, against x from -5 to 15, on a logarithmic vertical axis. A solid blue curve falls from about 0.99 at x of -5 to about 0.0000003 at x of 15. It is always positive and never reaches 0. Two vermilion triangles mark x of 0, where the size is 0.5, and x of 10, where it is about 0.00005.](optimization-gradient-descent_files/figure-html/plateau-size-r-1.png)](optimization-gradient-descent_files/figure-html/plateau-size-r-1.png "Figure 9: The size of the gradient of the function in Example 13, with x = 0 and x = 10 marked. The size shrinks toward 0 as x grows but is never 0, which is why descent slows down on a plateau without stopping at a stationary point.")
>
> ## Python
>
> [![Plot of the size of the gradient of the function log of 1 plus e to the minus x, against x from -5 to 15, on a logarithmic vertical axis. A solid blue curve falls from about 0.99 at x of -5 to about 0.0000003 at x of 15. It is always positive and never reaches 0. Two vermilion triangles mark x of 0, where the size is 0.5, and x of 10, where it is about 0.00005.](optimization-gradient-descent_files/figure-html/plateau-size-python-1.png)](optimization-gradient-descent_files/figure-html/plateau-size-python-1.png "Figure 9: The size of the gradient of the function in Example 13, with x = 0 and x = 10 marked. The size shrinks toward 0 as x grows but is never 0, which is why descent slows down on a plateau without stopping at a stationary point.")
>
> Figure 9: The size of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of the [function](https://morrison-lab.github.io/mcs/functions.html#def-function) in [Example 13](#exm-plateau), with $x = 0$ and $x = 10$ marked. The size shrinks toward $0$ as $x$ grows but is never $0$, which is why descent slows down on a [plateau](#def-plateau) without stopping at a [stationary point](optimization-optimality.llms.md#def-stationary-point).

> **NOTE:**
>
> **Exercise 2 (One step where the function is steep)** Let ${f\mathopen{}\left(x\right)\mathclose{}} = \text{e}^{-10 x} + x^2$. One step of [gradient descent](#def-gradient-descent) starts from ${{x}^{(0)}} = -0.5$, with [step length](#def-gradient-descent) $s= 0.01$.
>
> Is ${f\mathopen{}\left({{x}^{(1)}}\right)\mathclose{}}$ smaller than ${f\mathopen{}\left({{x}^{(0)}}\right)\mathclose{}}$?

> **NOTE:**
>
> *Solution 2*. No: the step makes $f$ larger. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is
>
> $$\frac{\partial}{\partial x} {f\mathopen{}\left(x\right)\mathclose{}} = -10 \text{e}^{-10 x} + 2x,
> \tag{7}$$
>
> which is $-1485.1$ at $x= -0.5$. So the step lands at
>
> $$\begin{aligned}
> {{x}^{(1)}}
> &= {{x}^{(0)}} - s\left.{\frac{\partial}{\partial x} {f\mathopen{}\left(x\right)\mathclose{}}}\right|_{x= {{x}^{(0)}}}
> && \text{(}\href{#def-gradient-descent}{\text{Definition~1}}\text{)}
> \\
> &\approx -0.5 - 0.01 \times \mathopen{}\left(-1485.1\right)\mathclose{}
> && \text{(}\href{#eq-cliff-derivative}{\text{Equation~7}}\text{)}
> \\
> &\approx 14.35.
> && \text{(arithmetic)}
> \end{aligned}
> \tag{8}$$
>
> The value of $f$ rises from ${f\mathopen{}\left({{x}^{(0)}}\right)\mathclose{}} \approx 148.7$ to ${f\mathopen{}\left({{x}^{(1)}}\right)\mathclose{}} \approx 206$ ([Figure 10](#fig-cliff-step)). The [step length](#def-gradient-descent) is small, but the derivative is so large that the step passes the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) and climbs the other side.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > cliff_x_cs <- seq(-0.52, 15, length.out = 2001)
> > cliff_exp_cs <- exp(-10 * cliff_x_cs)
> > cliff_curve_cs <- tibble::tibble(
> >   x = cliff_x_cs,
> >   f = cliff_exp_cs + cliff_x_cs^2
> > )
> > cliff_pts_x_cs <- c(-0.5, 0)
> > cliff_pts_x_cs[2] <- -0.5 + 0.01 * (10 * exp(5) + 1)
> > cliff_pts_exp_cs <- exp(-10 * cliff_pts_x_cs)
> > cliff_names_cs <- c("start", "next iterate")
> > cliff_pts_cs <- tibble::tibble(
> >   x = cliff_pts_x_cs,
> >   f = cliff_pts_exp_cs + cliff_pts_x_cs^2,
> >   name = cliff_names_cs
> > )
> > cliff_aes_cs <- ggplot2::aes(x, f)
> > cliff_pt_aes_cs <- ggplot2::aes(colour = name, shape = name)
> > cliff_colours_cs <- c("start" = "#0072B2", "next iterate" = "#D55E00")
> > cliff_shapes_cs <- c("start" = 16, "next iterate" = 17)
> > cliff_unit_cs <- grid::unit(3, "mm")
> > cliff_arrow_cs <- grid::arrow(length = cliff_unit_cs)
> > ggplot2::ggplot(cliff_curve_cs, cliff_aes_cs) +
> >   ggplot2::geom_line(colour = "grey40") +
> >   ggplot2::geom_path(
> >     data = cliff_pts_cs, linetype = "dashed", arrow = cliff_arrow_cs
> >   ) +
> >   ggplot2::geom_point(cliff_pt_aes_cs, data = cliff_pts_cs, size = 3) +
> >   ggplot2::scale_colour_manual(values = cliff_colours_cs) +
> >   ggplot2::scale_shape_manual(values = cliff_shapes_cs) +
> >   ggplot2::labs(
> >     x = "input, x", y = "function value, f(x)",
> >     colour = NULL, shape = NULL
> >   ) +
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
> > def cliff_f_cs(x):
> >     return np.exp(-10 * x) + x**2
> >
> >
> > cliff_x_cs = np.linspace(-0.52, 15, 2001)
> > cliff_start_cs = -0.5
> > cliff_next_cs = cliff_start_cs + 0.01 * (10 * np.exp(5) + 1)
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.plot(cliff_x_cs, cliff_f_cs(cliff_x_cs), color="grey")
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fcf20d0>]
> > ax.annotate("", xy=(cliff_next_cs, cliff_f_cs(cliff_next_cs)),
> >             xytext=(cliff_start_cs, cliff_f_cs(cliff_start_cs)),
> >             arrowprops=dict(arrowstyle="->", linestyle="--"))
> > #> Text(-0.5, 148.6631591025766, '')
> > ax.plot(cliff_start_cs, cliff_f_cs(cliff_start_cs), "o", color="#0072B2",
> >         markersize=8, label="start")
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fcf1f90>]
> > ax.plot(cliff_next_cs, cliff_f_cs(cliff_next_cs), "^", color="#D55E00",
> >         markersize=8, label="next iterate")
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2fcf1e50>]
> > ax.set_xlabel("input, x")
> > #> Text(0.5, 0, 'input, x')
> > ax.set_ylabel("function value, f(x)")
> > #> Text(0, 0.5, 'function value, f(x)')
> > fig.legend(loc="outside lower center", ncol=2)
> > #> <matplotlib.legend.Legend object at 0x7f4e2fcf1d10>
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the function e to the minus 10 x plus x squared, for x from -0.52 to 15. The curve falls almost straight down from above 150 at the left edge to near 0, then rises slowly as a parabola to 225 at x of 15. A blue circle marks the start at x of -0.5, at height about 149. A dashed arrow runs from it to a vermilion triangle, the next iterate, at x of about 14.4 and height about 206.](optimization-gradient-descent_files/figure-html/cliff-step-r-1.png)](optimization-gradient-descent_files/figure-html/cliff-step-r-1.png "Figure 10: The function of Exercise 2, with the starting point and the first iterate of gradient descent. The step (dashed arrow) starts on the steep part at the left and lands higher than it began.")
> >
> > ## Python
> >
> > [![Plot of the function e to the minus 10 x plus x squared, for x from -0.52 to 15. The curve falls almost straight down from above 150 at the left edge to near 0, then rises slowly as a parabola to 225 at x of 15. A blue circle marks the start at x of -0.5, at height about 149. A dashed arrow runs from it to a vermilion triangle, the next iterate, at x of about 14.4 and height about 206.](optimization-gradient-descent_files/figure-html/cliff-step-python-1.png)](optimization-gradient-descent_files/figure-html/cliff-step-python-1.png "Figure 10: The function of Exercise 2, with the starting point and the first iterate of gradient descent. The step (dashed arrow) starts on the steep part at the left and lands higher than it began.")
> >
> > Figure 10: The [function](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Exercise 2](#exr-cliff-step), with the starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) and the first [iterate](optimization-newton.llms.md#def-iterate) of [gradient descent](#def-gradient-descent). The step (dashed arrow) starts on the steep part at the left and lands higher than it began.

> **NOTE:**
>
> **Definition 11 (Cliff, wall)** Let $f: \mathbb{R}^{p} \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative). A **cliff** (also called a **wall**) of $f$ is a region of $\mathbb{R}^{p}$ where the [Euclidean norm](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-norm) of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $f$ is much larger than in the region around it [\[5, Sec. 8.2.4\]](#ref-goodfellow2016deep), [\[6, Sec. 2.3\]](#ref-pascanu2013difficulty), [\[7\]](#ref-wiktionary_cliff), [\[8\]](#ref-wiktionary_wall).

> **NOTE:**
>
> **Example 14 (The cliff of** $\text{e}^{-10 x} + x^2$) For the function ${f\mathopen{}\left(x\right)\mathclose{}} = \text{e}^{-10 x} + x^2$ of [Exercise 2](#exr-cliff-step), the region $x< -0.2$ is a [cliff](#def-cliff). Both terms of the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) in [Equation 7](#eq-cliff-derivative) are negative there, and both grow in size as $x$ falls, so the derivative has size more than $74.3$ at every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the region. On the [interval](https://morrison-lab.github.io/mcs/sets.html#def-closed-interval) $\mathopen{}\left[0, 5\right]\mathclose{}$ to its right, the size of the derivative is at most $10$. [Figure 11](#fig-cliff) shades the region.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > cliff_x_cf <- seq(-0.5, 5, length.out = 1101)
> > cliff_curve_cf <- tibble::tibble(x = cliff_x_cf)
> > cliff_curve_cf <- dplyr::mutate(
> >   cliff_curve_cf, size = abs(-10 * exp(-10 * x) + 2 * x)
> > )
> > cliff_aes_cf <- ggplot2::aes(x, size)
> > ggplot2::ggplot(cliff_curve_cf, cliff_aes_cf) +
> >   ggplot2::annotate(
> >     "rect", xmin = -0.5, xmax = -0.2, ymin = 0, ymax = Inf,
> >     fill = "#D55E00", alpha = 0.25
> >   ) +
> >   ggplot2::geom_line(linewidth = 1) +
> >   ggplot2::labs(x = "input, x", y = "size of the derivative")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > cliff_x_cf = np.linspace(-0.5, 5, 1101)
> > cliff_size_cf = np.abs(-10 * np.exp(-10 * cliff_x_cf) + 2 * cliff_x_cf)
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.axvspan(-0.5, -0.2, color="#D55E00", alpha=0.25)
> > #> <matplotlib.patches.Rectangle object at 0x7f4e2faf8a50>
> > ax.plot(cliff_x_cf, cliff_size_cf, color="black")
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2faf8b90>]
> > ax.set_xlabel("input, x")
> > #> Text(0.5, 0, 'input, x')
> > ax.set_ylabel("size of the derivative")
> > #> Text(0, 0.5, 'size of the derivative')
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the size of the derivative against x, for x from -0.5 to 5. The curve starts near 1500 at x of -0.5, falls steeply to about 70 at x of -0.2, and stays at or below 10 from x of 0 to x of 5, which looks flat on this scale. The part of the plot left of -0.2 is shaded.](optimization-gradient-descent_files/figure-html/cliff-size-r-1.png)](optimization-gradient-descent_files/figure-html/cliff-size-r-1.png "Figure 11: The size of the derivative in Equation 7. The shaded region is the cliff.")
> >
> > ## Python
> >
> > [![Plot of the size of the derivative against x, for x from -0.5 to 5. The curve starts near 1500 at x of -0.5, falls steeply to about 70 at x of -0.2, and stays at or below 10 from x of 0 to x of 5, which looks flat on this scale. The part of the plot left of -0.2 is shaded.](optimization-gradient-descent_files/figure-html/cliff-size-python-1.png)](optimization-gradient-descent_files/figure-html/cliff-size-python-1.png "Figure 11: The size of the derivative in Equation 7. The shaded region is the cliff.")
> >
> > Figure 11: The size of the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) in [Equation 7](#eq-cliff-derivative). The shaded region is the [cliff](#def-cliff).

> **NOTE:**
>
> **Exercise 3 (Starting on the wrong side)** Let
>
> $${f\mathopen{}\left(x\right)\mathclose{}} = \frac{3}{1 + x^2} + \frac{1}{1 + \text{e}^{x}}.
> \tag{9}$$
>
> As $x\to \infty$, ${f\mathopen{}\left(x\right)\mathclose{}}$ falls toward $0$, and as $x\to -\infty$, ${f\mathopen{}\left(x\right)\mathclose{}}$ falls toward $1$.
>
> Can [gradient descent](#def-gradient-descent) from ${{x}^{(0)}} = -1$ reach a value of $f$ below $1$? Find the sign of the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $f$ on $x\le -1$ first.

> **NOTE:**
>
> *Solution 3*. No, whatever the [step lengths](#def-gradient-descent) are.
>
> Let $x\le -1$, so that $\mathopen{}\left|x\right|\mathclose{} \ge 1$ and $x= -\mathopen{}\left|x\right|\mathclose{}$. Then
>
> $$\begin{aligned}
> \frac{\partial}{\partial x} {f\mathopen{}\left(x\right)\mathclose{}}
> &= -\frac{6x}{\mathopen{}\left(1 + x^2\right)\mathclose{}^2} - \frac{\text{e}^{x}}{\mathopen{}\left(1 + \text{e}^{x}\right)\mathclose{}^2}
> && \text{(differentiate }\href{#eq-mountain-function}{\text{Equation~9}}\text{)}
> \\
> &= \frac{6\mathopen{}\left|x\right|\mathclose{}}{\mathopen{}\left(1 + \mathopen{}\left|x\right|\mathclose{}^2\right)\mathclose{}^2} - \frac{\text{e}^{-\mathopen{}\left|x\right|\mathclose{}}}{\mathopen{}\left(1 + \text{e}^{-\mathopen{}\left|x\right|\mathclose{}}\right)\mathclose{}^2}
> && \text{(} x= -\mathopen{}\left|x\right|\mathclose{} \text{)}
> \\
> &> \frac{6\mathopen{}\left|x\right|\mathclose{}}{\mathopen{}\left(1 + \mathopen{}\left|x\right|\mathclose{}^2\right)\mathclose{}^2} - \text{e}^{-\mathopen{}\left|x\right|\mathclose{}}
> && \text{(} 1 + \text{e}^{-\mathopen{}\left|x\right|\mathclose{}} > 1 \text{)}
> \\
> &\ge \frac{6\mathopen{}\left|x\right|\mathclose{}}{\mathopen{}\left(2 \mathopen{}\left|x\right|\mathclose{}^2\right)\mathclose{}^2} - \text{e}^{-\mathopen{}\left|x\right|\mathclose{}}
> && \text{(} 1 \le \mathopen{}\left|x\right|\mathclose{}^2 \text{)}
> \\
> &= \frac{1}{\mathopen{}\left|x\right|\mathclose{}^3} \mathopen{}\left(\frac{3}{2} - \mathopen{}\left|x\right|\mathclose{}^3 \text{e}^{-\mathopen{}\left|x\right|\mathclose{}}\right)\mathclose{}
> && \text{(factor out } 1 / \mathopen{}\left|x\right|\mathclose{}^3 \text{)}
> \\
> &\ge \frac{1}{\mathopen{}\left|x\right|\mathclose{}^3} \mathopen{}\left(\frac{3}{2} - 27 \text{e}^{-3}\right)\mathclose{}
> && \text{(} \mathopen{}\left|x\right|\mathclose{}^3 \text{e}^{-\mathopen{}\left|x\right|\mathclose{}} \text{ is largest at } \mathopen{}\left|x\right|\mathclose{} = 3 \text{)}
> \\
> &> 0.
> && \text{(} 27 \text{e}^{-3} \approx 1.34 \text{)}
> \end{aligned}
> \tag{10}$$
>
> [Gradient descent](#def-gradient-descent) subtracts a positive multiple of the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative), so a step from any $x\le -1$ moves left. By [induction](https://morrison-lab.github.io/mcs/proof-writing.html#def-proof-by-induction), every [iterate](optimization-newton.llms.md#def-iterate) is at most $-1$.
>
> By [Equation 10](#eq-mountain-slope), $f$ is increasing on $x\le -1$, and ${f\mathopen{}\left(x\right)\mathclose{}} \to 1$ as $x\to -\infty$, so ${f\mathopen{}\left(x\right)\mathclose{}} > 1$ at every $x\le -1$. No iterate reaches a value below $1$.
>
> [Figure 12](#fig-mountain-side) shows the first 30 steps with step length $s= 0.5$. After 1000 steps the iterate is $-10.3$, where $f$ is about $1.028$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > mtn_steps_mf <- 30
> > mtn_x_mf <- numeric(mtn_steps_mf + 1)
> > mtn_x_mf[1] <- -1
> > for (i in 1:mtn_steps_mf) {
> >   mtn_now_mf <- mtn_x_mf[i]
> >   mtn_exp_mf <- exp(mtn_now_mf)
> >   mtn_slope_mf <- -6 * mtn_now_mf / (1 + mtn_now_mf^2)^2
> >   mtn_slope_mf <- mtn_slope_mf - mtn_exp_mf / (1 + mtn_exp_mf)^2
> >   mtn_x_mf[i + 1] <- mtn_now_mf - 0.5 * mtn_slope_mf
> > }
> > mtn_later_mf <- rep("later iterates", mtn_steps_mf)
> > mtn_name_mf <- c("start", mtn_later_mf)
> > mtn_pts_mf <- tibble::tibble(x = mtn_x_mf, name = mtn_name_mf)
> > mtn_pts_mf <- dplyr::mutate(mtn_pts_mf, f = 3 / (1 + x^2) + 1 / (1 + exp(x)))
> > mtn_grid_mf <- seq(-8, 8, length.out = 801)
> > mtn_curve_mf <- tibble::tibble(x = mtn_grid_mf)
> > mtn_curve_mf <- dplyr::mutate(
> >   mtn_curve_mf, f = 3 / (1 + x^2) + 1 / (1 + exp(x))
> > )
> > mtn_aes_mf <- ggplot2::aes(x, f)
> > mtn_pt_aes_mf <- ggplot2::aes(colour = name, shape = name)
> > mtn_colours_mf <- c("start" = "#0072B2", "later iterates" = "#D55E00")
> > mtn_shapes_mf <- c("start" = 16, "later iterates" = 17)
> > ggplot2::ggplot(mtn_curve_mf, mtn_aes_mf) +
> >   ggplot2::geom_line(colour = "grey40") +
> >   ggplot2::geom_hline(yintercept = 1, linetype = "dashed") +
> >   ggplot2::geom_point(mtn_pt_aes_mf, data = mtn_pts_mf, size = 2) +
> >   ggplot2::scale_colour_manual(values = mtn_colours_mf) +
> >   ggplot2::scale_shape_manual(values = mtn_shapes_mf) +
> >   ggplot2::labs(
> >     x = "input, x", y = "function value, f(x)",
> >     colour = NULL, shape = NULL
> >   ) +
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
> > def mtn_f_mf(x):
> >     return 3 / (1 + x**2) + 1 / (1 + np.exp(x))
> >
> >
> > def mtn_slope_mf(x):
> >     return -6 * x / (1 + x**2) ** 2 - np.exp(x) / (1 + np.exp(x)) ** 2
> >
> >
> > mtn_x_mf = [-1.0]
> > for _ in range(30):
> >     mtn_x_mf.append(mtn_x_mf[-1] - 0.5 * mtn_slope_mf(mtn_x_mf[-1]))
> > mtn_x_mf = np.array(mtn_x_mf)
> > mtn_grid_mf = np.linspace(-8, 8, 801)
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.plot(mtn_grid_mf, mtn_f_mf(mtn_grid_mf), color="grey")
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2f94b9d0>]
> > ax.axhline(1, color="black", linestyle="--")
> > #> <matplotlib.lines.Line2D object at 0x7f4e2f94bb10>
> > ax.plot(mtn_x_mf[1:], mtn_f_mf(mtn_x_mf[1:]), "^", color="#D55E00",
> >         label="later iterates")
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2f94bc50>]
> > ax.plot(mtn_x_mf[0], mtn_f_mf(mtn_x_mf[0]), "o", color="#0072B2",
> >         label="start")
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2f94bd90>]
> > ax.set_xlabel("input, x")
> > #> Text(0.5, 0, 'input, x')
> > ax.set_ylabel("function value, f(x)")
> > #> Text(0, 0.5, 'function value, f(x)')
> > fig.legend(loc="outside lower center", ncol=2)
> > #> <matplotlib.legend.Legend object at 0x7f4e2f94bed0>
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the function 3 over 1 plus x squared, plus 1 over 1 plus e to the x, for x from -8 to 8. The curve has one peak, of height about 3.5, just left of 0. It falls toward 0 on the right and toward a dashed horizontal line at height 1 on the left. A blue circle marks the start at x of -1, on the left side of the peak. Vermilion triangles mark the 30 iterates after it, which move left and get closer together, and stay above the dashed line.](optimization-gradient-descent_files/figure-html/mountain-side-r-1.png)](optimization-gradient-descent_files/figure-html/mountain-side-r-1.png "Figure 12: The function of Equation 9, with the starting point and the first 30 later iterates of gradient descent from -1 with step length 0.5. The dashed line is at height 1.")
> >
> > ## Python
> >
> > [![Plot of the function 3 over 1 plus x squared, plus 1 over 1 plus e to the x, for x from -8 to 8. The curve has one peak, of height about 3.5, just left of 0. It falls toward 0 on the right and toward a dashed horizontal line at height 1 on the left. A blue circle marks the start at x of -1, on the left side of the peak. Vermilion triangles mark the 30 iterates after it, which move left and get closer together, and stay above the dashed line.](optimization-gradient-descent_files/figure-html/mountain-side-python-1.png)](optimization-gradient-descent_files/figure-html/mountain-side-python-1.png "Figure 12: The function of Equation 9, with the starting point and the first 30 later iterates of gradient descent from -1 with step length 0.5. The dashed line is at height 1.")
> >
> > Figure 12: The [function](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Equation 9](#eq-mountain-function), with the starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) and the first 30 later [iterates](optimization-newton.llms.md#def-iterate) of [gradient descent](#def-gradient-descent) from $-1$ with [step length](#def-gradient-descent) $0.5$. The dashed line is at height $1$.

> **NOTE:**
>
> **Definition 12 (Mountain)** Let $f: \mathbb{R}^{p} \to \mathbb{R}$ be a [function](https://morrison-lab.github.io/mcs/functions.html#def-function). A **mountain** of $f$ is a region of $\mathbb{R}^{p}$ where the values of $f$ are much larger than in the regions around it [\[5, Sec. 8.2.7\]](#ref-goodfellow2016deep), [\[9\]](#ref-wiktionary_mountain).

> **NOTE:**
>
> **Example 15 (A mountain between two low regions)** For the function $f$ of [Equation 9](#eq-mountain-function), the [interval](https://morrison-lab.github.io/mcs/sets.html#def-closed-interval) $\mathopen{}\left[-1, 1\right]\mathclose{}$ is a [mountain](#def-mountain). Each term of ${f\mathopen{}\left(x\right)\mathclose{}}$ is at least its value at $x= 1$ on that interval, so ${f\mathopen{}\left(x\right)\mathclose{}} \ge {f\mathopen{}\left(1\right)\mathclose{}} \approx 1.77$ there. Where $\mathopen{}\left|x\right|\mathclose{} \ge 5$, the first term is at most $3 / 26$ and the second is less than $1$, so ${f\mathopen{}\left(x\right)\mathclose{}} < 1.12$.
>
> The mountain separates the low values on its left from the smaller ones on its right. The values on its left stay above $1$. By [Solution 3](#sol-mountain-side), [gradient descent](#def-gradient-descent) from $x= -1$ never crosses it. [Figure 13](#fig-mountain) shades the interval.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > mtn_x_mr <- seq(-8, 8, length.out = 801)
> > mtn_curve_mr <- tibble::tibble(x = mtn_x_mr)
> > mtn_curve_mr <- dplyr::mutate(
> >   mtn_curve_mr, f = 3 / (1 + x^2) + 1 / (1 + exp(x))
> > )
> > mtn_aes_mr <- ggplot2::aes(x, f)
> > ggplot2::ggplot(mtn_curve_mr, mtn_aes_mr) +
> >   ggplot2::annotate(
> >     "rect", xmin = -1, xmax = 1, ymin = 0, ymax = Inf,
> >     fill = "#D55E00", alpha = 0.25
> >   ) +
> >   ggplot2::geom_line(linewidth = 1) +
> >   ggplot2::labs(x = "input, x", y = "function value, f(x)")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > mtn_x_mr = np.linspace(-8, 8, 801)
> > mtn_f_mr = 3 / (1 + mtn_x_mr**2) + 1 / (1 + np.exp(mtn_x_mr))
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.axvspan(-1, 1, color="#D55E00", alpha=0.25)
> > #> <matplotlib.patches.Rectangle object at 0x7f4e2f8316d0>
> > ax.plot(mtn_x_mr, mtn_f_mr, color="black")
> > #> [<matplotlib.lines.Line2D object at 0x7f4e2f831810>]
> > ax.set_xlabel("input, x")
> > #> Text(0.5, 0, 'input, x')
> > ax.set_ylabel("function value, f(x)")
> > #> Text(0, 0.5, 'function value, f(x)')
> > ax.set_ylim(bottom=0)
> > #> (0.0, 3.6781421915279586)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the function 3 over 1 plus x squared, plus 1 over 1 plus e to the x, for x from -8 to 8. The curve has one peak, of height about 3.5, just left of 0. The interval from -1 to 1, under the peak, is shaded, and the curve is above 1.7 on it. The curve falls toward 1 on the left and toward 0 on the right.](optimization-gradient-descent_files/figure-html/mountain-region-r-1.png)](optimization-gradient-descent_files/figure-html/mountain-region-r-1.png "Figure 13: The function of Equation 9, which has one peak between two regions of smaller values. The shaded interval is the mountain.")
> >
> > ## Python
> >
> > [![Plot of the function 3 over 1 plus x squared, plus 1 over 1 plus e to the x, for x from -8 to 8. The curve has one peak, of height about 3.5, just left of 0. The interval from -1 to 1, under the peak, is shaded, and the curve is above 1.7 on it. The curve falls toward 1 on the left and toward 0 on the right.](optimization-gradient-descent_files/figure-html/mountain-region-python-1.png)](optimization-gradient-descent_files/figure-html/mountain-region-python-1.png "Figure 13: The function of Equation 9, which has one peak between two regions of smaller values. The shaded interval is the mountain.")
> >
> > Figure 13: The [function](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Equation 9](#eq-mountain-function), which has one peak between two regions of smaller values. The shaded [interval](https://morrison-lab.github.io/mcs/sets.html#def-closed-interval) is the [mountain](#def-mountain).

# Definitions on this page

- [Definition 1 (Gradient descent)](#def-gradient-descent)
- [Definition 2 (Gradient ascent)](#def-gradient-ascent)
- [Definition 3 (Line search)](#def-line-search)
- [Definition 4 (Exact line search)](#def-exact-line-search)
- [Definition 5 (Descent direction)](#def-descent-direction)
- [Definition 6 (Gradient flow)](#def-gradient-flow)
- [Definition 7 (Relative change stopping criterion)](#def-relative-change-stopping-criterion)
- [Definition 8 (Rosenbrock function)](#def-rosenbrock-function)
- [Definition 9 (Basin of attraction)](#def-basin-of-attraction)
- [Definition 10 (Plateau)](#def-plateau)
- [Definition 11 (Cliff, wall)](#def-cliff)
- [Definition 12 (Mountain)](#def-mountain)

Back to top

## References

\[1\]

Wikipedia contributors, “Gradient descent — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Gradient_descent>

\[2\]

Wikipedia contributors, “Line search — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Line_search>

\[3\]

Wikipedia contributors, “Rosenbrock function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Rosenbrock_function>

\[4\]

Wikipedia contributors, “Attractor — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Attractor>

\[5\]

I. Goodfellow, Y. Bengio, and A. Courville, *Deep learning*. MIT Press, 2016. Available: <https://www.deeplearningbook.org/>

\[6\]

R. Pascanu, T. Mikolov, and Y. Bengio, “On the difficulty of training recurrent neural networks,” in *Proceedings of the 30th international conference on machine learning*, 2013, pp. 1310–1318. Available: <https://arxiv.org/abs/1211.5063>

\[7\]

Wiktionary contributors, “Cliff — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/cliff>

\[8\]

Wiktionary contributors, “Wall — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/wall>

\[9\]

Wiktionary contributors, “Mountain — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/mountain>
