# Critical Points and Optimization

Code

Published

Last modified: 2026-12-10 16:01:23 (PST)

# 1 Critical points and optimization

> **NOTE:**
>
> **Definition 1 (Flat point (stationary point))** Let $f$ be [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $c$. If $f'(c) = 0$, then $c$ is a **flat point** of $f$ (also called a **stationary point**) [\[1\]](#ref-wikipedia_stationary_point).

> **NOTE:**
>
> **Example 1 (Flat points, and a point that is not one)**  
>
> - $f(w) = w^3$ has $f'(w) = 3w^2$, which is $0$ at $w = 0$, so $0$ is a flat point. Yet $f(0) = 0$ is neither the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) nor the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of the [values](https://morrison-lab.github.io/mcs/functions.html#def-value) $f$ takes on any [open interval](https://morrison-lab.github.io/mcs/sets.html#def-open-interval) around $0$: $f(w) < 0$ for $w < 0$, and $f(w) > 0$ for $w > 0$.
> - $h(w) = w^2$ has $h'(1) = 2 \ne 0$, so $1$ is not a flat point.

> **NOTE:**
>
> Show code
>
> ``` downlit
> fp_w_ff <- seq(-2, 2, length.out = 201)
> fp_cube_ff <- tibble::tibble(
>   w = fp_w_ff, value = fp_w_ff^3, panel = "f(w) = w^3"
> )
> fp_square_ff <- tibble::tibble(
>   w = fp_w_ff, value = fp_w_ff^2, panel = "h(w) = w^2"
> )
> fp_curves_ff <- dplyr::bind_rows(fp_cube_ff, fp_square_ff)
> fp_marks_w_ff <- c(0, 1)
> fp_marks_panel_ff <- c("f(w) = w^3", "h(w) = w^2")
> fp_marks_kind_ff <- c("flat point", "not a flat point")
> fp_marks_ff <- tibble::tibble(
>   w = fp_marks_w_ff, value = fp_marks_w_ff,
>   panel = fp_marks_panel_ff, kind = fp_marks_kind_ff
> )
> fp_aes_ff <- ggplot2::aes(w, value)
> fp_marks_aes_ff <- ggplot2::aes(shape = kind)
> fp_shapes_ff <- c("flat point" = 16, "not a flat point" = 1)
> ggplot2::ggplot(fp_curves_ff, fp_aes_ff) +
>   ggplot2::geom_line(colour = "#0072B2") +
>   ggplot2::geom_point(
>     data = fp_marks_ff, mapping = fp_marks_aes_ff,
>     colour = "#D55E00", size = 3
>   ) +
>   ggplot2::scale_shape_manual(values = fp_shapes_ff) +
>   ggplot2::facet_wrap(~panel, scales = "free_y") +
>   ggplot2::labs(x = "w", y = NULL, shape = NULL)
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> fp_w_ff = np.linspace(-2, 2, 201)
> fig, axes = plt.subplots(1, 2, figsize=(6, 3.5), layout="constrained")
> axes[0].plot(fp_w_ff, fp_w_ff**3, color="#0072B2")
> axes[0].plot(0, 0, "o", color="#D55E00", markersize=8, label="flat point")
> axes[0].set_title("f(w) = w^3")
> axes[1].plot(fp_w_ff, fp_w_ff**2, color="#0072B2")
> axes[1].plot(1, 1, "o", color="#D55E00", markerfacecolor="none",
>              markersize=8, label="not a flat point")
> axes[1].set_title("h(w) = w^2")
> for ax in axes:
>     ax.set_xlabel("w")
>     ax.legend(loc="upper center")
> plt.show()
> ```
>
> ## R
>
> [![Two panels. Left: the curve w cubed for w from -2 to 2, rising from -8 to 8 and flattening at the origin, where a vermilion filled circle marks the flat point. Right: the curve w squared on the same range, a parabola with its lowest point at the origin and an open vermilion circle at w of 1, where the slope is 2 and the point is not flat.](optimization-critical-points_files/figure-html/flat-point-r-1.png)](optimization-critical-points_files/figure-html/flat-point-r-1.png "Figure 1: These are the functions of Example 1.  The slope of f(w) = w^3 is 0 at w = 0, so 0 is a flat point, yet f keeps rising through it. The slope of h(w) = w^2 at w = 1 is 2, so 1 is not a flat point.")
>
> ## Python
>
> [![Two panels. Left: the curve w cubed for w from -2 to 2, rising from -8 to 8 and flattening at the origin, where a vermilion filled circle marks the flat point. Right: the curve w squared on the same range, a parabola with its lowest point at the origin and an open vermilion circle at w of 1, where the slope is 2 and the point is not flat.](optimization-critical-points_files/figure-html/flat-point-python-1.png)](optimization-critical-points_files/figure-html/flat-point-python-1.png "Figure 1: These are the functions of Example 1.  The slope of f(w) = w^3 is 0 at w = 0, so 0 is a flat point, yet f keeps rising through it. The slope of h(w) = w^2 at w = 1 is 2, so 1 is not a flat point.")
>
> Figure 1: These are the [functions](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Example 1](#exm-flat-point). The [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of $f(w) = w^3$ is $0$ at $w = 0$, so $0$ is a [flat point](#def-flat-point), yet $f$ keeps rising through it. The slope of $h(w) = w^2$ at $w = 1$ is $2$, so $1$ is not a flat point.

> **NOTE:**
>
> **Exercise 1 (Differentiate a quadratic)** A [flat point](#def-flat-point) of a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) is where its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is zero. The next exercises use the [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-parabola) $f(w) = w^2 - 4w + 7$ to find where $f$ is flat and to compare a [linear approximation](https://morrison-lab.github.io/mds/calculus-derivatives.html#eq-linear-approx) with the exact [value](https://morrison-lab.github.io/mcs/functions.html#def-value).
>
> Differentiate $f$.

> **NOTE:**
>
> *Solution 1*. Differentiating each [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term):
>
> $$\frac{df}{dw} = 2w - 4$$

> **NOTE:**
>
> **Exercise 2 (Find the flat point)** In the setting of [Exercise 1](#exr-flat-point), find the [flat point](#def-flat-point) $w$ of $f$.

> **NOTE:**
>
> *Solution 2*. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is zero where $2w - 4 = 0$, which gives $w = 2$.

> **NOTE:**
>
> **Exercise 3 (Classify the flat point)** In the setting of [Exercise 1](#exr-flat-point), say whether $f(w)$ at the [flat point](#def-flat-point) is the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) or the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of the values of $f$.

> **NOTE:**
>
> *Solution 3*. The [flat point](#def-flat-point) is $w = 2$, from [Solution 2](#sol-flat-point-find). Evaluating $f$ there gives
>
> $$\begin{aligned}
> f(2) &= 4 - 8 + 7 \\
> &= 3.
> \end{aligned}$$
>
> This value is the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) of the [values](https://morrison-lab.github.io/mcs/functions.html#def-value) of $f$. Completing the square, $f(w) = (w - 2)^2 + 3$, since
>
> $$\begin{aligned}
> (w - 2)^2 + 3 &= w^2 - 4w + 4 + 3 \\
> &= w^2 - 4w + 7,
> \end{aligned}$$
>
> and $(w - 2)^2 \ge 0$, so $f(w) \ge 3 = f(2)$ for every $w$. Equivalently, the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is negative below $w = 2$ and positive above it, so the function falls into that point and rises out of it.

> **NOTE:**
>
> **Exercise 4 (Slope at** $w = 1$) In the setting of [Exercise 1](#exr-flat-point), evaluate the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $w = 1$.

> **NOTE:**
>
> *Solution 4*. At $w = 1$ the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $2(1) - 4 = -2$, so $f$ is falling there.

> **NOTE:**
>
> **Exercise 5 (Predict a nearby value)** In the setting of [Exercise 1](#exr-flat-point), use the [linear approximation](https://morrison-lab.github.io/mds/calculus-derivatives.html#eq-linear-approx) and the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $w = 1$ from [Exercise 4](#exr-flat-point-slope) to predict $f(1.01)$.

> **NOTE:**
>
> *Solution 5*. With $\varepsilon= 0.01$, the [linear approximation](https://morrison-lab.github.io/mds/calculus-derivatives.html#eq-linear-approx) predicts a change of $(0.01)(-2) = -0.02$, from
>
> $$\begin{aligned}
> f(1) &= 1 - 4 + 7 \\
> &= 4
> \end{aligned}$$
>
> to $3.98$.

> **NOTE:**
>
> **Exercise 6 (Exact value)** In the setting of [Exercise 1](#exr-flat-point), find the exact [value](https://morrison-lab.github.io/mcs/functions.html#def-value) of $f(1.01)$.

> **NOTE:**
>
> *Solution 6*. The exact [value](https://morrison-lab.github.io/mcs/functions.html#def-value) is
>
> $$\begin{aligned}
> f(1.01)
> &= (1.01)^2 - 4(1.01) + 7 \\
> &= 1.0201 - 4.04 + 7 \\
> &= 3.9801
> \end{aligned}$$
>
> a change of $-0.0199$ from $f(1) = 4$.

> **NOTE:**
>
> **Exercise 7 (Check the prediction)** Compare the prediction in [Exercise 5](#exr-flat-point-predict) with the exact [value](https://morrison-lab.github.io/mcs/functions.html#def-value) of $f(1.01)$ from [Exercise 6](#exr-flat-point-exact).

> **NOTE:**
>
> *Solution 7*. The prediction $3.98$ ([Solution 5](#sol-flat-point-predict)) and the exact [value](https://morrison-lab.github.io/mcs/functions.html#def-value) $3.9801$ ([Solution 6](#sol-flat-point-exact)) differ by $0.0001$, which is $\varepsilon^2$. For this $f$, the difference between $f(w + \varepsilon)$ and [its linear approximation](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-linear-approximation) is, at any $w$, exactly
>
> $$f(w + \varepsilon) - [f(w) + f'(w)\,\varepsilon] = \varepsilon^2,$$
>
> so halving the step quarters that difference.
>
> A step of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$ changes $w$ by $\varepsilon= -s f'(w)$. The linear approximation predicts the change $-s\,f'(w)^2$ in $f$, and the difference between $f(w + \varepsilon)$ and its linear approximation is $\varepsilon^2 = s^2 f'(w)^2$. The actual change in $f$ is therefore $-s\,f'(w)^2\,(1 - s)$. This change is negative exactly when $0 < s < 1$, for $f'(w) \ne 0$, so $f$ decreases only for those steps. For this $f$, the difference is smaller than the predicted decrease only when $s < 1$: the step must be short enough.

> **NOTE:**
>
> **Definition 2 (Critical point)** Let $f$ be a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) defined on an [open interval](https://morrison-lab.github.io/mcs/sets.html#def-open-interval) containing $c$. The point $c$ is a **critical point** of $f$ if either $f'(c) = 0$ or $f$ is not [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $c$.

> **NOTE:**
>
> **Example 2 (Critical points that are and are not flat points)**  
>
> - $g(w) = \mathopen{}\left|w\right|\mathclose{}$ has no derivative at $w = 0$: its [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) there are $1$ and $-1$ (see the [one-sided derivative example](https://morrison-lab.github.io/mds/calculus-derivatives.html#exm-one-sided-derivative)). So the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) $\tfrac{\mathopen{}\left|h\right|\mathclose{} - 0}{h}$ has no [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) as $h \to 0$, because the [one-sided limits](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-limit) from the left and from the right differ. So $0$ is a critical point of $g$ but not a flat point.
>
> - $f(w) = w^3$ has
>
>   $$\begin{aligned}
>   f'(0) &= 3 \cdot 0^2 \\
>   &= 0,
>   \end{aligned}$$
>
>   so $0$ is a flat point of $f$, and hence a critical point.
>
> - $h(w) = w^2$ is differentiable everywhere, with $h'(w) = 2w$, which is $0$ only at $w = 0$. So $0$ is the only critical point of $h$. For example, $h'(1) = 2 \ne 0$, so $1$ is not one.

> **NOTE:**
>
> Show code
>
> ``` downlit
> cp_w_fc <- seq(-2, 2, length.out = 201)
> cp_abs_value_fc <- abs(cp_w_fc)
> cp_abs_fc <- tibble::tibble(w = cp_w_fc, value = cp_abs_value_fc, panel = "|w|")
> cp_cube_fc <- tibble::tibble(w = cp_w_fc, value = cp_w_fc^3, panel = "w^3")
> cp_square_fc <- tibble::tibble(w = cp_w_fc, value = cp_w_fc^2, panel = "w^2")
> cp_curves_fc <- dplyr::bind_rows(cp_abs_fc, cp_cube_fc, cp_square_fc)
> cp_levels_fc <- c("|w|", "w^3", "w^2")
> cp_curves_fc$panel <- factor(cp_curves_fc$panel, levels = cp_levels_fc)
> cp_kinds_fc <- c("not flat", "flat", "flat")
> cp_marks_fc <- tibble::tibble(
>   w = 0, value = 0, panel = cp_levels_fc, kind = cp_kinds_fc
> )
> cp_marks_fc$panel <- factor(cp_marks_fc$panel, levels = cp_levels_fc)
> cp_aes_fc <- ggplot2::aes(w, value)
> cp_marks_aes_fc <- ggplot2::aes(shape = kind)
> cp_shapes_fc <- c("flat" = 16, "not flat" = 17)
> ggplot2::ggplot(cp_curves_fc, cp_aes_fc) +
>   ggplot2::geom_line(colour = "#0072B2") +
>   ggplot2::geom_point(
>     data = cp_marks_fc, mapping = cp_marks_aes_fc,
>     colour = "#D55E00", size = 3
>   ) +
>   ggplot2::scale_shape_manual(values = cp_shapes_fc) +
>   ggplot2::facet_wrap(~panel, scales = "free_y") +
>   ggplot2::labs(x = "w", y = NULL, shape = "critical point")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> cp_w_fc = np.linspace(-2, 2, 201)
> cp_curves_fc = [("|w|", np.abs(cp_w_fc), "^"),
>                 ("w^3", cp_w_fc**3, "o"),
>                 ("w^2", cp_w_fc**2, "o")]
> fig, axes = plt.subplots(1, 3, figsize=(7, 3), layout="constrained")
> for ax, (title, values, marker) in zip(axes, cp_curves_fc):
>     ax.plot(cp_w_fc, values, color="#0072B2")
>     ax.plot(0, 0, marker, color="#D55E00", markersize=8)
>     ax.set_title(title)
>     ax.set_xlabel("w")
> plt.show()
> ```
>
> ## R
>
> [![Three panels over w from -2 to 2. Left: the absolute value of w, a V shape with a sharp corner at the origin marked by a vermilion triangle. Middle: w cubed, rising and flat at the origin, marked by a vermilion circle. Right: w squared, a parabola with its lowest point at the origin marked by a vermilion circle.](optimization-critical-points_files/figure-html/critical-point-r-3.png)](optimization-critical-points_files/figure-html/critical-point-r-3.png "Figure 2: These are the functions of Example 2,  with the critical point 0 marked on each. The corner of \mathopen{}\left|w\right|\mathclose{} at 0 is a critical point that is not a flat point (triangle). w^3 and w^2 are flat at 0 (circles).")
>
> ## Python
>
> [![Three panels over w from -2 to 2. Left: the absolute value of w, a V shape with a sharp corner at the origin marked by a vermilion triangle. Middle: w cubed, rising and flat at the origin, marked by a vermilion circle. Right: w squared, a parabola with its lowest point at the origin marked by a vermilion circle.](optimization-critical-points_files/figure-html/critical-point-python-1.png)](optimization-critical-points_files/figure-html/critical-point-python-1.png "Figure 2: These are the functions of Example 2,  with the critical point 0 marked on each. The corner of \mathopen{}\left|w\right|\mathclose{} at 0 is a critical point that is not a flat point (triangle). w^3 and w^2 are flat at 0 (circles).")
>
> Figure 2: These are the [functions](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Example 2](#exm-critical-point), with the [critical point](#def-critical-point) $0$ marked on each. The corner of $\mathopen{}\left|w\right|\mathclose{}$ at $0$ is a critical point that is not a [flat point](#def-flat-point) (triangle). $w^3$ and $w^2$ are flat at $0$ (circles).

> **NOTE:**
>
> **Theorem 1 (Every flat point is a critical point)** If $c$ is a flat point of $f$ ([Definition 1](#def-flat-point)), then $c$ is a critical point of $f$ ([Definition 2](#def-critical-point)).

> **NOTE:**
>
> *Proof*. A flat point $c$ has $f$ differentiable at $c$ and $f'(c) = 0$. The condition “$f'(c) = 0$” is the first alternative in [Definition 2](#def-critical-point), so $c$ is a critical point.

> **NOTE:**
>
> **Example 3 (The flat points of a cubic, and a critical point that is not flat)** For $f(w) = w^3 - 3w$, the derivative is $f'(w) = 3w^2 - 3$. The code differentiates $f$ with [`D()`](https://rdrr.io/r/stats/deriv.html) and evaluates $f'$ at several points. For $g(w) = \mathopen{}\left|w\right|\mathclose{}$, it computes the difference quotients at $0$ from both sides.
>
> ``` downlit
> f_prime <- D(quote(w^3 - 3 * w), "w")
> points <- c(-2, -1, 0, 1, 2)
> derivs <- data.frame(w = points, f_prime = eval(f_prime, list(w = points)))
> derivs
> ```
>
> ``` downlit
> flat <- derivs$w[derivs$f_prime == 0]
>
> h <- c(-1e-3, 1e-3)
> quotients <- abs(h) / h
> quotients
> #> [1] -1  1
> ```
>
> The derivative is $0$ at 2 of the 5 points, namely $w = -1$ and $w = 1$. Both points are [flat points](#def-flat-point) of $f$, since the derivative is $0$ there, so by [Theorem 1](#thm-flat-point-critical) they are [critical points](#def-critical-point). The difference quotients of $g$ at $0$ are -1 from the left and 1 from the right, so $g$ has no derivative at $0$. Thus $0$ is a critical point of $g$ ([Definition 2](#def-critical-point)), but not a flat point.

> **NOTE:**
>
> Show code
>
> ``` downlit
> fpc_w_fk <- seq(-2.5, 2.5, length.out = 201)
> fpc_curve_fk <- tibble::tibble(w = fpc_w_fk, value = fpc_w_fk^3 - 3 * fpc_w_fk)
> fpc_flat_w_fk <- c(-1, 1)
> fpc_flat_value_fk <- fpc_flat_w_fk^3 - 3 * fpc_flat_w_fk
> fpc_flat_fk <- tibble::tibble(w = fpc_flat_w_fk, value = fpc_flat_value_fk)
> fpc_aes_fk <- ggplot2::aes(w, value)
> ggplot2::ggplot(fpc_curve_fk, fpc_aes_fk) +
>   ggplot2::geom_line(colour = "#0072B2") +
>   ggplot2::geom_point(data = fpc_flat_fk, colour = "#D55E00", size = 3) +
>   ggplot2::labs(x = "w", y = "f(w)")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> fpc_w_fk = np.linspace(-2.5, 2.5, 201)
> fpc_flat_fk = np.array([-1, 1])
> fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> ax.plot(fpc_w_fk, fpc_w_fk**3 - 3 * fpc_w_fk, color="#0072B2")
> ax.plot(fpc_flat_fk, fpc_flat_fk**3 - 3 * fpc_flat_fk, "o",
>         color="#D55E00", markersize=8)
> ax.set_xlabel("w")
> ax.set_ylabel("f(w)")
> plt.show()
> ```
>
> ## R
>
> [![Plot of w cubed minus 3w for w from -2.5 to 2.5. The blue curve rises to a local peak of 2 at w of -1, falls to a local trough of -2 at w of 1, then rises again. Vermilion circles mark the two flat points at w of -1 and w of 1.](optimization-critical-points_files/figure-html/flat-point-critical-r-1.png)](optimization-critical-points_files/figure-html/flat-point-critical-r-1.png "Figure 3: The cubic f(w) = w^3 - 3w of Example 3. Its flat points, where f'(w) = 3w^2 - 3 = 0, are w = -1 and w = 1 (circles): a local peak and a local trough.")
>
> ## Python
>
> [![Plot of w cubed minus 3w for w from -2.5 to 2.5. The blue curve rises to a local peak of 2 at w of -1, falls to a local trough of -2 at w of 1, then rises again. Vermilion circles mark the two flat points at w of -1 and w of 1.](optimization-critical-points_files/figure-html/flat-point-critical-python-1.png)](optimization-critical-points_files/figure-html/flat-point-critical-python-1.png "Figure 3: The cubic f(w) = w^3 - 3w of Example 3. Its flat points, where f'(w) = 3w^2 - 3 = 0, are w = -1 and w = 1 (circles): a local peak and a local trough.")
>
> Figure 3: The [cubic](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-cubic-polynomial) $f(w) = w^3 - 3w$ of [Example 3](#exm-flat-point-critical). Its [flat points](#def-flat-point), where $f'(w) = 3w^2 - 3 = 0$, are $w = -1$ and $w = 1$ (circles): a local peak and a local trough.

[Figure 4](#fig-gradient-surface) shows what the sign of a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) says about a cost of one variable:

> **NOTE:**
>
> Code: draw a cost curve and its tangent at three points
>
> ``` downlit
> # The cost has derivative (x - 1)(x - 2.3)(x - 4): a local minimum at 1,
> # a local maximum at 2.3 and a lower minimum at 4.
> cost <- function(x) { # nolint: function_location_linter
>   x^4 / 4 - 7.3 * x^3 / 3 + 7.75 * x^2 - 9.2 * x
> }
> slope <- function(x) { # nolint: function_location_linter
>   (x - 1) * (x - 2.3) * (x - 4)
> }
> x_grid <- seq(-0.1, 4.7, length.out = 401)
> cost_grid <- cost(x_grid)
> # Leave room below the curve for the label under the local minimum.
> cost_range <- range(cost_grid)
> y_limits <- cost_range + c(-1.2, 0)
> # Tangent points: on the fall, at the local minimum, and on the rise.
> tangent_x <- c(0.35, 1, 1.6)
> tangent_y <- cost(tangent_x)
> tangent_slope <- slope(tangent_x)
> half_width <- 0.2
> labels <- expression(
>   frac(dc, dx) < 0,
>   frac(dc, dx) == 0,
>   frac(dc, dx) > 0
> )
> point_colors <- c("red", "black", "red")
> x_title <- "x"
> y_title <- "c(x)"
> label_x <- c(0.45, 0.9, 1.3)
> label_y <- tangent_y + c(0.2, -0.9, 0.7)
> plot(
>   x_grid, cost_grid,
>   type = "l", lwd = 3, xaxt = "n", yaxt = "n", ylim = y_limits,
>   xlab = x_title, ylab = y_title
> )
> segments(
>   tangent_x - half_width, tangent_y - half_width * tangent_slope,
>   tangent_x + half_width, tangent_y + half_width * tangent_slope,
>   col = "red", lwd = 2
> )
> points(tangent_x, tangent_y, pch = 19, col = point_colors)
> text(label_x, label_y, labels, col = "red", pos = 4)
> ```
>
> Code: draw a cost curve and its tangent at three points
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
>
> def cost(x):
>     """A cost whose derivative is (x - 1)(x - 2.3)(x - 4)."""
>     return x**4 / 4 - 7.3 * x**3 / 3 + 7.75 * x**2 - 9.2 * x
>
>
> def slope(x):
>     """The derivative of the cost: zero at 1, 2.3 and 4."""
>     return (x - 1) * (x - 2.3) * (x - 4)
>
>
> x_grid = np.linspace(-0.1, 4.7, 401)
> # Tangent points: on the fall, at the local minimum, and on the rise.
> tangent_x = np.array([0.35, 1.0, 1.6])
> tangent_y = cost(tangent_x)
> half_width = 0.2
> labels = [r"$\frac{dc}{dx} < 0$", r"$\frac{dc}{dx} = 0$", r"$\frac{dc}{dx} > 0$"]
> offsets = [0.2, -0.9, 0.7]
> fig, ax = plt.subplots(figsize=(6, 4));
> ax.plot(x_grid, cost(x_grid), color="black", linewidth=3);
> for x, y, label, offset in zip(tangent_x, tangent_y, labels, offsets):
>     ends = np.array([x - half_width, x + half_width])
>     ax.plot(ends, y + slope(x) * (ends - x), color="red", linewidth=2);
>     ax.plot(x, y, "o", color="black" if label.endswith("= 0$") else "red");
>     ax.text(x + 0.15, y + offset, label, color="red", fontsize=13,
>             verticalalignment="center");
> # Leave room below the curve for the label under the local minimum.
> ax.set_ylim(cost(x_grid).min() - 1.2, cost(x_grid).max() + 0.3);
> ax.set_xticks([]);
> ax.set_yticks([]);
> ax.set_xlabel("x");
> ax.set_ylabel("c(x)");
> ```
>
> ## R
>
> [![A black curve falls steeply to a black point at a shallow local minimum, rises over a small bump, and then falls to a deeper minimum on the right before rising again. Red tangent lines touch the curve at three points: on the steep fall, labeled dc/dx \< 0; flat at the black point, labeled dc/dx = 0; and on the rise toward the bump, labeled dc/dx \> 0.](optimization-critical-points_files/figure-html/unnamed-chunk-2-3.png)](optimization-critical-points_files/figure-html/unnamed-chunk-2-3.png "Figure 4: A cost c of one variable x, with a red tangent line at three points. Where the cost falls, its derivative \frac{d c}{d x} is negative; where it rises, the derivative is positive; and at the local minimum (black point) it is zero. The derivative is also zero at the local maximum and at the lower minimum on the right,  so a zero derivative does not by itself mark the smallest cost.")
>
> ## Python
>
> [![A black curve falls steeply to a black point at a shallow local minimum, rises over a small bump, and then falls to a deeper minimum on the right before rising again. Red tangent lines touch the curve at three points: on the steep fall, labeled dc/dx \< 0; flat at the black point, labeled dc/dx = 0; and on the rise toward the bump, labeled dc/dx \> 0.](optimization-critical-points_files/figure-html/unnamed-chunk-3-1.png)](optimization-critical-points_files/figure-html/unnamed-chunk-3-1.png "Figure 4: A cost c of one variable x, with a red tangent line at three points. Where the cost falls, its derivative \frac{d c}{d x} is negative; where it rises, the derivative is positive; and at the local minimum (black point) it is zero. The derivative is also zero at the local maximum and at the lower minimum on the right,  so a zero derivative does not by itself mark the smallest cost.")
>
> Figure 4: A cost $c$ of one variable $x$, with a red [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) at three [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space). Where the cost falls, its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\frac{d c}{d x}$ is negative; where it rises, the derivative is positive; and at the [local minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) (black point) it is zero. The derivative is also zero at the [local maximum](optimization-optimality.llms.md#def-local-maximizer) and at the lower [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) on the right, so a zero derivative does not by itself mark the smallest cost.

> **NOTE:**
>
> **Theorem 2 (Second derivative test)** Let $c$ be a [flat point](#def-flat-point) of $f$, where the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $f''(c)$ is defined.
>
> - If $f''(c) > 0$, then $f(x) > f(c)$ for every $x \ne c$ in some [open interval](https://morrison-lab.github.io/mcs/sets.html#def-open-interval) around $c$.
> - If $f''(c) < 0$, then $f(x) < f(c)$ for every $x \ne c$ in some open interval around $c$.

> **NOTE:**
>
> *Proof*. Suppose $f''(c) > 0$. Because $f'(c) = 0$, the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $f'$ at $c$ is
>
> $$f''(c) = \lim_{x \to c} \frac{f'(x)}{x - c}.$$
>
> A [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) that is positive forces the [quotient](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) $f'(x)/(x - c)$ to be positive for $x$ near $c$. So $f'(x)$ has the same sign as $x - c$ on some [open interval](https://morrison-lab.github.io/mcs/sets.html#def-open-interval) around $c$. Hence $f' < 0$ to the left of $c$ and $f' > 0$ to the right of $c$, so $f$ is decreasing to the left of $c$ and increasing to the right of $c$. Therefore $f(x) > f(c)$ for every $x \ne c$ in that open interval.
>
> For $f''(c) < 0$, apply the same reasoning to $-f$, since $(-f)''(c) = -f''(c) > 0$. Then $-f(x) > -f(c)$ near $c$, which says $f(x) < f(c)$ near $c$.

> **NOTE:**
>
> **Example 4 (Second derivative test for powers of** $x$) The [function](https://morrison-lab.github.io/mcs/functions.html#def-function) $f(x) = x^2$ has the [flat point](#def-flat-point) $c = 0$ and [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $f''(0) = 2 > 0$, so $0$ is a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) by [Theorem 2](#thm-second-derivative-test).

> **NOTE:**
>
> *Remark 1* (The second derivative test can fail to decide). If $f''(c) = 0$ at a [flat point](#def-flat-point) $c$, the [second derivative test](#thm-second-derivative-test) does not decide: $f$ may be smallest at $c$ among nearby points, largest there, or neither ([Example 5](#exm-second-derivative-test-zero)).

> **NOTE:**
>
> **Example 5 (Three functions with second derivative** $0$ at a flat point) Take $f(x) = x^4$, $g(x) = -x^4$ and $h(x) = x^3$. Each has the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $0$ at $x = 0$:
>
> $$\begin{aligned}
> f'(x) &= 4x^3, & f'(0) &= 0, \\
> g'(x) &= -4x^3, & g'(0) &= 0, \\
> h'(x) &= 3x^2, & h'(0) &= 0.
> \end{aligned}$$
>
> So $0$ is a [flat point](#def-flat-point) of all three. Each has the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $0$ there:
>
> $$\begin{aligned}
> f''(x) &= 12x^2, & f''(0) &= 0, \\
> g''(x) &= -12x^2, & g''(0) &= 0, \\
> h''(x) &= 6x, & h''(0) &= 0.
> \end{aligned}$$
>
> Because the second derivative is $0$ in all three cases, [Theorem 2](#thm-second-derivative-test) does not decide any of them. Yet the three behave differently near $0$ ([Figure 5](#fig-second-derivative-test-zero)):
>
> - $f(x) = x^4 > 0 = f(0)$ for every $x \ne 0$, so $0$ is a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer).
> - $g(x) = -x^4 < 0 = g(0)$ for every $x \ne 0$, so $0$ is a [local maximizer](optimization-optimality.llms.md#def-local-maximizer).
> - $h(x) = x^3$ is negative for $x < 0$ and positive for $x > 0$, so $h(x) < h(0)$ to the left of $0$ and $h(x) > h(0)$ to the right of $0$. Thus $0$ is neither a local minimizer nor a local maximizer.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > sdz_x_fk <- seq(-1, 1, length.out = 201)
> > sdz_labels_fk <- c("x^4", "-x^4", "x^3")
> > sdz_values_fk <- c(sdz_x_fk^4, -sdz_x_fk^4, sdz_x_fk^3)
> > sdz_n_fk <- length(sdz_x_fk)
> > sdz_fn_fk <- rep(sdz_labels_fk, each = sdz_n_fk)
> > sdz_fn_fk <- factor(sdz_fn_fk, levels = sdz_labels_fk)
> > sdz_x_rep_fk <- rep(sdz_x_fk, 3)
> > sdz_curves_fk <- tibble::tibble(
> >   x = sdz_x_rep_fk, value = sdz_values_fk, fn = sdz_fn_fk
> > )
> > sdz_origin_fn_fk <- factor(sdz_labels_fk, levels = sdz_labels_fk)
> > sdz_origin_fk <- tibble::tibble(x = 0, value = 0, fn = sdz_origin_fn_fk)
> > sdz_aes_fk <- ggplot2::aes(x, value)
> > ggplot2::ggplot(sdz_curves_fk, sdz_aes_fk) +
> >   ggplot2::geom_line(colour = "#0072B2") +
> >   ggplot2::geom_point(data = sdz_origin_fk, colour = "#D55E00", size = 3) +
> >   ggplot2::facet_wrap(ggplot2::vars(fn)) +
> >   ggplot2::labs(x = "x", y = "function value")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > sdz_x_fk = np.linspace(-1, 1, 201)
> > sdz_curves_fk = [sdz_x_fk**4, -(sdz_x_fk**4), sdz_x_fk**3]
> > sdz_titles_fk = ["$x^4$", "$-x^4$", "$x^3$"]
> > fig, axes = plt.subplots(1, 3, figsize=(7, 3), layout="constrained")
> > for ax, curve, title in zip(axes, sdz_curves_fk, sdz_titles_fk):
> >     ax.plot(sdz_x_fk, curve, color="#0072B2")
> >     ax.plot(0, 0, "o", color="#D55E00", markersize=8)
> >     ax.set_title(title)
> >     ax.set_xlabel("x")
> > axes[0].set_ylabel("function value")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Three side-by-side plots of a function on x from -1 to 1, each with a vermilion circle at the origin. The first, x to the fourth, is a blue U-shaped curve with its lowest point at the origin. The second, minus x to the fourth, is an upside-down U with its highest point at the origin. The third, x cubed, rises steadily from lower left to upper right, flattening at the origin without turning.](optimization-critical-points_files/figure-html/second-derivative-test-zero-r-3.png)](optimization-critical-points_files/figure-html/second-derivative-test-zero-r-3.png "Figure 5: This figure shows the functions x^4, -x^4 and x^3 of Example 5. All three have a flat point at x = 0 (circles) where the second derivative is 0: a local minimizer, a local maximizer, and neither.")
> >
> > ## Python
> >
> > [![Three side-by-side plots of a function on x from -1 to 1, each with a vermilion circle at the origin. The first, x to the fourth, is a blue U-shaped curve with its lowest point at the origin. The second, minus x to the fourth, is an upside-down U with its highest point at the origin. The third, x cubed, rises steadily from lower left to upper right, flattening at the origin without turning.](optimization-critical-points_files/figure-html/second-derivative-test-zero-python-1.png)](optimization-critical-points_files/figure-html/second-derivative-test-zero-python-1.png "Figure 5: This figure shows the functions x^4, -x^4 and x^3 of Example 5. All three have a flat point at x = 0 (circles) where the second derivative is 0: a local minimizer, a local maximizer, and neither.")
> >
> > Figure 5: This figure shows the [functions](https://morrison-lab.github.io/mcs/functions.html#def-function) $x^4$, $-x^4$ and $x^3$ of [Example 5](#exm-second-derivative-test-zero). All three have a [flat point](#def-flat-point) at $x = 0$ (circles) where the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) is $0$: a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), a [local maximizer](optimization-optimality.llms.md#def-local-maximizer), and neither.

> **NOTE:**
>
> **Definition 3 (Inflection point)** An **inflection point** of a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) $f$ is a point $c$ such that, on some [open interval](https://morrison-lab.github.io/mcs/sets.html#def-open-interval) around $c$, the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $f''$ is positive on one side of $c$ and negative on the other.

> **NOTE:**
>
> *Remark 2* (Inflection points change the curvature). At an [inflection point](#def-inflection-point), the [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) changes between curving up and curving down.

> **NOTE:**
>
> **Example 6 (An inflection point of** $x^3$) For $f(x) = x^3$, the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) is $f''(x) = 6x$, which is negative for $x < 0$ and positive for $x > 0$. So $0$ is an [inflection point](#def-inflection-point) of $f$.
>
> [Figure 6](#fig-inflection-point) shows $f$ and $f''$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > ip_x_ip <- seq(-1, 1, length.out = 201)
> > ip_labels_ip <- c("f(x) = x^3", "f''(x) = 6x")
> > ip_values_ip <- c(ip_x_ip^3, 6 * ip_x_ip)
> > ip_n_ip <- length(ip_x_ip)
> > ip_fn_ip <- rep(ip_labels_ip, each = ip_n_ip)
> > ip_fn_ip <- factor(ip_fn_ip, levels = ip_labels_ip)
> > ip_x_rep_ip <- rep(ip_x_ip, 2)
> > ip_curves_ip <- tibble::tibble(
> >   x = ip_x_rep_ip, value = ip_values_ip, fn = ip_fn_ip
> > )
> > ip_origin_fn_ip <- factor(ip_labels_ip, levels = ip_labels_ip)
> > ip_origin_ip <- tibble::tibble(x = 0, value = 0, fn = ip_origin_fn_ip)
> > ip_aes_ip <- ggplot2::aes(x, value)
> > ip_facet_ip <- ggplot2::vars(fn)
> > ip_curves_ip |>
> >   ggplot2::ggplot() +
> >   ip_aes_ip +
> >   ggplot2::geom_line(colour = "#0072B2") +
> >   ggplot2::geom_point(data = ip_origin_ip, colour = "#D55E00", size = 3) +
> >   ggplot2::facet_wrap(ip_facet_ip, scales = "free_y") +
> >   ggplot2::labs(x = "x", y = "function value")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > ip_x_py = np.linspace(-1, 1, 201)
> > fig, axes = plt.subplots(1, 2, figsize=(6, 3), layout="constrained")
> > axes[0].plot(ip_x_py, ip_x_py**3, color="#0072B2")
> > axes[0].plot([0], [0], "o", color="#D55E00")
> > axes[0].set_title("f(x) = x^3")
> > axes[1].plot(ip_x_py, 6 * ip_x_py, color="#0072B2")
> > axes[1].plot([0], [0], "o", color="#D55E00")
> > axes[1].set_title("f''(x) = 6x")
> > for ax in axes:
> >     ax.set_xlabel("x")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Two side-by-side plots on x from -1 to 1, each with a vermilion circle at the origin. The first, f of x equals x cubed, is a blue curve that bends downward for negative x and upward for positive x. The second, the second derivative 6 x, is a blue straight line that crosses zero at the origin, negative to its left and positive to its right.](optimization-critical-points_files/figure-html/inflection-point-r-3.png)](optimization-critical-points_files/figure-html/inflection-point-r-3.png "Figure 6: The second derivative 6x of f(x) = x^3 in Example 6 changes sign at 0, from negative to positive. So the curve f changes from bending downward to bending upward at the inflection point 0.")
> >
> > ## Python
> >
> > [![Two side-by-side plots on x from -1 to 1, each with a vermilion circle at the origin. The first, f of x equals x cubed, is a blue curve that bends downward for negative x and upward for positive x. The second, the second derivative 6 x, is a blue straight line that crosses zero at the origin, negative to its left and positive to its right.](optimization-critical-points_files/figure-html/inflection-point-python-1.png)](optimization-critical-points_files/figure-html/inflection-point-python-1.png "Figure 6: The second derivative 6x of f(x) = x^3 in Example 6 changes sign at 0, from negative to positive. So the curve f changes from bending downward to bending upward at the inflection point 0.")
> >
> > Figure 6: The [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $6x$ of $f(x) = x^3$ in [Example 6](#exm-inflection-point) changes sign at $0$, from negative to positive. So the curve $f$ changes from bending downward to bending upward at the [inflection point](#def-inflection-point) $0$.

> **NOTE:**
>
> **Theorem 3 (First derivative test: a function is smallest at a point where it stops falling and starts rising)** Let $f$ be a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) that is [continuous on a closed interval](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) $[a, b]$, let $c$ be a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) strictly inside that [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval), $c \in (a, b)$, and let $f$ be [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) every point of $(a, b)$ except at most [finitely many](https://morrison-lab.github.io/mcs/functions.html#def-finite-set). If the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $f'$ is nonpositive to the left of $c$ and nonnegative to the right of $c$, wherever $f'$ [exists](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit), then $f(c)$ is the smallest value of $f$ on $[a, b]$:
>
> $$\begin{aligned}
> &\mathopen{}\left(f'(x) \le 0 \text{ for } x \in (a, c) \text{ and } f'(x) \ge 0 \text{ for } x \in (c, b)\right)\mathclose{} \\
> &\quad \implies f(c) \le f(x) \text{ for every } x \in [a, b].
> \end{aligned}
> \tag{1}$$
>
> In particular, $c$ is a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) of $f$ [\[2\]](#ref-wikipedia_derivative_test).

> **NOTE:**
>
> *Proof*. Take $x$ in $(c, b]$. List the [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of $(c, x)$ where $f$ is not [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable), and add $c$ and $x$, to get $c = t_0 < t_1 < \cdots < t_k = x$. On each piece $[t_{i - 1}, t_i]$, $f$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), and [differentiable on](https://morrison-lab.github.io/mds/calculus-integration.html#def-differentiable-on) $(t_{i - 1}, t_i)$, so the mean value [theorem](https://morrison-lab.github.io/mcs/proof-writing.html#def-theorem) [\[3\]](#ref-wikipedia_mean_value_theorem) gives a point $\xi_i$ in $(t_{i - 1}, t_i)$ with
>
> $$f(t_i) - f(t_{i - 1}) = f'(\xi_i) \mathopen{}\left(t_i - t_{i - 1}\right)\mathclose{}.
> \tag{2}$$
>
> Here $f'(\xi_i) \ge 0$ and $t_i - t_{i - 1} > 0$, so each difference $f(t_i) - f(t_{i - 1})$ is at least $0$. Adding the $k$ differences gives
>
> $$\begin{aligned}
> f(x) - f(c) &= \sum_{i = 1}^{k} \mathopen{}\left(f(t_i) - f(t_{i - 1})\right)\mathclose{} \\
> &\ge 0.
> \end{aligned}
> \tag{3}$$
>
> For $x$ in $[a, c)$, the same [argument](https://morrison-lab.github.io/mcs/proof-writing.html#def-logical-argument) on the pieces of $[x, c]$, where $f' \le 0$, gives $f(c) - f(x) \le 0$. In both cases $f(c) \le f(x)$.

> **NOTE:**
>
> **Example 7 (The first derivative test decides where the second derivative test cannot)**  
>
> - $f(x) = x^4$ has the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $0$ at its [flat point](#def-flat-point) $0$, so the [second derivative test](#thm-second-derivative-test) does not decide it ([Example 5](#exm-second-derivative-test-zero)). Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $f'(x) = 4x^3$ is negative for $x < 0$ and positive for $x > 0$, so the [first derivative test](#thm-first-derivative-test) says that $f$ is smallest at $0$ on every [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval) around $0$.
> - $g(w) = \mathopen{}\left|w\right|\mathclose{}$ is not [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $0$, so neither the flat-point condition nor the second derivative test applies there. The first derivative test allows a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) without a derivative: $g'(w) = -1$ for $w < 0$ and $g'(w) = 1$ for $w > 0$, so $g$ is smallest at $0$.
>
> [Figure 5](#fig-second-derivative-test-zero) draws $x^4$, and [Figure 2](#fig-critical-point) draws $\mathopen{}\left|w\right|\mathclose{}$.

> **NOTE:**
>
> *Remark 3* (The first derivative test needs the signs on both sides). $h(x) = x^3$ has the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $h'(x) = 3x^2 \ge 0$ on both sides of $0$. For $x < 0$, $h'(x) > 0$, so $h'$ is not nonpositive to the left of $0$, and the condition of the [first derivative test](#thm-first-derivative-test) fails there. $0$ is not a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) of $h$, since $h(x) < 0 = h(0)$ for every $x < 0$ ([Example 5](#exm-second-derivative-test-zero)).

> **NOTE:**
>
> **Theorem 4 (A local minimizer has a nonpositive left-hand derivative and a nonnegative right-hand derivative)** Let $c$ be a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) of a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) $f$ defined on an [open interval](https://morrison-lab.github.io/mcs/sets.html#def-open-interval) containing $c$, and suppose both [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) of $f$ at $c$ exist. Then the [left-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-derivative) is at most $0$, and the [right-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-derivative) is at least $0$:
>
> $$\begin{aligned}
> f'_-(c) &\le 0, \\
> f'_+(c) &\ge 0.
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> *Proof*. $c$ is a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), so $f(c + h) - f(c) \ge 0$ for every $h$ close enough to $0$. For such an $h > 0$, the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) $\mathopen{}\left(f(c + h) - f(c)\right)\mathclose{} / h$ is a nonnegative number over a positive one, so it is at least $0$. Its [right-hand limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-limit) as $h \to 0^+$ is $f'_+(c)$, and a [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of numbers that are all at least $0$ is at least $0$, so $f'_+(c) \ge 0$. For such an $h < 0$, the difference quotient is a nonnegative number over a negative one, so it is at most $0$, and its [left-hand limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-limit) $f'_-(c)$ is at most $0$.

> **NOTE:**
>
> **Example 8 (A corner that is not a local minimizer)** Take $f(w) = \mathopen{}\left|w\right|\mathclose{} - 2w + w^2$. For $h > 0$, $f(h) = h - 2h + h^2 = -h + h^2$, and for $h < 0$, $f(h) = -h - 2h + h^2 = -3h + h^2$. So the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) $\mathopen{}\left(f(h) - f(0)\right)\mathclose{} / h$ is $-1 + h$ for $h > 0$ and $-3 + h$ for $h < 0$, and the [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) at $0$ are
>
> $$\begin{aligned}
> f'_+(0) &= -1, \\
> f'_-(0) &= -3.
> \end{aligned}
> \tag{5}$$
>
> The [right-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-derivative) is negative, so by [Theorem 4](#thm-one-sided-derivative-necessary), $0$ is not a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) of $f$. Directly: $f(h) = h \mathopen{}\left(h - 1\right)\mathclose{} < 0 = f(0)$ for every $h$ in $(0, 1)$. The left panel of [Figure 7](#fig-one-sided-derivative-test), after the next example, draws $f$.

> **NOTE:**
>
> **Theorem 5 (A negative left-hand derivative and a positive right-hand derivative give a strict local minimum)** Let $f$ be a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) defined on an [open interval](https://morrison-lab.github.io/mcs/sets.html#def-open-interval) containing $c$, whose [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) at $c$ exist. If the [left-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-derivative) is negative and the [right-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-derivative) is positive, then some open interval $I$ around $c$ has $f(x) > f(c)$ at every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $x$ of $I$ other than $c$:
>
> $$\mathopen{}\left(f'_-(c) < 0 \text{ and } f'_+(c) > 0\right)\mathclose{}
> \implies
> f(x) > f(c) \text{ for every } x \in I \setminus {\mathopen{}\left\{c\right\}\mathclose{}}.
> \tag{6}$$

> **NOTE:**
>
> *Proof*. The [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) $\mathopen{}\left(f(c + h) - f(c)\right)\mathclose{} / h$ has the positive [right-hand limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-limit) $f'_+(c)$ as $h \to 0^+$, so it is positive for every $h > 0$ close enough to $0$. For such an $h$, the [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) $h$ is positive, so the [numerator](https://morrison-lab.github.io/mds/algebra-sums.html#def-numerator) $f(c + h) - f(c)$ is positive too.
>
> The difference quotient has the negative [left-hand limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-limit) $f'_-(c)$ as $h \to 0^-$, so it is negative for every $h < 0$ close enough to $0$. For such an $h$, the denominator $h$ is negative, so the numerator $f(c + h) - f(c)$ is positive. In both cases $f(c + h) > f(c)$.

> **NOTE:**
>
> **Example 9 (A corner that is a strict local minimizer)** Take $f(w) = \mathopen{}\left|w\right|\mathclose{} - w/2 + w^2$. For $h > 0$, $f(h) = h/2 + h^2$, and for $h < 0$, $f(h) = -3h/2 + h^2$. So the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) $\mathopen{}\left(f(h) - f(0)\right)\mathclose{} / h$ is $1/2 + h$ for $h > 0$ and $-3/2 + h$ for $h < 0$, and the [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) at $0$ are
>
> $$\begin{aligned}
> f'_+(0) &= 1/2, \\
> f'_-(0) &= -3/2.
> \end{aligned}
> \tag{7}$$
>
> The [left-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-derivative) is negative and the [right-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-derivative) is positive, so by [Theorem 5](#thm-one-sided-derivative-strict), $f(w) > f(0)$ for every $w \ne 0$ near $0$. The middle panel of [Figure 7](#fig-one-sided-derivative-test) draws $f$ with a half-line of each [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) leaving the corner.

> **NOTE:**
>
> Show code
>
> ``` downlit
> osd_w <- seq(-1, 1, length.out = 201)
> osd_labels <- c("|w| - 2w + w^2", "|w| - w/2 + w^2", "max(w^2, w^2 + w)")
> osd_abs <- abs(osd_w)
> osd_sq <- osd_w^2
> osd_max <- pmax(osd_sq, osd_sq + osd_w)
> osd_values <- c(
>   osd_abs - 2 * osd_w + osd_sq, osd_abs - osd_w / 2 + osd_sq, osd_max
> )
> osd_n <- length(osd_w)
> osd_fn <- rep(osd_labels, each = osd_n)
> osd_fn <- factor(osd_fn, levels = osd_labels)
> osd_w_rep <- rep(osd_w, 3)
> osd_curves <- tibble::tibble(
>   w = osd_w_rep, value = osd_values, fn = osd_fn
> ) |>
>   labelled::set_variable_labels(value = "function value")
> # one-sided slopes at 0: left-hand derivative, then right-hand derivative
> osd_slope_left <- c(-3, -3 / 2, 0)
> osd_slope_right <- c(-1, 1 / 2, 1)
> osd_end_left <- tibble::tibble(
>   w = -1, value = -osd_slope_left, fn = osd_labels, side = "left"
> )
> osd_end_right <- tibble::tibble(
>   w = 1, value = osd_slope_right, fn = osd_labels, side = "right"
> )
> osd_corner_left <- tibble::tibble(
>   w = 0, value = 0, fn = osd_labels, side = "left"
> )
> osd_corner_right <- tibble::tibble(
>   w = 0, value = 0, fn = osd_labels, side = "right"
> )
> osd_half_lines <- dplyr::bind_rows(
>   osd_end_left, osd_corner_left, osd_corner_right, osd_end_right
> )
> osd_half_lines$fn <- factor(osd_half_lines$fn, levels = osd_labels)
> osd_half_aes <- ggplot2::aes(group = side)
> osd_curves |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = w, y = value) +
>   ggplot2::geom_line(colour = "#0072B2", linewidth = 1) +
>   ggplot2::geom_line(
>     data = osd_half_lines, mapping = osd_half_aes,
>     colour = "#D55E00", linetype = "dashed"
>   ) +
>   ggplot2::facet_wrap(ggplot2::vars(fn))
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> osd_w = np.linspace(-1, 1, 201)
> osd_curves = [np.abs(osd_w) - 2 * osd_w + osd_w**2,
>               np.abs(osd_w) - osd_w / 2 + osd_w**2,
>               np.maximum(osd_w**2, osd_w**2 + osd_w)]
> osd_titles = ["$|w| - 2w + w^2$", "$|w| - w/2 + w^2$",
>               "$\\max(w^2, w^2 + w)$"]
> # one-sided slopes at 0: left-hand derivative, then right-hand derivative
> osd_slopes = [(-3, -1), (-1.5, 0.5), (0, 1)]
> fig, axes = plt.subplots(1, 3, figsize=(7, 3), layout="constrained")
> for ax, curve, title, (left, right) in zip(axes, osd_curves, osd_titles,
>                                            osd_slopes):
>     ax.plot(osd_w, curve, color="#0072B2", linewidth=2)
>     ax.plot([-1, 0], [-left, 0], "--", color="#D55E00")
>     ax.plot([0, 1], [0, right], "--", color="#D55E00")
>     ax.set_title(title)
>     ax.set_xlabel("w")
> axes[0].set_ylabel("function value")
> plt.show()
> ```
>
> ## R
>
> [![Three panels over w from -1 to 1, each a blue curve with a corner at the origin and two dashed vermilion half-lines leaving the corner, one to the left and one to the right, each touching the curve at the corner and bending away from it. Left: absolute value of w minus 2 w plus w squared, which falls steeply into the corner and keeps falling just to its right, along a half-line of slope -1, so the origin is not its lowest point. Middle: absolute value of w minus w over 2 plus w squared, which falls into the corner and rises out of it along a half-line of slope 1/2, so the origin is its lowest point. Right: the maximum of w squared and w squared plus w, a parabola on the left whose half-line is flat, and a steeper curve on the right, with its lowest point at the origin.](optimization-critical-points_files/figure-html/one-sided-derivative-test-r-3.png)](optimization-critical-points_files/figure-html/one-sided-derivative-test-r-3.png "Figure 7: ")
>
> ## Python
>
> [![Three panels over w from -1 to 1, each a blue curve with a corner at the origin and two dashed vermilion half-lines leaving the corner, one to the left and one to the right, each touching the curve at the corner and bending away from it. Left: absolute value of w minus 2 w plus w squared, which falls steeply into the corner and keeps falling just to its right, along a half-line of slope -1, so the origin is not its lowest point. Middle: absolute value of w minus w over 2 plus w squared, which falls into the corner and rises out of it along a half-line of slope 1/2, so the origin is its lowest point. Right: the maximum of w squared and w squared plus w, a parabola on the left whose half-line is flat, and a steeper curve on the right, with its lowest point at the origin.](optimization-critical-points_files/figure-html/one-sided-derivative-test-python-1.png)](optimization-critical-points_files/figure-html/one-sided-derivative-test-python-1.png "Figure 7: ")
>
> The [functions](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Example 8](#exm-one-sided-derivative-necessary), [Example 9](#exm-one-sided-derivative-strict) and the [convex corner example](optimization-convexity.llms.md#exm-one-sided-derivative-convex) on a later page, each with a corner at $0$. The dashed half-lines leave the corner with the [slopes](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of the [left-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-derivative) and the [right-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-derivative).
>
> - **Left panel:** the right half-line falls, so $0$ is not the lowest [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) near the corner.
> - **Middle panel:** the left half-line rises to the left, and the right half-line rises to the right, so $0$ is the lowest point near the corner.
> - **Right panel:** the left half-line is flat, so the strict test does not decide, and convexity shows that $0$ is the lowest point.
>
> Figure 7

> **NOTE:**
>
> **Exercise 8 (A corner of a sum of absolute values)** A [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) prediction $w$ of the three outcomes $1$, $2$ and $4$ has the total absolute error
>
> $$f(w) = \mathopen{}\left|w - 1\right|\mathclose{} + \mathopen{}\left|w - 2\right|\mathclose{} + \mathopen{}\left|w - 4\right|\mathclose{}.
> \tag{8}$$
>
> The [function](https://morrison-lab.github.io/mcs/functions.html#def-function) $f$ has a corner at each outcome, so the [second derivative test](#thm-second-derivative-test) cannot say which prediction makes it smallest.
>
> > **TIP:**
> >
> > Near $2$, two of the three terms have no corner. Find the [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) of the third term from the [one-sided derivatives of the absolute value](https://morrison-lab.github.io/mds/calculus-derivatives.html#exm-one-sided-derivative), and compare them with [Theorem 5](#thm-one-sided-derivative-strict).
>
> Use the [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) of $f$ at $w = 2$ to decide whether $f(w) > f(2)$ for every $w \ne 2$ near $2$.

> **NOTE:**
>
> *Solution 8*. Yes: $f(w) > f(2)$ for every $w \ne 2$ near $2$.
>
> For $w \in (1, 4)$, $\mathopen{}\left|w - 1\right|\mathclose{} = w - 1$ and $\mathopen{}\left|w - 4\right|\mathclose{} = 4 - w$, so near $2$,
>
> $$\begin{aligned}
> f(w) &= (w - 1) + \mathopen{}\left|w - 2\right|\mathclose{} + (4 - w) \\
> &= 3 + \mathopen{}\left|w - 2\right|\mathclose{}.
> \end{aligned}
> \tag{9}$$
>
> The term $\mathopen{}\left|w - 2\right|\mathclose{}$ has a corner at $2$ with [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) $1$ to the right and $-1$ to the left, [as](https://morrison-lab.github.io/mds/calculus-derivatives.html#exm-one-sided-derivative) $\mathopen{}\left|w\right|\mathclose{}$ has at $0$, so the [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) of $f$ at $2$ are
>
> $$\begin{aligned}
> f'_+(2) &= 1, \\
> f'_-(2) &= -1.
> \end{aligned}
> \tag{10}$$
>
> The [left-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-derivative) is negative and the [right-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-derivative) is positive, so by [Theorem 5](#thm-one-sided-derivative-strict), $f(w) > f(2)$ for every $w \ne 2$ near $2$.

> **NOTE:**
>
> **Exercise 9 (The best constant prediction under absolute error)** Take the total absolute error $f(w) = \mathopen{}\left|w - 1\right|\mathclose{} + \mathopen{}\left|w - 2\right|\mathclose{} + \mathopen{}\left|w - 4\right|\mathclose{}$ of [Exercise 8](#exr-sum-abs-one-sided). [Solution 8](#sol-sum-abs-one-sided) shows only that $2$ beats the predictions near it.
>
> > **TIP:**
> >
> > Find the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $f$ on each [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval) between the corners $1$, $2$ and $4$, and check the signs that the [first derivative test](#thm-first-derivative-test) asks for.
>
> Use the [first derivative test](#thm-first-derivative-test) to decide whether $f(2) \le f(w)$ for every [real](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers) $w$.

> **NOTE:**
>
> *Solution 9*. Yes: $f(2) \le f(w)$ for every [real](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers) $w$, so $2$ is the best [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) prediction under absolute error.
>
> Away from $1$, $2$ and $4$, each term $\mathopen{}\left|w - k\right|\mathclose{}$ has [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $-1$ for $w < k$ and $1$ for $w > k$, so the derivative of $f$ is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of three such [slopes](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope), as in [Table 1](#tbl-sum-abs-slopes).
>
> > **NOTE:**
> >
> > | [Interval](https://morrison-lab.github.io/mcs/sets.html#def-interval) | $f'(w)$ |
> > |----|----|
> > | $w < 1$ | $-3$ |
> > | $w \in (1, 2)$ | $-1$ |
> > | $w \in (2, 4)$ | $1$ |
> > | $w > 4$ | $3$ |
> >
> > Table 1: The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $f$ on each [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval) between its corners.
>
> Each term $\mathopen{}\left|w - k\right|\mathclose{}$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), so $f$ is continuous everywhere, and $f$ is [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) except at the three corners. Take any $a < 1$ and $b > 4$. On $(a, 2)$, $f'(w)$ is $-3$ or $-1$ wherever it [exists](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit), so it is at most $0$, and on $(2, b)$ it is $1$ or $3$, so it is at least $0$. The [first derivative test](#thm-first-derivative-test) then gives $f(2) \le f(w)$ for every $w$ in $[a, b]$. Every [real](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers) $w$ lies in such an [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval), so $f(2) = 3 \le f(w)$ for every real $w$.
>
> [Figure 8](#fig-sum-abs) draws $f$: it falls with [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) $-3$, then $-1$, rises with slope $1$, then $3$, and is lowest at $2$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # total absolute error of the constant prediction w for the outcomes 1, 2, 4
> > sa_w <- seq(0, 5, length.out = 501)
> > sa_value <- abs(sa_w - 1) + abs(sa_w - 2) + abs(sa_w - 4)
> > sa_curve <- tibble::tibble(w = sa_w, value = sa_value) |>
> >   labelled::set_variable_labels(value = "total absolute error f(w)")
> > sa_min <- tibble::tibble(w = 2, value = 3)
> > sa_curve |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = w, y = value) +
> >   ggplot2::geom_line(colour = "#0072B2", linewidth = 1) +
> >   ggplot2::geom_point(data = sa_min, colour = "#D55E00", size = 3)
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > # total absolute error of the constant prediction w for the outcomes 1, 2, 4
> > sa_w = np.linspace(0, 5, 501)
> > sa_value = np.abs(sa_w - 1) + np.abs(sa_w - 2) + np.abs(sa_w - 4)
> > fig, ax = plt.subplots(figsize=(5, 3), layout="constrained")
> > ax.plot(sa_w, sa_value, color="#0072B2", linewidth=2)
> > ax.plot(2, 3, "o", color="#D55E00", markersize=8)
> > ax.set_xlabel("w")
> > ax.set_ylabel("total absolute error f(w)")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A blue piecewise-linear curve of the total absolute error against the prediction w, from w = 0 to w = 5. It falls steeply to a corner at w = 1, falls gently to its lowest point, 3, at w = 2, marked by a vermilion circle, rises gently to a corner at w = 4, and then rises steeply.](optimization-critical-points_files/figure-html/sum-abs-r-3.png)](optimization-critical-points_files/figure-html/sum-abs-r-3.png "Figure 8: The total absolute error f(w) of Exercise 8,  with its minimum f(2) = 3 marked.")
> >
> > ## Python
> >
> > [![A blue piecewise-linear curve of the total absolute error against the prediction w, from w = 0 to w = 5. It falls steeply to a corner at w = 1, falls gently to its lowest point, 3, at w = 2, marked by a vermilion circle, rises gently to a corner at w = 4, and then rises steeply.](optimization-critical-points_files/figure-html/sum-abs-python-1.png)](optimization-critical-points_files/figure-html/sum-abs-python-1.png "Figure 8: The total absolute error f(w) of Exercise 8,  with its minimum f(2) = 3 marked.")
> >
> > Figure 8: The total absolute error $f(w)$ of [Exercise 8](#exr-sum-abs-one-sided), with its [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) $f(2) = 3$ marked.

> **NOTE:**
>
> **Exercise 10 (Maximizing a gamma-family kernel)** Adapted from Miller [\[4\]](#ref-problifesavercalc), Question 1.1.10.
>
> The [gamma density](https://en.wikipedia.org/wiki/Gamma_distribution) with shape $a > 0$ has the [kernel](https://morrison-lab.github.io/pds/random-variables.html#def-kernel) $x^{a-1} e^{-x}$ on $[0, \infty)$. [A kernel has the same mode as its density](https://morrison-lab.github.io/pds/random-variables.html#thm-kernel-same-mode), so maximizing the kernel finds the [mode](https://morrison-lab.github.io/pds/random-variables.html#def-mode) of the gamma density without computing the [normalizing constant](https://morrison-lab.github.io/pds/random-variables.html#def-normalizing-constant).
>
> For shape $a = 5$, the kernel is
>
> $$f(x) = x^4 e^{-x}.$$
>
> Find the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of $f$ on $[0, \infty)$.

> **NOTE:**
>
> *Solution 10*. Differentiate using the product rule:
>
> $$\begin{aligned}
> f'(x)
> &= 4x^3 e^{-x} - x^4 e^{-x} \\
> &= x^3 e^{-x}(4 - x)
> \end{aligned}$$
>
> On $[0, \infty)$, $e^{-x} > 0$, so $f'(x) = 0$ only at $x = 0$ and $x = 4$.
>
> Evaluate $f$ at the boundary and critical points:
>
> - At $x = 0$: $f(0) = 0$.
>
> - At $x = 4$:
>
>   $$\begin{aligned}
>   f(4) &= 4^4 e^{-4} \\
>   &= 256 e^{-4} \\
>   &\approx 4.6888.
>   \end{aligned}$$
>
> - As $x \to \infty$: exponential decay dominates polynomial growth, so $\lim_{x \to \infty} x^4 e^{-x} = 0$.
>
> Since $f(x) \ge 0$ for all $x \ge 0$ and $f(4) > 0$, the global maximum occurs at $x = 4$, with maximum value $256/e^4$.

> **NOTE:**
>
> **Exercise 11 (Classifying critical points with the second derivative test)** Adapted from Miller [\[4\]](#ref-problifesavercalc), Question 1.1.11.
>
> An [optimization algorithm](optimization-constrained.llms.md#def-optimization-algorithm) such as [Newton’s method](optimization-newton.llms.md#def-newton-method) or [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) can stop at a [critical point](#def-critical-point), which may be a [local maximum](optimization-optimality.llms.md#def-local-maximizer), a [local minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), or neither. The [second derivative test](#thm-second-derivative-test) tells these apart.
>
> Consider the [cubic](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-cubic-polynomial)
>
> $$f(x) = 4x^3 - 3x^2.$$
>
> Find its critical points, and decide whether each is a local maximum, a local minimum, or an [inflection point](#def-inflection-point).

> **NOTE:**
>
> *Solution 11*. Compute the first derivative:
>
> $$\begin{aligned}
> f'(x)
> &= 12x^2 - 6x \\
> &= 6x(2x - 1)
> \end{aligned}$$
>
> Setting $f'(x) = 0$ gives critical points at $x = 0$ and $x = 1/2$.
>
> Compute the second derivative:
>
> $$f''(x) = 24x - 6$$
>
> Apply the second derivative test at each critical point:
>
> - At $x = 0$: $f''(0) = -6 < 0$, so $x = 0$ is a strict local maximum.
>
> - At $x = 1/2$:
>
>   $$\begin{aligned}
>   f''(1/2) &= 24(1/2) - 6 \\
>   &= 6 \\
>   &> 0,
>   \end{aligned}$$
>
>   so $x = 1/2$ is a strict local minimum.
>
> Inflection points occur where the second derivative changes sign ($f''(x) = 0$ at $x = 1/4$). Because $f''$ is non-zero at both critical points, neither is an inflection point.

# Definitions on this page

- [Definition 1 (Flat point (stationary point))](#def-flat-point)
- [Definition 2 (Critical point)](#def-critical-point)
- [Definition 3 (Inflection point)](#def-inflection-point)

Back to top

## References

\[1\]

Wikipedia contributors, “Stationary point — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Stationary_point>

\[2\]

Wikipedia contributors, “Derivative test — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Derivative_test>

\[3\]

Wikipedia contributors, “Mean value theorem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Mean_value_theorem>

\[4\]

S. J. Miller, *The probability lifesaver: Calculus review problems*. 2016. Available: <https://web.williams.edu/Mathematics/sjmiller/public_html/probabilitylifesaver/index.htm#:~:text=http%3A//web.williams.edu/Mathematics/sjmiller/public_html/probabilitylifesaver/supplementalchap_calcreview.pdf>
