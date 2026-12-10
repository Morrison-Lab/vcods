# Gradient Descent

Code

Published

Last modified: 2026-12-10 13:35:42 (PST)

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

# 2 Following the gradient flow

> **NOTE:**
>
> **Definition 6 (Gradient flow)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative). A **gradient flow** of $f$ is a [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) curve $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}: [0, \infty) \to \mathbb{R}^p$ that satisfies
>
> $$\frac{d \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)}{d t} = -\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}(t)).$$

> **NOTE:**
>
> **Example 7 (Gradient descent follows the gradient flow)** Let $f(x) = \tfrac{1}{2} x^2$ on $\mathbb{R}$, so $\frac{\partial}{\partial x} f(x) = x$. The gradient flow ([Definition 6](#def-gradient-flow)) from $x(0) = x_0$ solves $\frac{d x(t)}{d t} = -x(t)$, whose solution is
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
> **Example 8 (Stopping a descent on** $f(x) = x^2 + 1$) Let $f(x) = x^2 + 1$. Run [gradient descent](#def-gradient-descent) on $f$ from ${{x}^{(0)}} = 2$ with [step length](#def-gradient-descent) $s= 0.25$, and stop at tolerance $\epsilon = 0.01$. Each step [maps](https://morrison-lab.github.io/mcs/functions.html#def-function) $x$ to $x - 0.25 \cdot 2x = x/2$:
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
> **Example 9 (Values of the Rosenbrock function)** We evaluate the [Rosenbrock function](#def-rosenbrock-function) at the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $(1, 1)$, at the origin, and at the standard starting point $(-1.2, 1)$. Then we evaluate it along the curve $x_2 = x_1^2$, which is the floor of a narrow, curved valley.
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
> [![Contour plot of the Rosenbrock function over first coordinates from -2 to 2 and second coordinates from -1 to 3. The contours are nested curved bands around a narrow parabola-shaped valley along the dashed curve x2 equals x1 squared, with steep walls on both sides. Three marked points, each with its own colour and shape: the minimizer at (1, 1) on the valley floor, a blue circle, the origin on the valley floor, a green square, and the standard starting point (-1.2, 1), an orange triangle, on the left, just outside the dashed curve.](optimization-gradient-descent_files/figure-html/rosenbrock-contours-r-1.png)](optimization-gradient-descent_files/figure-html/rosenbrock-contours-r-1.png "Figure 4: Level curves of the Rosenbrock function, with the curve x_2 = x_1^2 (dashed) along the floor of the valley. The minimizer, the origin and the starting point are marked.")
>
> ## Python
>
> [![Contour plot of the Rosenbrock function over first coordinates from -2 to 2 and second coordinates from -1 to 3. The contours are nested curved bands around a narrow parabola-shaped valley along the dashed curve x2 equals x1 squared, with steep walls on both sides. Three marked points, each with its own colour and shape: the minimizer at (1, 1) on the valley floor, a blue circle, the origin on the valley floor, a green square, and the standard starting point (-1.2, 1), an orange triangle, on the left, just outside the dashed curve.](optimization-gradient-descent_files/figure-html/rosenbrock-contours-python-1.png)](optimization-gradient-descent_files/figure-html/rosenbrock-contours-python-1.png "Figure 4: Level curves of the Rosenbrock function, with the curve x_2 = x_1^2 (dashed) along the floor of the valley. The minimizer, the origin and the starting point are marked.")
>
> Figure 4: [Level curves](vector-calculus-gradients.llms.md#def-level-curve) of the [Rosenbrock function](#def-rosenbrock-function), with the curve $x_2 = x_1^2$ (dashed) along the floor of the valley. The [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), the origin and the starting point are marked.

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
> Figure 5: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of the [Rosenbrock function](#def-rosenbrock-function), the surface whose [level curves](vector-calculus-gradients.llms.md#def-level-curve) are in [Figure 4](#fig-rosenbrock-function), with the curve $x_2 = x_1^2$ (dashed) along the bottom of the valley. The [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), the origin and the starting point are marked.

> **NOTE:**
>
> **Definition 9 (Basin of attraction)** For given [step lengths](#def-gradient-descent), the **basin of attraction** of a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ under [gradient descent](#def-gradient-descent) is the [set](https://morrison-lab.github.io/mcs/sets.html#def-set) of starting points ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$ from which the [iterates](optimization-newton.llms.md#def-iterate) [converge](optimization-newton.llms.md#def-vector-sequence-limit) to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ [\[4\]](#ref-wikipedia_attractor).

> **NOTE:**
>
> **Example 10 (Basins of a double-well function)** Let $f(x) = x^4 - 2x^2$, so $\frac{\partial}{\partial x} f(x) = 4x(x - 1)(x + 1)$ and the [stationary points](optimization-optimality.llms.md#def-stationary-point) are $-1$, $0$ and $1$. Both $-1$ and $1$ are [local minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), with $f(\pm 1) = -1$, and $0$ is a [local maximizer](optimization-optimality.llms.md#def-local-maximizer). We run [gradient descent](#def-gradient-descent) with the fixed [step length](#def-gradient-descent) $s= 0.05$ for 200 steps from the starting points $-1.5$, $-0.5$, $-0.1$, $0.1$, $0.5$, $1.5$ and $3$, and for three steps from ${{x}^{(0)}} = 4$.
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
> #> [<matplotlib.lines.Line2D object at 0x70b8faf78b90>]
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
> #> [<matplotlib.lines.Line2D object at 0x70b8faf78cd0>]
> #> [<matplotlib.lines.Line2D object at 0x70b8faf78e10>]
> #> [<matplotlib.lines.Line2D object at 0x70b8faf78f50>]
> #> [<matplotlib.lines.Line2D object at 0x70b8faf79090>]
> #> [<matplotlib.lines.Line2D object at 0x70b8faf791d0>]
> #> [<matplotlib.lines.Line2D object at 0x70b8faf79310>]
> ax.set_xlabel("x")
> #> Text(0.5, 0, 'x')
> ax.set_ylabel("f(x)")
> #> Text(0, 0.5, 'f(x)')
> fig.legend(loc="outside lower center", ncol=2)
> #> <matplotlib.legend.Legend object at 0x70b8faf79450>
> plt.show()
> ```
>
> ## R
>
> [![Plot of the double-well function x to the fourth minus 2 x squared for x from -1.6 to 1.6, a grey W-shaped curve with minima of -1 at x of -1 and 1 and a local maximum of 0 at x of 0. Points mark the gradient descent iterates from six starting values, three positive and three negative. Positive starts, drawn as blue circles, slide down the right well to 1. Negative starts, drawn as orange triangles, slide down the left well to -1.](optimization-gradient-descent_files/figure-html/basin-iterates-r-1.png)](optimization-gradient-descent_files/figure-html/basin-iterates-r-1.png "Figure 6: Gradient descent with step length 0.05 on the double-well function of Example 10, from six starting points between -1.5 and 1.5. Each run settles at the local minimizer on its own side of the local maximizer at 0.")
>
> ## Python
>
> [![Plot of the double-well function x to the fourth minus 2 x squared for x from -1.6 to 1.6, a grey W-shaped curve with minima of -1 at x of -1 and 1 and a local maximum of 0 at x of 0. Points mark the gradient descent iterates from six starting values, three positive and three negative. Positive starts, drawn as blue circles, slide down the right well to 1. Negative starts, drawn as orange triangles, slide down the left well to -1.](optimization-gradient-descent_files/figure-html/basin-iterates-python-1.png)](optimization-gradient-descent_files/figure-html/basin-iterates-python-1.png "Figure 6: Gradient descent with step length 0.05 on the double-well function of Example 10, from six starting points between -1.5 and 1.5. Each run settles at the local minimizer on its own side of the local maximizer at 0.")
>
> Figure 6: [Gradient descent](#def-gradient-descent) with [step length](#def-gradient-descent) $0.05$ on the double-well [function](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Example 10](#exm-basin-of-attraction), from six starting points between $-1.5$ and $1.5$. Each run settles at the [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) on its own side of the [local maximizer](optimization-optimality.llms.md#def-local-maximizer) at $0$.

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
> **Example 11 (Divergent starts on the double-well function for three step lengths)** For $f(x) = x^4 - 2x^2$, [Proposition 1](#prp-double-well-divergence) says that [gradient descent](#def-gradient-descent) [diverges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-diverges-to-infinity) $\infty$ from every start with $\mathopen{}\left|{{x}^{(0)}}\right|\mathclose{}$ above $\sqrt{1 + 1 / (2s)}$. This [bound](https://morrison-lab.github.io/mcs/sets.html#def-bound) is $7.14$ for $s= 0.01$, $3.32$ for $s= 0.05$, and $2.45$ for $s= 0.1$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $4x^3 - 4x$ is unbounded, as is the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $12x^2 - 4$, so the step $s\frac{\partial}{\partial x} f(x)$ grows without bound with $x$, and a far start overshoots. By [Proposition 1](#prp-double-well-divergence), every fixed [step length](#def-gradient-descent) fails to [converge](optimization-newton.llms.md#def-vector-sequence-limit) from some starts. A larger step length lowers the bound, so more starts are guaranteed to diverge. By [Corollary 1](#cor-double-well-basin-bound), each [basin of attraction](#def-basin-of-attraction) lies within the same [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval), which narrows as $s$ grows. In the earlier [basin example](#exm-basin-of-attraction), $s= 0.05$, and the start $4$ lies above the bound $3.32$, which is why its [iterates](optimization-newton.llms.md#def-iterate) grow. [Figure 7](#fig-double-well-divergence) shows the three bounds.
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
> > #> [<matplotlib.lines.Line2D object at 0x70b8faff9090>]
> > #> [<matplotlib.lines.Line2D object at 0x70b8faff91d0>]
> > #> [<matplotlib.lines.Line2D object at 0x70b8faff9310>]
> > #> [<matplotlib.lines.Line2D object at 0x70b8faff9450>]
> > #> [<matplotlib.lines.Line2D object at 0x70b8faff9590>]
> > #> [<matplotlib.lines.Line2D object at 0x70b8faff96d0>]
> > #> [<matplotlib.lines.Line2D object at 0x70b8faff9810>]
> > #> [<matplotlib.lines.Line2D object at 0x70b8faff9950>]
> > #> [<matplotlib.lines.Line2D object at 0x70b8faff9a90>]
> > ax.axvline(4, linestyle=":", color="black")
> > #> <matplotlib.lines.Line2D object at 0x70b8faff9bd0>
> > ax.set_yticks(range(3), [str(s) for s in dwf_step_py])
> > #> [<matplotlib.axis.YTick object at 0x70b8fafc34d0>, <matplotlib.axis.YTick object at 0x70b8faff9e50>, <matplotlib.axis.YTick object at 0x70b8faffa5d0>]
> > ax.set_xlabel("starting point")
> > #> Text(0.5, 0, 'starting point')
> > ax.set_ylabel("step length")
> > #> Text(0, 0.5, 'step length')
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Three horizontal bars on a number line from -8 to 8, one for each step length 0.01, 0.05 and 0.1. Each bar has a blue middle part, where the result gives no guarantee, and vermilion end parts beyond plus and minus the bound, where divergence is guaranteed. The bound is about 7.1 for 0.01, 3.3 for 0.05 and 2.5 for 0.1, so the vermilion parts grow as the step length grows. A vertical dotted line at 4 lies in the vermilion part for 0.05 and 0.1 and in the blue part for 0.01.](optimization-gradient-descent_files/figure-html/double-well-divergence-fig-r-1.png)](optimization-gradient-descent_files/figure-html/double-well-divergence-fig-r-1.png "Figure 7: For each step length, the vermilion parts mark the starting points x with \mathopen{}\left|x\right|\mathclose{} > \sqrt{1 + 1 / (2s)}, from which Proposition 1 guarantees divergence; the blue part is the rest, where it gives no guarantee. The dotted line is the start 4 of the earlier basin example.")
> >
> > ## Python
> >
> > [![Three horizontal bars on a number line from -8 to 8, one for each step length 0.01, 0.05 and 0.1. Each bar has a blue middle part, where the result gives no guarantee, and vermilion end parts beyond plus and minus the bound, where divergence is guaranteed. The bound is about 7.1 for 0.01, 3.3 for 0.05 and 2.5 for 0.1, so the vermilion parts grow as the step length grows. A vertical dotted line at 4 lies in the vermilion part for 0.05 and 0.1 and in the blue part for 0.01.](optimization-gradient-descent_files/figure-html/double-well-divergence-fig-python-1.png)](optimization-gradient-descent_files/figure-html/double-well-divergence-fig-python-1.png "Figure 7: For each step length, the vermilion parts mark the starting points x with \mathopen{}\left|x\right|\mathclose{} > \sqrt{1 + 1 / (2s)}, from which Proposition 1 guarantees divergence; the blue part is the rest, where it gives no guarantee. The dotted line is the start 4 of the earlier basin example.")
> >
> > Figure 7: For each [step length](#def-gradient-descent), the vermilion parts mark the starting points $x$ with $\mathopen{}\left|x\right|\mathclose{} > \sqrt{1 + 1 / (2s)}$, from which [Proposition 1](#prp-double-well-divergence) guarantees divergence; the blue part is the rest, where it gives no guarantee. The dotted line is the start $4$ of the earlier [basin example](#exm-basin-of-attraction).

> **NOTE:**
>
> **Definition 10 (Plateau)** Let $f : \mathbb{R}^p \to \mathbb{R}$ be a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) with a [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) at every point of a region, and let $\epsilon > 0$ be a tolerance. The region is a **plateau** of $f$ if the [Euclidean norm](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-norm) of the gradient satisfies
>
> $$0 < \mathopen{}\left\lVert\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{} < \epsilon$$
>
> at every point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ of the region. The function is then nearly flat on the region, and the region contains no [stationary point](optimization-optimality.llms.md#def-stationary-point).

> **NOTE:**
>
> **Example 12 (A cost with no stationary point)**  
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
> #> [<matplotlib.lines.Line2D object at 0x70b8fae7ead0>]
> ax.plot(plateau_marks_pf, 1 / (1 + np.exp(plateau_marks_pf)),
>         color="#D55E00", marker="^", markersize=8, linestyle="")
> #> [<matplotlib.lines.Line2D object at 0x70b8fae7ec10>]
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
> [![Plot of the size of the gradient of the function log of 1 plus e to the minus x, against x from -5 to 15, on a logarithmic vertical axis. A solid blue curve falls from about 0.99 at x of -5 to about 0.0000003 at x of 15. It is always positive and never reaches 0. Two vermilion triangles mark x of 0, where the size is 0.5, and x of 10, where it is about 0.00005.](optimization-gradient-descent_files/figure-html/plateau-size-r-1.png)](optimization-gradient-descent_files/figure-html/plateau-size-r-1.png "Figure 8: The size of the gradient of the function in Example 12, with x = 0 and x = 10 marked. The size shrinks toward 0 as x grows but is never 0, which is why descent slows down on a plateau without stopping at a stationary point.")
>
> ## Python
>
> [![Plot of the size of the gradient of the function log of 1 plus e to the minus x, against x from -5 to 15, on a logarithmic vertical axis. A solid blue curve falls from about 0.99 at x of -5 to about 0.0000003 at x of 15. It is always positive and never reaches 0. Two vermilion triangles mark x of 0, where the size is 0.5, and x of 10, where it is about 0.00005.](optimization-gradient-descent_files/figure-html/plateau-size-python-1.png)](optimization-gradient-descent_files/figure-html/plateau-size-python-1.png "Figure 8: The size of the gradient of the function in Example 12, with x = 0 and x = 10 marked. The size shrinks toward 0 as x grows but is never 0, which is why descent slows down on a plateau without stopping at a stationary point.")
>
> Figure 8: The size of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of the [function](https://morrison-lab.github.io/mcs/functions.html#def-function) in [Example 12](#exm-plateau), with $x = 0$ and $x = 10$ marked. The size shrinks toward $0$ as $x$ grows but is never $0$, which is why descent slows down on a [plateau](#def-plateau) without stopping at a [stationary point](optimization-optimality.llms.md#def-stationary-point).

# 5 Choosing the step length

> **NOTE:**
>
> **Definition 11 (Armijo condition)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first partial derivatives, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \stackrel{\text{def}}{=}\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$. A step length $s > 0$ satisfies the **Armijo condition** [\[5\]](#ref-wikipedia_backtracking_line_search) with constant $c \in (0, 1)$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ if
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- s \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - c\, s\, \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}\right\rVert\mathclose{}^2.$$

> **NOTE:**
>
> **Example 13 (The Armijo condition on a parabola)** Let $f(x) = x^2$ and $x = 2$, so $g = f'(2) = 4$ and $\mathopen{}\left\lVert g\right\rVert\mathclose{}^2 = 16$. With $c = 1/4$, the condition on a step length $s > 0$ is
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
> **Definition 12 (Backtracking line search)** Let $s_0 > 0$ be an initial step length, $\beta \in (0, 1)$ a shrink factor, and $c \in (0, 1)$. **Backtracking line search** [\[5\]](#ref-wikipedia_backtracking_line_search) is the [line search](#def-line-search) that chooses $s^{(t)}$ to be the largest of $s_0, \beta s_0, \beta^2 s_0, \ldots$ that satisfies the [Armijo condition](#def-armijo-condition) with constant $c$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)}$.

> **NOTE:**
>
> **Example 14 (Backtracking on a parabola)** For $f(x) = x^2$ at $x = 2$ with $c = 1/4$, the Armijo condition holds exactly when $s \le 3/4$ ([Example 13](#exm-armijo-condition)). With $s_0 = 1$ and $\beta = 1/2$, the trial step lengths are $1, 1/2, 1/4, \ldots$. The first, $s = 1$, exceeds $3/4$ and is rejected. The second, $s = 1/2$, is at most $3/4$ and is accepted. So backtracking chooses $s^{(0)} = 1/2$, after two evaluations of $f$.

> **NOTE:**
>
> **Theorem 2 (A bound on the error of gradient descent on a quadratic)** Let $\mathbf{S}$ be a $p \times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) with [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $\lambda_1, \ldots, \lambda_p$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \in \mathbb{R}^p$, and let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \tfrac{1}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, whose unique [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* = \mathbf{S}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$ ([Theorem 3 in Newton’s Method](optimization-newton.llms.md#thm-newton-quadratic)). [Gradient descent](#def-gradient-descent) with a fixed [step length](#def-gradient-descent) $s> 0$ from any ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$ has [errors](optimization-newton.llms.md#def-iterate-error) satisfying, for $t = 1, 2, \ldots$,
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
> **Example 15 (The error multiplier for a step length of one quarter)** Let $\mathbf{S} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ with [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $3$ and $1$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{2 \times 1}$, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}_{2 \times 1}$. With $s= 0.25$, the factors $1 - s\,\lambda_i$ are $0.25$ and $0.75$, so $\rho(s) = 0.75$ and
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
> **Example 16 (The best step length for eigenvalues 3 and 1)** For $\mathbf{S} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ with [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $3$ and $1$, [Theorem 3](#thm-best-constant-step) gives $s^* = 2 / (3 + 1) = 0.5$, the [condition number](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-condition-number) $\kappa= 3$, and $\rho(s^*) = (3 - 1) / (3 + 1) = 0.5$. A grid search over $s= 0.01, 0.02, \ldots, 1$ finds the smallest $\rho(s)$ at $s= 0.5$, the same [step length](#def-gradient-descent). Each step then multiplies the [error](optimization-newton.llms.md#def-iterate-error) by at most $0.5$.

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
> #> [<matplotlib.lines.Line2D object at 0x70b8faefb610>]
> ax.axhline(1, color="black", linestyle=":")
> #> <matplotlib.lines.Line2D object at 0x70b8faefb750>
> ax.axvline(0.5, color="#D55E00", linestyle="--")
> #> <matplotlib.lines.Line2D object at 0x70b8faefb890>
> ax.set_xlabel("Step length")
> #> Text(0.5, 0, 'Step length')
> ax.set_ylabel("Error factor")
> #> Text(0, 0.5, 'Error factor')
> plt.show()
> ```
>
> ## R
>
> [![Plot of the error factor against the step length, from 0 to 1. A solid blue curve falls in a straight line from 1 at a step length of 0 to a sharp minimum of 0.5 at a step length of 0.5, then rises in a straight line, crossing 1 at a step length of 0.667 and reaching 2 at a step length of 1. A dotted horizontal line marks 1. A dashed vermilion vertical line marks 0.5.](optimization-gradient-descent_files/figure-html/best-constant-step-plot-r-1.png)](optimization-gradient-descent_files/figure-html/best-constant-step-plot-r-1.png "Figure 9: The factor \rho(s) of Example 16 against the step length s (solid). The best step length (dashed) is where the curve is lowest, and the bound on the error shrinks only where the curve is below 1 (dotted).")
>
> ## Python
>
> [![Plot of the error factor against the step length, from 0 to 1. A solid blue curve falls in a straight line from 1 at a step length of 0 to a sharp minimum of 0.5 at a step length of 0.5, then rises in a straight line, crossing 1 at a step length of 0.667 and reaching 2 at a step length of 1. A dotted horizontal line marks 1. A dashed vermilion vertical line marks 0.5.](optimization-gradient-descent_files/figure-html/best-constant-step-plot-python-1.png)](optimization-gradient-descent_files/figure-html/best-constant-step-plot-python-1.png "Figure 9: The factor \rho(s) of Example 16 against the step length s (solid). The best step length (dashed) is where the curve is lowest, and the bound on the error shrinks only where the curve is below 1 (dotted).")
>
> Figure 9: The factor $\rho(s)$ of [Example 16](#exm-best-constant-step) against the [step length](#def-gradient-descent) $s$ (solid). The best step length (dashed) is where the curve is lowest, and the [bound](https://morrison-lab.github.io/mcs/sets.html#def-bound) on the [error](optimization-newton.llms.md#def-iterate-error) shrinks only where the curve is below $1$ (dotted).

> **NOTE:**
>
> **Exercise 1 (Which step lengths shrink the error bound)** In the setting of [Theorem 2](#thm-gd-quadratic-error), find all $s> 0$ with $\rho(s) < 1$, and write the answer as a condition on $s$ that involves $\lambda_{\max}$.

> **NOTE:**
>
> *Solution 1*. $\rho(s) < 1$ says that $\mathopen{}\left|1 - s\,\lambda_i\right|\mathclose{} < 1$ for every $i$, which is $-1 < 1 - s\,\lambda_i < 1$. The right [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality) holds for every $s> 0$ because $\lambda_i > 0$. The left inequality is $s\,\lambda_i < 2$, that is, $s< 2 / \lambda_i$. These $p$ [inequalities](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality), one for each [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue), all hold exactly when the inequality for the largest eigenvalue holds, since it is the most restrictive:
>
> $$0 < s< \frac{2}{\lambda_{\max}}.$$

> **NOTE:**
>
> **Exercise 2 (The best step length for eigenvalues 1 and 9)** In [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent), a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) that is too short [converges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) slowly, and one that is too long [diverges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-divergent-sequence). [Theorem 3](#thm-best-constant-step) gives the best one from the [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of $\mathbf{S}$.
>
> Let $\mathbf{S} = \begin{bmatrix} 1 & 0 \\ 0 & 9 \end{bmatrix}$. Using [Theorem 3](#thm-best-constant-step), find $s^*$.

> **NOTE:**
>
> *Solution 2*. $\mathbf{S}$ is diagonal, so its [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) are its [diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-main-diagonal) $1$ and $9$. Then
>
> $$s^* = \frac{2}{1 + 9} = 0.2.$$

> **NOTE:**
>
> **Exercise 3 (The best error factor for eigenvalues 1 and 9)** In the setting of [Exercise 2](#exr-best-step-length), find $\rho(s^*)$.

> **NOTE:**
>
> *Solution 3*. The [condition number](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-condition-number) is $\kappa(\mathbf{S}) = 9 / 1 = 9$, so by [Theorem 3](#thm-best-constant-step)
>
> $$\rho(s^*) = \frac{9 - 1}{9 + 1} = 0.8.$$

> **NOTE:**
>
> **Exercise 4 (Steps to cut the error bound by a factor of ten)** In the setting of [Exercise 2](#exr-best-step-length) and [Exercise 3](#exr-best-step-factor), find the smallest $t = 1, 2, \ldots$ with $\rho(s^*)^t \le 0.1$.

> **NOTE:**
>
> *Solution 4*. From [Solution 3](#sol-best-step-factor), $\rho(s^*) = 0.8$. Taking logarithms, $\rho(s^*)^t \le 0.1$ becomes $t \ln \rho(s^*) \le \ln 0.1$. Here $\ln \rho(s^*) < 0$, so dividing by it flips the [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality): $t \ge \ln 0.1 / \ln \rho(s^*) \approx 10.32$. The smallest such $t$ is $11$.

# 6 Adding momentum and adaptive steps

> **NOTE:**
>
> **Definition 13 (Momentum coefficient)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(1)}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(2)}, \ldots$ be vectors in $\mathbb{R}^p$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)}$ be a running **velocity** built from them. The **momentum coefficient** $\beta \in [0, 1)$ is the factor that multiplies the previous velocity in
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)} \stackrel{\text{def}}{=}\beta\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t-1)} + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(t)},$$
>
> for $t = 1, 2, \ldots$, with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(0)} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$.

> **NOTE:**
>
> **Example 17 (How far back the velocity remembers)** Unrolling the recursion, the vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(t-k)}$ enters $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)}$ with factor $\beta^k$, for $k < t$. These factors add up to at most $\sum_{k=0}^{\infty} \beta^k = 1 / (1 - \beta)$. As a rule of thumb, the [velocity](#def-momentum-coefficient) is therefore dominated by the last $1 / (1 - \beta)$ vectors.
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
> **Definition 14 (Momentum (heavy-ball method))** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$ be a starting point, let $s> 0$ be a [step length](#def-gradient-descent), and let $\beta \in [0, 1)$ be a [momentum coefficient](#def-momentum-coefficient). **Momentum** (the **heavy-ball method**) updates, for $t = 1, 2, \ldots$, by
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)} &\stackrel{\text{def}}{=}\beta\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t-1)} + \frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)}) \\
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t)} &\stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)} - s\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(t)},
> \end{aligned}$$
>
> with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}^{(0)} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$.

