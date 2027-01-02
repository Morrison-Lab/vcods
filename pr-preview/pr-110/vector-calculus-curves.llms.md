# Length and Curvature of a Curve

Code

Published

Last modified: 2027-01-02 02:11:46 (PST)

# 1 Parametric curves

> **NOTE:**
>
> **Definition 1 (Parametric curve)** A **parametric curve** is a [vector-valued function](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-vector-valued) of a number $t$ in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), whose entries have [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) [derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) [\[1\]](#ref-wikipedia_parametric_equation), [\[2\]](#ref-wiktionary_curve):
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t) \stackrel{\text{def}}{=}{(r_1(t), \ldots, r_p(t))}^{\top}
> \tag{1}$$
>
> Its derivative $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)$ is the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of the derivatives of its entries.

> **NOTE:**
>
> **Example 1 (One turn around a circle)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t) = {({\cos\mathopen{}\left(t\right)\mathclose{}}, {\sin\mathopen{}\left(t\right)\mathclose{}})}^{\top}$ for $t$ from $0$ to $2\pi$. This [parametric curve](#def-parametric-curve) goes once around the [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) of radius $1$. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)$ is
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t) = {(-{\sin\mathopen{}\left(t\right)\mathclose{}}, {\cos\mathopen{}\left(t\right)\mathclose{}})}^{\top}.
> \tag{2}$$
>
> [Figure 1](#fig-parametric-curve) shows the derivative at six [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space). Each arrow follows the circle.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > turns <- seq(
> >   from = 0,
> >   to = 2 * pi,
> >   length.out = 201
> > )
> > circle_rows <- tibble::tibble(turn = turns) |>
> >   dplyr::mutate(
> >     first = cos(turn),
> >     second = sin(turn)
> >   ) |>
> >   labelled::set_variable_labels(
> >     first = "First entry",
> >     second = "Second entry"
> >   )
> > marked_rows <- tibble::tibble(turn = 0:5) |>
> >   dplyr::mutate(
> >     first = cos(turn),
> >     second = sin(turn),
> >     first_end = first - 0.5 * second,
> >     second_end = second + 0.5 * first,
> >     name = turn
> >   )
> > head_length <- ggplot2::unit(
> >   x = 0.1,
> >   units = "inches"
> > )
> > arrow_head <- ggplot2::arrow(length = head_length)
> > circle_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_path() +
> >   ggplot2::geom_segment(
> >     data = marked_rows,
> >     mapping = ggplot2::aes(
> >       xend = first_end,
> >       yend = second_end
> >     ),
> >     colour = "#0072B2",
> >     arrow = arrow_head
> >   ) +
> >   ggplot2::geom_point(data = marked_rows) +
> >   ggplot2::geom_text(
> >     data = marked_rows,
> >     mapping = ggplot2::aes(
> >       x = 0.85 * first,
> >       y = 0.85 * second,
> >       label = name
> >     )
> >   ) +
> >   ggplot2::coord_equal()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > turns = np.linspace(0, 2 * np.pi, 201)
> > marks = np.arange(6)
> > first = np.cos(marks)
> > second = np.sin(marks)
> >
> > fig, ax = plt.subplots(figsize=(5, 5), layout="constrained")
> > across = np.cos(turns)
> > up = np.sin(turns)
> > ax.plot(across, up, color="black")
> > ax.quiver(
> >     first,
> >     second,
> >     -second / 2,
> >     first / 2,
> >     color="#0072B2",
> >     angles="xy",
> >     scale_units="xy",
> >     scale=1,
> > )
> > ax.plot(first, second, "ko")
> > for mark in marks:
> >     ax.text(0.8 * first[mark], 0.8 * second[mark], f"{mark}")
> > ax.margins(0.2)
> > ax.set_aspect("equal")
> > ax.set_xlabel("First entry")
> > ax.set_ylabel("Second entry")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A circle of radius 1 with six dots labeled 0 to 5, in order counterclockwise from the right end. A blue arrow starts at each dot, points along the circle, and leads toward the next dot.](vector-calculus-curves_files/figure-html/parametric-curve-r-1.png)](vector-calculus-curves_files/figure-html/parametric-curve-r-1.png "Figure 1: The parametric curve {({\cos\mathopen{}\left(t\right)\mathclose{}}, {\sin\mathopen{}\left(t\right)\mathclose{}})}^{\top} with dots at t = 0, 1, \ldots, 5. Each arrow is half as long as the derivative at its dot, because full arrows would overlap.")
> >
> > ## Python
> >
> > [![A circle of radius 1 with six dots labeled 0 to 5, in order counterclockwise from the right end. A blue arrow starts at each dot, points along the circle, and leads toward the next dot.](vector-calculus-curves_files/figure-html/parametric-curve-python-1.png)](vector-calculus-curves_files/figure-html/parametric-curve-python-1.png "Figure 1: The parametric curve {({\cos\mathopen{}\left(t\right)\mathclose{}}, {\sin\mathopen{}\left(t\right)\mathclose{}})}^{\top} with dots at t = 0, 1, \ldots, 5. Each arrow is half as long as the derivative at its dot, because full arrows would overlap.")
> >
> > Figure 1: The [parametric curve](#def-parametric-curve) ${({\cos\mathopen{}\left(t\right)\mathclose{}}, {\sin\mathopen{}\left(t\right)\mathclose{}})}^{\top}$ with dots at $t = 0, 1, \ldots, 5$. Each arrow is half as long as the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at its dot, because full arrows would overlap.

# 2 Arc length

> **NOTE:**
>
> **Definition 2 (Arc length)** The **arc length** of a [parametric curve](#def-parametric-curve) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t)$ with $t$ in $[\alpha, \beta]$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of the [norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) of its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)$ [\[3\]](#ref-wikipedia_arc_length), [\[4\]](#ref-wiktionary_arc_length):
>
> $$L \stackrel{\text{def}}{=}\int_{\alpha}^{\beta} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)\right\rVert\mathclose{} \,dt
> \tag{3}$$
>
> If $t$ is time, then the norm of the derivative is the speed.

> **NOTE:**
>
> **Example 2 (A curve with an exact arc length)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t) = {(t^2, t^3)}^{\top}$ for $t$ from $0$ to $1$. The [norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) of its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) ${(2t, 3t^2)}^{\top}$ is $t \sqrt{4 + 9t^2}$. So [the arc length](#def-arc-length) is
>
> $$\begin{aligned}
> \int_0^1 t \sqrt{4 + 9t^2} \,dt
> &= \left.{\frac{1}{27} \mathopen{}\left(4 + 9t^2\right)\mathclose{}^{3/2}}\right|_{t = 0}^{t = 1}
> \\
> &= \frac{13\sqrt{13} - 8}{27}.
> \end{aligned}
> \tag{4}$$
>
> This number is about $1.440$. [Figure 2](#fig-arc-length) shows a check. Two [line segments](https://morrison-lab.github.io/mds/algebra-convexity.html#def-line-segment) that join three [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the curve are about $1.432$ long in total.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > times <- seq(
> >   from = 0,
> >   to = 1,
> >   by = 0.01
> > )
> > curve_rows <- tibble::tibble(time = times) |>
> >   dplyr::mutate(
> >     first = time^2,
> >     second = time^3
> >   ) |>
> >   labelled::set_variable_labels(
> >     first = "First entry",
> >     second = "Second entry"
> >   )
> > joint_rows <- curve_rows |>
> >   dplyr::filter(dplyr::row_number() %% 50 == 1)
> > curve_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_path() +
> >   ggplot2::geom_path(
> >     data = joint_rows,
> >     colour = "#D55E00",
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(
> >     data = joint_rows,
> >     colour = "#D55E00"
> >   ) +
> >   ggplot2::coord_equal()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > times = np.linspace(0, 1, 101)
> > joints = np.linspace(0, 1, 3)
> >
> > fig, ax = plt.subplots(figsize=(5, 5), layout="constrained")
> > ax.plot(times**2, times**3, color="black")
> > ax.plot(joints**2, joints**3, color="#D55E00", linestyle="--", marker="o")
> > ax.set_aspect("equal")
> > ax.set_xlabel("First entry")
> > ax.set_ylabel("Second entry")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A curve that rises from the origin to the point (1, 1), flat at first and then steeper. Two dashed line segments join the origin, a point near (0.25, 0.13) and the point (1, 1). They stay close to the curve.](vector-calculus-curves_files/figure-html/arc-length-r-3.png)](vector-calculus-curves_files/figure-html/arc-length-r-3.png "Figure 2: The curve {(t^2, t^3)}^{\top} for t from 0 to 1 (solid). The dashed line segments join its points at t = 0, \frac{1}{2}, 1.")
> >
> > ## Python
> >
> > [![A curve that rises from the origin to the point (1, 1), flat at first and then steeper. Two dashed line segments join the origin, a point near (0.25, 0.13) and the point (1, 1). They stay close to the curve.](vector-calculus-curves_files/figure-html/arc-length-python-1.png)](vector-calculus-curves_files/figure-html/arc-length-python-1.png "Figure 2: The curve {(t^2, t^3)}^{\top} for t from 0 to 1 (solid). The dashed line segments join its points at t = 0, \frac{1}{2}, 1.")
> >
> > Figure 2: The curve ${(t^2, t^3)}^{\top}$ for $t$ from $0$ to $1$ (solid). The dashed [line segments](https://morrison-lab.github.io/mds/algebra-convexity.html#def-line-segment) join its [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) at $t = 0, \frac{1}{2}, 1$.

> **NOTE:**
>
> **Theorem 1 (Arc length does not depend on how fast a curve is traced)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t)$ be a [parametric curve](#def-parametric-curve) with $t$ in $[\alpha, \beta]$. Let $h$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $[u_0, u_1]$ to $[\alpha, \beta]$. Let its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $h'(u)$ be [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) and never negative. Let $h(u_0) = \alpha$ and $h(u_1) = \beta$. Then the curve $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(h(u))$ has the same [arc length](#def-arc-length) as $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t)$:
>
> $$\int_{u_0}^{u_1} \mathopen{}\left\lVert\frac{d}{du} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(h(u))\right\rVert\mathclose{} \,du
> = \int_{\alpha}^{\beta} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)\right\rVert\mathclose{} \,dt
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Let $s(t)$ be the [arc length](#def-arc-length) from $\alpha$ to $t$. [The derivative of this integral is the function inside it](https://morrison-lab.github.io/mds/calculus-ftc.html#thm-ftc-part1):
>
> $$s'(t) = \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)\right\rVert\mathclose{}.
> \tag{6}$$
>
> The [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule) for each entry of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(h(u))$ gives the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $h'(u)\, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(h(u))$. Since $h'(u)$ is not negative, the [norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) of this derivative is
>
> $$h'(u) \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(h(u))\right\rVert\mathclose{} = h'(u)\, s'(h(u)).
> \tag{7}$$
>
> The right side is the derivative of $s(h(u))$, by the chain rule again. So [its integral](https://morrison-lab.github.io/mds/calculus-ftc.html#thm-ftc-part2) from $u_0$ to $u_1$ is
>
> $$s(h(u_1)) - s(h(u_0)) = s(\beta) - s(\alpha).
> \tag{8}$$
>
> $s(\alpha)$ is zero, and $s(\beta)$ is the arc length of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t)$.

> **NOTE:**
>
> **Example 3 (The same circle at twice the speed)**  
>
> [One turn around the circle](#exm-parametric-curve) has a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of [norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) $1$. Its [arc length](#def-arc-length) is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $1$ from $0$ to $2\pi$. That integral is $2\pi$.
>
> Put $t = 2u$ with $u$ from $0$ to $\pi$. The curve is now ${({\cos\mathopen{}\left(2u\right)\mathclose{}}, {\sin\mathopen{}\left(2u\right)\mathclose{}})}^{\top}$, and its derivative has norm $2$. [The arc length stays the same](#thm-arc-length-parameter):
>
> $$\int_0^{\pi} 2 \,du = 2\pi
> \tag{9}$$

# 3 Unit tangent vectors

> **NOTE:**
>
> **Definition 3 (Unit tangent vector)**  
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t)$ be a [parametric curve](#def-parametric-curve) whose [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)$ is not the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector). Its **unit tangent vector** at $t$ is the derivative divided by its [norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) [\[5\]](#ref-wikipedia_tangent_vector):
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}(t) \stackrel{\text{def}}{=}\frac{1}{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)\right\rVert\mathclose{}}\, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)
> \tag{10}$$
>
> It is a [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector) that gives the [direction](vector-calculus-gradients.llms.md#def-direction) of the curve.

> **NOTE:**
>
> **Example 4 (Directions along a parabola)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t) = {(t, t^2)}^{\top}$. This curve is a [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-parabola). Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is ${(1, 2t)}^{\top}$. So [the unit tangent vector](#def-unit-tangent-vector) is
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}(t) = \frac{1}{\sqrt{1 + 4t^2}}\, {(1, 2t)}^{\top}.
> \tag{11}$$
>
> At $t = 0$ it is ${(1, 0)}^{\top}$. At $t = 1$ it is about ${(0.45, 0.89)}^{\top}$. [Figure 3](#fig-unit-tangent-vector) shows it at three [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > times <- seq(
> >   from = -1.25,
> >   to = 1.25,
> >   by = 0.01
> > )
> > parabola_rows <- tibble::tibble(first = times) |>
> >   dplyr::mutate(second = first^2) |>
> >   labelled::set_variable_labels(
> >     first = "First entry",
> >     second = "Second entry"
> >   )
> > tangent_rows <- tibble::tibble(first = -1:1) |>
> >   dplyr::mutate(
> >     second = first^2,
> >     size = sqrt(1 + 4 * second),
> >     first_end = first + 1 / size,
> >     second_end = second + 2 * first / size
> >   )
> > head_length <- ggplot2::unit(
> >   x = 0.1,
> >   units = "inches"
> > )
> > arrow_head <- ggplot2::arrow(length = head_length)
> > parabola_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_path() +
> >   ggplot2::geom_segment(
> >     data = tangent_rows,
> >     mapping = ggplot2::aes(
> >       xend = first_end,
> >       yend = second_end
> >     ),
> >     colour = "#0072B2",
> >     arrow = arrow_head
> >   ) +
> >   ggplot2::geom_point(data = tangent_rows) +
> >   ggplot2::coord_equal()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > times = np.linspace(-1.25, 1.25, 251)
> > marks = np.array([-1, 0, 1])
> > size = np.sqrt(1 + 4 * marks**2)
> >
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.plot(times, times**2, color="black")
> > ax.quiver(
> >     marks,
> >     marks**2,
> >     1 / size,
> >     2 * marks / size,
> >     color="#0072B2",
> >     angles="xy",
> >     scale_units="xy",
> >     scale=1,
> > )
> > ax.plot(marks, marks**2, "ko")
> > ax.margins(0.25)
> > ax.set_aspect("equal")
> > ax.set_xlabel("First entry")
> > ax.set_ylabel("Second entry")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A parabola with dots at (-1, 1), (0, 0) and (1, 1). Arrows of equal length start at the dots and touch the curve there. The left arrow points down and right, the middle one right, and the right one up and right.](vector-calculus-curves_files/figure-html/unit-tangent-vector-r-3.png)](vector-calculus-curves_files/figure-html/unit-tangent-vector-r-3.png "Figure 3: The parabola {(t, t^2)}^{\top} and its unit tangent vector at t = -1, 0, 1.")
> >
> > ## Python
> >
> > [![A parabola with dots at (-1, 1), (0, 0) and (1, 1). Arrows of equal length start at the dots and touch the curve there. The left arrow points down and right, the middle one right, and the right one up and right.](vector-calculus-curves_files/figure-html/unit-tangent-vector-python-1.png)](vector-calculus-curves_files/figure-html/unit-tangent-vector-python-1.png "Figure 3: The parabola {(t, t^2)}^{\top} and its unit tangent vector at t = -1, 0, 1.")
> >
> > Figure 3: The [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-parabola) ${(t, t^2)}^{\top}$ and its [unit tangent vector](#def-unit-tangent-vector) at $t = -1, 0, 1$.

# 4 Curvature

> **NOTE:**
>
> **Definition 4 (Curvature of a curve)** Let the [unit tangent vector](#def-unit-tangent-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}(t)$ of a [parametric curve](#def-parametric-curve) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t)$ have a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}'(t)$. The **curvature** at $t$ is the [norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) of that derivative divided by the norm of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)$ [\[6\]](#ref-wikipedia_curvature), [\[7\]](#ref-wiktionary_curvature):
>
> $$\kappa(t) \stackrel{\text{def}}{=}\frac{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}'(t)\right\rVert\mathclose{}}{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)\right\rVert\mathclose{}}
> \tag{12}$$
>
> The [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) is [the rate at which the arc length grows](#eq-arc-length-rate). So the curvature tells how fast the [direction](vector-calculus-gradients.llms.md#def-direction) turns per unit of [arc length](#def-arc-length), not per unit of $t$.

> **NOTE:**
>
> **Example 5 (A small circle bends more than a large one)** Let $a > 0$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t) = a\, {({\cos\mathopen{}\left(t\right)\mathclose{}}, {\sin\mathopen{}\left(t\right)\mathclose{}})}^{\top}$. This curve is a [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) of radius $a$. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $a\, {(-{\sin\mathopen{}\left(t\right)\mathclose{}}, {\cos\mathopen{}\left(t\right)\mathclose{}})}^{\top}$ has [norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) $a$. So [the unit tangent vector](#def-unit-tangent-vector) is
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}(t) = {(-{\sin\mathopen{}\left(t\right)\mathclose{}}, {\cos\mathopen{}\left(t\right)\mathclose{}})}^{\top}.
> \tag{13}$$
>
> The norm of its derivative $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}'(t)$ is $1$. [The curvature](#def-curvature) is the [reciprocal](https://morrison-lab.github.io/mcs/chapters/sets.html#def-reciprocal) of the radius at every $t$:
>
> $$\kappa(t) = \frac{1}{a}
> \tag{14}$$
>
> [Figure 4](#fig-curvature-circle) shows three circles that touch at one [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > turns <- seq(
> >   from = 0,
> >   to = 2 * pi,
> >   length.out = 201
> > )
> > turn_rows <- tibble::tibble(turn = turns)
> > circle_rows <- tibble::tribble(
> >   ~radius, ~curvature,
> >   0.5, "2",
> >   1, "1",
> >   2, "0.5"
> > ) |>
> >   dplyr::cross_join(turn_rows) |>
> >   dplyr::mutate(
> >     first = radius * cos(turn),
> >     second = radius * (1 + sin(turn))
> >   ) |>
> >   labelled::set_variable_labels(
> >     first = "First entry",
> >     second = "Second entry",
> >     curvature = "Curvature"
> >   )
> > circle_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second,
> >     colour = curvature,
> >     linetype = curvature
> >   ) +
> >   ggplot2::geom_path() +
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
> > turns = np.linspace(0, 2 * np.pi, 201)
> > across = np.cos(turns)
> > up = 1 + np.sin(turns)
> > styles = {"0.5": "-", "1": "--", "2": ":"}
> >
> > fig, ax = plt.subplots(figsize=(5, 5), layout="constrained")
> > for curvature, style in styles.items():
> >     radius = 1 / float(curvature)
> >     name = f"Curvature {curvature}"
> >     ax.plot(radius * across, radius * up, linestyle=style, label=name)
> > ax.set_aspect("equal")
> > ax.set_xlabel("First entry")
> > ax.set_ylabel("Second entry")
> > fig.legend(loc="outside lower center", ncols=3)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Three circles, one inside the other, that all touch at the origin, their lowest point. The smallest has curvature 2, the middle one 1, and the largest 0.5. Near the origin the largest is the flattest.](vector-calculus-curves_files/figure-html/curvature-circle-r-3.png)](vector-calculus-curves_files/figure-html/curvature-circle-r-3.png "Figure 4: Three circles that touch at their lowest point. Each curvature is the reciprocal of the radius.")
> >
> > ## Python
> >
> > [![Three circles, one inside the other, that all touch at the origin, their lowest point. The smallest has curvature 2, the middle one 1, and the largest 0.5. Near the origin the largest is the flattest.](vector-calculus-curves_files/figure-html/curvature-circle-python-1.png)](vector-calculus-curves_files/figure-html/curvature-circle-python-1.png "Figure 4: Three circles that touch at their lowest point. Each curvature is the reciprocal of the radius.")
> >
> > Figure 4: Three [circles](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) that touch at their lowest [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space). Each [curvature](#def-curvature) is the [reciprocal](https://morrison-lab.github.io/mcs/chapters/sets.html#def-reciprocal) of the radius.

> **NOTE:**
>
> **Theorem 2 (The first two derivatives of a curve in the plane give its curvature)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t) = {(r_1(t), r_2(t))}^{\top}$ be a [parametric curve](#def-parametric-curve) whose entries have [second derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) at $t$. Suppose that $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)$ is not the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector). Then [the curvature](#def-curvature) is the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of a [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) of two products, divided by the cube of the [norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)$:
>
> $$\kappa(t) = \frac{\mathopen{}\left|r_1'(t)\, r_2''(t) - r_2'(t)\, r_1''(t)\right|\mathclose{}}{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'(t)\right\rVert\mathclose{}^3}
> \tag{15}$$

> **NOTE:**
>
> *Proof*. Leave out the [argument](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) $t$, and let $v = \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'\right\rVert\mathclose{}$. Then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}' = v \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}$. The [product rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-product-rule) for each entry gives
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}'' = v' \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}} + v \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}'.
> \tag{16}$$
>
> **The [direction](vector-calculus-gradients.llms.md#def-direction) of** $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}'$. The [unit tangent vector](#def-unit-tangent-vector) has ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}} = 1$ at every $t$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of the left side is $2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}'$, so that [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) is zero. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}} = {(T_1, T_2)}^{\top}$. One [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector) [orthogonal](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-orthogonal-vectors) to it is
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{N}}\vphantom{N}} = {(-T_2, T_1)}^{\top}.
> \tag{17}$$
>
> In the plane, every [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) orthogonal to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}$ is a multiple of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{N}}\vphantom{N}}$. So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}' = c \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{N}}\vphantom{N}}$ for some number $c$, and $\mathopen{}\left|c\right|\mathclose{} = \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}'\right\rVert\mathclose{}$.
>
> **The [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) of products.** Since $r_1' = v T_1$ and $r_2' = v T_2$, the difference is $v$ times the dot product of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{N}}\vphantom{N}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}''$:
>
> $$\begin{aligned}
> r_1' r_2'' - r_2' r_1''
> &= v {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{N}}\vphantom{N}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}''
> \\
> &= v^2 c
> \end{aligned}
> \tag{18}$$
>
> The second step puts in [Equation 16](#eq-curvature-second-derivative). There, the term with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}$ drops out, because $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{N}}\vphantom{N}}$ is orthogonal to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}$. So the right side of [Equation 15](#eq-curvature-plane) is $\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{T}}\vphantom{T}}'\right\rVert\mathclose{}$ divided by $v$, which is the [curvature](#def-curvature).

> **NOTE:**
>
> **Example 6 (A parabola bends most at its lowest point)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{r}}\vphantom{r}}(t) = {(t, t^2)}^{\top}$. This curve is a [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-parabola). Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is ${(1, 2t)}^{\top}$, and its [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) is ${(0, 2)}^{\top}$. [The curvature](#thm-curvature-plane) is
>
> $$\kappa(t) = \frac{2}{\mathopen{}\left(1 + 4t^2\right)\mathclose{}^{3/2}}.
> \tag{19}$$
>
> At $t = 0$ it is $2$, [the curvature of a circle of radius](#exm-curvature-circle) $\frac{1}{2}$. At $t = 1$ it is only about $0.18$. [Figure 5](#fig-curvature-parabola) shows that the circle stays close to the parabola near the lowest [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > times <- seq(
> >   from = -1.25,
> >   to = 1.25,
> >   by = 0.01
> > )
> > parabola_rows <- tibble::tibble(first = times) |>
> >   dplyr::mutate(second = first^2) |>
> >   labelled::set_variable_labels(
> >     first = "First entry",
> >     second = "Second entry"
> >   )
> > turns <- seq(
> >   from = 0,
> >   to = 2 * pi,
> >   length.out = 201
> > )
> > circle_rows <- tibble::tibble(turn = turns) |>
> >   dplyr::mutate(
> >     first = cos(turn) / 2,
> >     second = (1 + sin(turn)) / 2
> >   )
> > parabola_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_path() +
> >   ggplot2::geom_path(
> >     data = circle_rows,
> >     colour = "#D55E00",
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::coord_equal()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > times = np.linspace(-1.25, 1.25, 251)
> > turns = np.linspace(0, 2 * np.pi, 201)
> > across = np.cos(turns) / 2
> > up = (1 + np.sin(turns)) / 2
> >
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.plot(times, times**2, color="black")
> > ax.plot(across, up, color="#D55E00", linestyle="--")
> > ax.set_aspect("equal")
> > ax.set_xlabel("First entry")
> > ax.set_ylabel("Second entry")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![A parabola with its lowest point at the origin and a dashed circle of radius one half inside it. The two touch at the origin and are hard to tell apart near it. Higher up, the parabola opens away from the circle.](vector-calculus-curves_files/figure-html/curvature-parabola-r-3.png)](vector-calculus-curves_files/figure-html/curvature-parabola-r-3.png "Figure 5: The parabola {(t, t^2)}^{\top} (solid) and the circle of radius \frac{1}{2} (dashed) with the same curvature at the origin.")
> >
> > ## Python
> >
> > [![A parabola with its lowest point at the origin and a dashed circle of radius one half inside it. The two touch at the origin and are hard to tell apart near it. Higher up, the parabola opens away from the circle.](vector-calculus-curves_files/figure-html/curvature-parabola-python-1.png)](vector-calculus-curves_files/figure-html/curvature-parabola-python-1.png "Figure 5: The parabola {(t, t^2)}^{\top} (solid) and the circle of radius \frac{1}{2} (dashed) with the same curvature at the origin.")
> >
> > Figure 5: The [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-parabola) ${(t, t^2)}^{\top}$ (solid) and the [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) of radius $\frac{1}{2}$ (dashed) with the same [curvature](#def-curvature) at the origin.

# Definitions on this page

- [Definition 1 (Parametric curve)](#def-parametric-curve)
- [Definition 2 (Arc length)](#def-arc-length)
- [Definition 3 (Unit tangent vector)](#def-unit-tangent-vector)
- [Definition 4 (Curvature of a curve)](#def-curvature)

# References

\[1\]

Wikipedia contributors, “Parametric equation — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Parametric_equation>

\[2\]

Wiktionary contributors, “Curve — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/curve>

\[3\]

Wikipedia contributors, “Arc length — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Arc_length>

\[4\]

Wiktionary contributors, “Arc length — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/arc_length>

\[5\]

Wikipedia contributors, “Tangent vector — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Tangent_vector>

\[6\]

Wikipedia contributors, “Curvature — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Curvature>

\[7\]

Wiktionary contributors, “Curvature — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/curvature>

Back to top