> **NOTE:**
>
> **Example 18 (Momentum on a one-dimensional quadratic)** Let $f(x) = \tfrac{1}{2} x^2$, so $\frac{\partial}{\partial x} f(x) = x$. Start at $x^{(0)} = 1$ with $s= 0.1$, and take $20$ updates with $\beta = 0$, which is plain [gradient descent](#def-gradient-descent), and with $\beta = 0.9$:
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
> After $20$ updates, plain descent has reached 0.122 and [momentum](#def-momentum) 0.345. Momentum overshoots the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $0$, down to -0.604 at update 9, and then swings back. In this run, with a small [step length](#def-gradient-descent), the swing leaves momentum behind plain descent after $20$ updates.

> **NOTE:**
>
> **Definition 15 (Adaptive method)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$ be a starting point, let $s> 0$ be a [step length](#def-gradient-descent), let $\rho \in [0, 1)$ be a decay factor, and let $\epsilon > 0$. Write $g_j^{(t)}$ for coordinate $j$ of $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)})$. An **adaptive method** is defined, for $t = 1, 2, \ldots$ and each coordinate $j = 1, \ldots, p$,
>
> $$\begin{aligned}
> u_j^{(t)} &\stackrel{\text{def}}{=}\rho\,u_j^{(t-1)} + (1 - \rho)\,\mathopen{}\left(g_j^{(t)}\right)\mathclose{}^2 \\
> x_j^{(t)} &\stackrel{\text{def}}{=}x_j^{(t-1)} - s\,\frac{g_j^{(t)}}{\sqrt{u_j^{(t)}} + \epsilon},
> \end{aligned}$$
>
> with $u_j^{(0)} \stackrel{\text{def}}{=}0$.

> **NOTE:**
>
> **Example 19 (Two coordinates on very different scales)** Suppose the two coordinates of the gradient start at $g_1^{(1)} = 100$ and $g_2^{(1)} = 0.01$, and both shrink by a factor of $0.5$ at each update. Take $\rho = 0.9$, and look at the first $5$ updates. Dividing by the root of the running average gives the factor $g_j^{(t)} / \sqrt{u_j^{(t)}}$ that multiplies $s$ in the update of each coordinate:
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
> Plain [gradient descent](#def-gradient-descent) would move the first coordinate $10^{4}$ times as far as the second. The factors are the same for both coordinates, so the scale of a coordinate no longer matters. They also shrink from 3.16 to 0.21, because the running average still holds the earlier, larger values. Dividing by the current gradient alone would give a factor of $1$ at every update.

> **NOTE:**
>
> *Remark 3* (Early adaptive methods). RMSProp is an early example of an [adaptive method](#def-adaptive-method) [\[6\]](#ref-wikipedia_stochastic_gradient_descent). AdaGrad, an earlier method, replaces the exponentially weighted average by a plain sum of squared gradients, $u_j^{(t)} = u_j^{(t-1)} + \mathopen{}\left(g_j^{(t)}\right)\mathclose{}^2$.

> **NOTE:**
>
> **Definition 16 (Adam)** Let $f$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(0)}$, $s$ and $\epsilon$ be as in an [adaptive method](#def-adaptive-method), and let $\beta_1, \beta_2 \in [0, 1)$, where $\beta_2$ plays the role of the decay factor $\rho$. Write $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}^{(t)}$ for $\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^{(t-1)})$. The **Adam** method [\[7\]](#ref-kingma2015adam) is defined, for $t = 1, 2, \ldots$,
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
> **Example 20 (The first Adam step ignores the size of the gradient)** Let $f(x) = \tfrac{1}{2} x^2$, so $\frac{\partial}{\partial x} f(x) = x$, and take $s= 0.1$, $\beta_1 = 0.9$, $\beta_2 = 0.999$ and $\epsilon = 10^{-8}$. At $t = 1$ the corrections for the zero start of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ and $u_j$ cancel the factors $1 - \beta_1$ and $1 - \beta_2$, so $\hat{m}^{(1)} = g^{(1)}$ and $\hat{u}^{(1)} = \mathopen{}\left(g^{(1)}\right)\mathclose{}^2$. The first step is then $s\, g^{(1)} / (|g^{(1)}| + \epsilon)$, which is about $s$ in size. Start at $x^{(0)} = 2$ and at $x^{(0)} = 2000$:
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
> Both first steps have size 0.1, though the gradients differ by a factor of 1000. Plain [gradient descent](#def-gradient-descent) would move $s\,g^{(1)}$, which is $0.2$ and $200$.

# 7 Scheduling the step length

> **NOTE:**
>
> **Definition 17 (Piecewise constant schedule)** Let ${{s}^{(0)}} > 0$ be the [step length](#def-gradient-descent) before update $1$, let $\gamma\in (0, 1)$ be a drop factor, and let $t_1 < t_2 < \cdots$ be update counts. The **piecewise constant schedule** is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}{{s}^{(0)}}\,\gamma^{k(t)},
> \qquad
> k(t) \stackrel{\text{def}}{=}{\mathopen{}\left|{\mathopen{}\left\{j : t_j \le t\right\}\mathclose{}}\right|\mathclose{}}.$$

> **NOTE:**
>
> **Example 21 (A ten-fold drop twice)** Take ${{s}^{(0)}} = 0.1$ and $\gamma= 0.1$, with drops at $t_1 = 30$ and $t_2 = 60$. The [step length](#def-piecewise-constant-schedule) just before and at each drop is:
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
> **Definition 18 (Linear decay)** Let $\tau$ be a number of updates, and let ${{s}^{(0)}}, {{s}^{(\tau)}} > 0$ be the [step lengths](#def-gradient-descent) before update $1$ and after update $\tau$. The **linear decay** schedule is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}\mathopen{}\left(1 - \zeta\right)\mathclose{}\,{{s}^{(0)}} + \zeta\,{{s}^{(\tau)}},
> \qquad
> \zeta\stackrel{\text{def}}{=}{\min\mathopen{}\left(\frac{t}{\tau}, 1\right)\mathclose{}}.$$

> **NOTE:**
>
> **Example 22 (Linear decay between two step lengths)** Take ${{s}^{(0)}} = 0.1$, ${{s}^{(\tau)}} = 0.001$ and $\tau= 90$. The [step length](#def-linear-decay) at $t = 0, 45, 90, 120$ is:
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
> **Definition 19 (Exponential decay)** Let ${{s}^{(0)}} > 0$ be the [step length](#def-gradient-descent) before update $1$, and let $\gamma\in (0, 1)$ be a decay factor. The **exponential decay** schedule is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}{{s}^{(0)}}\,\gamma^t.$$

> **NOTE:**
>
> **Example 23 (The same factor over two run lengths)** Take ${{s}^{(0)}} = 0.1$ and $\gamma= 0.99$. The [step length](#def-exponential-decay) at $t = 1000$ and at $t = 100000$ is:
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
> **Definition 20 (Cosine decay)** Let $\tau$ be a number of updates, and let ${{s}^{(0)}} > 0$ be the [step length](#def-gradient-descent) before update $1$. The **cosine decay** schedule [\[8\]](#ref-loshchilov2017sgdr) is
>
> $${{s}^{(t)}} \stackrel{\text{def}}{=}\frac{{{s}^{(0)}}}{2}\mathopen{}\left(1 + \cos\frac{\pi t}{\tau}\right)\mathclose{},
> \qquad
> t = 0, 1, \ldots, \tau.$$

> **NOTE:**
>
> **Example 24 (Cosine decay over a fixed run)** Take ${{s}^{(0)}} = 0.1$ and $\tau= 90$. The [step length](#def-cosine-decay) at $t = 0, 15, 45, 75, 90$ is:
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
> *Remark 4* (Restarting the cosine schedule). Restarting the schedule periodically is a common variant of [cosine decay](#def-cosine-decay) [\[8\]](#ref-loshchilov2017sgdr): jump the [step length](#def-gradient-descent) back to ${{s}^{(0)}}$ and decay again. One motivation is that the jump can move the [iterates](optimization-newton.llms.md#def-iterate) out of one [basin of attraction](#def-basin-of-attraction) and into a better one.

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
- [Definition 11 (Armijo condition)](#def-armijo-condition)
- [Definition 12 (Backtracking line search)](#def-backtracking-line-search)
- [Definition 13 (Momentum coefficient)](#def-momentum-coefficient)
- [Definition 14 (Momentum (heavy-ball method))](#def-momentum)
- [Definition 15 (Adaptive method)](#def-adaptive-method)
- [Definition 16 (Adam)](#def-adam)
- [Definition 17 (Piecewise constant schedule)](#def-piecewise-constant-schedule)
- [Definition 18 (Linear decay)](#def-linear-decay)
- [Definition 19 (Exponential decay)](#def-exponential-decay)
- [Definition 20 (Cosine decay)](#def-cosine-decay)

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

Wikipedia contributors, “Backtracking line search — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Backtracking_line_search>

\[6\]

Wikipedia contributors, “Stochastic gradient descent — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Stochastic_gradient_descent>

\[7\]

D. P. Kingma and J. Ba, “Adam: A method for stochastic optimization,” in *3rd international conference on learning representations*, 2015. doi: [10.48550/arXiv.1412.6980](https://doi.org/10.48550/arXiv.1412.6980).

\[8\]

I. Loshchilov and F. Hutter, “SGDR: Stochastic gradient descent with warm restarts,” in *International conference on learning representations*, 2017. doi: [10.48550/arXiv.1608.03983](https://doi.org/10.48550/arXiv.1608.03983).
