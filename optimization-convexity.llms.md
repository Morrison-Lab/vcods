# Convexity Tests in Several Variables

Code

Published

Last modified: 2027-01-01 17:53:37 (PST)

> **NOTE:**
>
> This section is adapted from the convexity part of Zhou [\[1\]](#ref-zhou2024optim), used under the MIT License (see the license text in [Linear Algebra](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#sec-subspaces)). The source states the first-order test (in one direction) and the second-derivative test for convexity without proof; here both directions of the first-order test are proved, and the second-derivative test is proved from the Taylor theorem of [Section 1 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#sec-optimality-vector). The source defines both concave and strictly concave as “$-f$ is strictly convex”; here $f$ is concave when $-f$ is convex. The source states that an intersection of convex sets is convex and that a maximum of convex functions is convex for any finite number of them; here each is stated for two and the general case follows by induction. These parts of the source are not part of this section:
>
> - its catalogs of convex sets and convex functions, including the positive semidefinite matrices and $-\log \det$
> - intersections of infinitely many convex sets, and suprema of infinitely many convex functions
> - its examples, exercises and figures, including the multivariate normal maximum likelihood example

# 1 Tangent planes and the gradient test

> **NOTE:**
>
> **Definition 1 (Tangent plane)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have a [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$. The **tangent plane** [\[2\]](#ref-wikipedia_tangent_space) to the [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ is the graph of the function
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mapsto f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) + {\mathopen{}\left(\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right)\mathclose{}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}),$$
>
> which takes the value $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ and has the same gradient as $f$ there.

> **NOTE:**
>
> **Example 1 (A tangent plane)** For $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + x_2^2$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}= {(1, 1)}^{\top}$, $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) = 2$ and the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) is $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) = {(2 y_1,\ 2 y_2)}^{\top} = {(2, 2)}^{\top}$, so the [tangent plane](#def-tangent-plane) is
>
> $$\begin{aligned}
> s
> &= 2 + 2\,(x_1 - 1) + 2\,(x_2 - 1)
> && \text{(substitute } f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \text{ and the gradient)}
> \\
> &= 2 + 2 x_1 - 2 + 2 x_2 - 2
> && \text{(distribute)}
> \\
> &= 2 x_1 + 2 x_2 - 2.
> && \text{(} 2 - 2 - 2 = -2 \text{)}
> \end{aligned}
> \tag{1}$$
>
> [Figure 1](#fig-tangent-plane) shows this tangent plane.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > tp_x_tp <- seq(-1, 3, length.out = 41)
> > tp_square_tp <- tp_x_tp^2
> > tp_double_tp <- 2 * tp_x_tp
> > tp_bowl_tp <- outer(tp_square_tp, tp_square_tp, "+")
> > tp_sum_tp <- outer(tp_double_tp, tp_double_tp, "+")
> > tp_plane_tp <- tp_sum_tp - 2
> > tp_point_tp <- tibble::tibble(x1 = 1, x2 = 1, z = 2)
> > tp_black_tp <- list(color = "#000000", size = 5)
> > tp_stops_tp <- c(0, 1)
> > tp_blue_cols_tp <- c("#CCE0F0", "#0072B2")
> > tp_red_cols_tp <- c("#D55E00", "#D55E00")
> > tp_blue_tp <- list(tp_stops_tp, tp_blue_cols_tp)
> > tp_red_tp <- list(tp_stops_tp, tp_red_cols_tp)
> > tp_eye_tp <- list(x = 1.6, y = -1.6, z = 0.9)
> > tp_camera_tp <- list(eye = tp_eye_tp)
> > tp_xtitle_tp <- list(text = "First coordinate, x1")
> > tp_ytitle_tp <- list(text = "Second coordinate, x2")
> > tp_ztitle_tp <- list(text = "Function value, f(x)")
> > tp_xaxis_tp <- list(title = tp_xtitle_tp)
> > tp_yaxis_tp <- list(title = tp_ytitle_tp)
> > tp_zaxis_tp <- list(title = tp_ztitle_tp)
> > tp_scene_tp <- list(
> >   aspectmode = "cube",
> >   xaxis = tp_xaxis_tp,
> >   yaxis = tp_yaxis_tp,
> >   zaxis = tp_zaxis_tp,
> >   camera = tp_camera_tp
> > )
> > tp_legend_tp <- list(orientation = "h")
> > plotly::plot_ly() |>
> >   plotly::add_surface(
> >     x = tp_x_tp,
> >     y = tp_x_tp,
> >     z = tp_bowl_tp,
> >     colorscale = tp_blue_tp,
> >     showscale = FALSE,
> >     opacity = 0.8
> >   ) |>
> >   plotly::add_surface(
> >     x = tp_x_tp,
> >     y = tp_x_tp,
> >     z = tp_plane_tp,
> >     colorscale = tp_red_tp,
> >     showscale = FALSE,
> >     opacity = 0.5
> >   ) |>
> >   plotly::add_trace(
> >     data = tp_point_tp,
> >     x = ~x1,
> >     y = ~x2,
> >     z = ~z,
> >     type = "scatter3d",
> >     mode = "markers",
> >     marker = tp_black_tp,
> >     name = "point of tangency"
> >   ) |>
> >   plotly::layout(scene = tp_scene_tp, legend = tp_legend_tp)
> > ```
> >
> > Show code
> >
> > ``` python
> > import html
> > import numpy as np
> > import plotly.graph_objects as go
> >
> > fig_alt = (
> >     "Surface plot of f(x) = x1^2 + x2^2 for x1 and x2 from -1 to 3, a bowl "
> >     "with its lowest point at the origin. A flat vermilion plane, the tangent "
> >     "plane 2 x1 + 2 x2 - 2, touches the bowl from below at the point (1, 1, "
> >     "2), which is marked with a black point."
> > )
> >
> > tp_axis_3d = np.linspace(-1, 3, 41)
> > tp_x1_3d, tp_x2_3d = np.meshgrid(tp_axis_3d, tp_axis_3d)
> > tp_bowl_3d = tp_x1_3d**2 + tp_x2_3d**2
> > tp_plane_3d = 2 * tp_x1_3d + 2 * tp_x2_3d - 2
> > tp_bowl_surface_3d = go.Surface(
> >     x=tp_axis_3d, y=tp_axis_3d, z=tp_bowl_3d,
> >     colorscale=[[0, "#CCE0F0"], [1, "#0072B2"]],
> >     showscale=False, opacity=0.8, showlegend=False)
> > tp_plane_surface_3d = go.Surface(
> >     x=tp_axis_3d, y=tp_axis_3d, z=tp_plane_3d,
> >     colorscale=[[0, "#D55E00"], [1, "#D55E00"]],
> >     showscale=False, opacity=0.5, showlegend=False)
> > tp_point_3d = go.Scatter3d(
> >     x=[1], y=[1], z=[2], mode="markers", name="point of tangency",
> >     showlegend=True, marker={"color": "#000000", "size": 5})
> > fig = go.Figure([tp_bowl_surface_3d, tp_plane_surface_3d, tp_point_3d])
> > tp_scene_3d = {
> >     "aspectmode": "cube",
> >     "xaxis": {"title": "First coordinate, x1", "nticks": 5},
> >     "yaxis": {"title": "Second coordinate, x2", "nticks": 5},
> >     "zaxis": {"title": "Function value, f(x)", "nticks": 5},
> >     "camera": {"eye": {"x": 1.8, "y": -1.8, "z": 1}},
> > }
> > tp_margin_3d = {"l": 0, "r": 0, "t": 0, "b": 0}
> > fig.update_layout(
> >     scene=tp_scene_3d, margin=tp_margin_3d,
> >     legend={"orientation": "h"});
> > print(
> >     "```{=html}\n"
> >     + f'<div role="img" aria-label="{html.escape(fig_alt)}">\n'
> >     + fig.to_html(full_html=False, include_plotlyjs="cdn")
> >     + "\n</div>\n```"
> > )
> > ```
> >
> > ## R
> >
> > ## Python
> >
> > Figure 1: The [tangent plane](#def-tangent-plane) (vermilion) of the bowl $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + x_2^2$ of [Example 1](#exm-tangent-plane) touches it at ${(1, 1)}^{\top}$ and lies below it.

> **NOTE:**
>
> **Example 2 (A tangent line)** For $f(x) = x^2$ at $y = 1$, $f(1) = 1$ and $f'(1) = 2$, so the [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) is
>
> $$\begin{aligned}
> s
> &= 1 + 2\,(x - 1)
> && \text{(substitute } f(1) \text{ and } f'(1) \text{)}
> \\
> &= 1 + 2x - 2
> && \text{(distribute)}
> \\
> &= 2x - 1.
> && \text{(} 1 - 2 = -1 \text{)}
> \end{aligned}
> \tag{2}$$

> **NOTE:**
>
> *Remark 1* (The tangent plane in one variable). For $p = 1$ the [tangent plane](#def-tangent-plane) is the [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) $s = f(y) + f'(y)\,(x - y)$, the line through $(y, f(y))$ with slope $f'(y)$.

> **NOTE:**
>
> **Theorem 1 (First-order characterization of convexity)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first partial derivatives that are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^p$. Then $f$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) [if and only if](https://morrison-lab.github.io/mcs/proof-writing.html#def-iff)
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \ge f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) + {\mathopen{}\left(\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right)\mathclose{}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> \qquad \text{for all } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p:
> \tag{3}$$
>
> every tangent plane ([Definition 1](#def-tangent-plane)) lies on or under the graph. If the [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality) is strict whenever the [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) differ ($\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$), then $f$ is [strictly convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex).

> **NOTE:**
>
> *Proof*. **Only if.** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, and let $g(t) \stackrel{\text{def}}{=}f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}+ t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}})$. The [inner function](https://morrison-lab.github.io/mcs/functions.html#def-inner-function) $t \mapsto \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}+ t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}$ has [derivative](vector-calculus-derivative-rules.llms.md#def-vector-valued-derivative) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top}$, so the [vector chain rule](vector-calculus-derivative-rules.llms.md#thm-chain-vec) gives
>
> $$\begin{aligned}
> g'(0)
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top}\,\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> && \text{(vector chain rule)}
> \\
> &= {\mathopen{}\left(\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right)\mathclose{}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}.
> && \text{(a } 1 \times 1 \text{ matrix equals its transpose)}
> \end{aligned}$$
>
> For $t \in (0, 1]$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}+ t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} = t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, so
>
> $$\begin{aligned}
> g(t) - g(0)
> &= f(t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> && \text{(definition of } g \text{)}
> \\
> &\le t f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + (1 - t) f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> && \text{(} f \text{ is convex)}
> \\
> &= t\,(f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})),
> && \text{(collect terms)}
> \end{aligned}$$
>
> and dividing by $t > 0$, $\dfrac{g(t) - g(0)}{t} \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$. As $t \to 0$ from the right, the left side tends to $g'(0)$ ($g$ is differentiable at $0$, so the one-sided limit equals the two-sided derivative), and a limit of numbers that are all at most $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$ is at most $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$. So ${\mathopen{}\left(\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right)\mathclose{}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \le f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$, which rearranges to [Equation 3](#eq-supporting-hyperplane).
>
> **If.** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p$, $t \in [0, 1]$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} \stackrel{\text{def}}{=}t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}} \stackrel{\text{def}}{=}\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}})$. Applying [Equation 3](#eq-supporting-hyperplane) at the point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$, once toward $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and once toward $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$,
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \ge f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}),
> \qquad
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \ge f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}).$$
>
> Multiplying the first by $t \ge 0$ and the second by $1 - t \ge 0$ and adding,
>
> $$\begin{aligned}
> t f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + (1 - t) f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> &\ge t \mathopen{}\left(f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}})\right)\mathclose{} + (1 - t) \mathopen{}\left(f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}})\right)\mathclose{}
> && \text{(multiply by } t, 1 - t \ge 0 \text{ and add)}
> \\
> &= (t + (1 - t))\,f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + t\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + (1 - t)\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}})
> && \text{(distribute } t \text{ and } 1 - t \text{)}
> \\
> &= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + t\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + (1 - t)\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}})
> && \text{(} t + (1 - t) = 1 \text{)}
> \\
> &= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathopen{}\left(t (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + (1 - t) (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}})\right)\mathclose{}
> && \text{(factor out } {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \text{; matrix products distribute)}
> \\
> &= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}) + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{g}}\vphantom{g}}}^{\top} \mathopen{}\left(t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\right)\mathclose{}
> && \text{(collect terms)}
> \\
> &= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}).
> && \text{(definition of } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} \text{)}
> \end{aligned}$$
>
> That [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality) is the defining inequality of a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function). If [Equation 3](#eq-supporting-hyperplane) is strict for distinct points, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ and $t \in (0, 1)$, then:
>
> - $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ differs from both $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, since $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} = (1 - t)(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) \ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} = t (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$;
> - so both inequalities at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ are strict;
> - both multipliers $t$ and $1 - t$ are positive, so the first step of the display is strict, and $f$ is strictly convex.

> **NOTE:**
>
> **Example 3 (Tangent lines under a parabola)** For $f(x) = x^2$, the right side of [Equation 3](#eq-supporting-hyperplane) is $y^2 + 2y (x - y) = 2xy - y^2$, and
>
> $$\begin{aligned}
> f(x) - (2xy - y^2)
> &= x^2 - 2xy + y^2 \\
> &= (x - y)^2 \\
> &\ge 0,
> \end{aligned}$$
>
> with equality only at $x = y$, confirming that $x^2$ is strictly convex. For $g(x) = -x^2$ the inequality fails: at $y = 0$ the tangent line is $s = 0$, and $g(1) = -1 < 0$.

> **NOTE:**
>
> Show code
>
> ``` downlit
> tl_x_ft <- seq(-1, 3, length.out = 201)
> tl_curve_ft <- tibble::tibble(x = tl_x_ft, s = tl_x_ft^2)
> tl_line_ft <- tibble::tibble(x = tl_x_ft, s = 2 * tl_x_ft - 1)
> tl_point_ft <- tibble::tibble(x = 1, s = 1)
> tl_aes_ft <- ggplot2::aes(x, s)
> ggplot2::ggplot(tl_curve_ft, tl_aes_ft) +
>   ggplot2::geom_line(colour = "#0072B2") +
>   ggplot2::geom_line(
>     data = tl_line_ft, colour = "#D55E00", linetype = "dashed"
>   ) +
>   ggplot2::geom_point(data = tl_point_ft, colour = "#D55E00", size = 3) +
>   ggplot2::labs(x = "x", y = "s")
> ```
>
> Show code
>
> ``` python
> import matplotlib.pyplot as plt
> import numpy as np
>
> tl_x_ft = np.linspace(-1, 3, 201)
> fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> ax.plot(tl_x_ft, tl_x_ft**2, color="#0072B2", label="f(x) = x^2")
> ax.plot(tl_x_ft, 2 * tl_x_ft - 1, "--", color="#D55E00",
>         label="tangent line at 1")
> ax.plot(1, 1, "o", color="#D55E00", markersize=8)
> ax.set_xlabel("x")
> ax.set_ylabel("s")
> ax.legend(loc="upper center")
> plt.show()
> ```
>
> ## R
>
> [![Plot of the parabola f of x equals x squared for x from -1 to 3, in blue, and the straight line s equals 2 x minus 1 in dashed vermilion. The line touches the parabola at the point (1, 1), marked by a vermilion circle, and lies below the parabola everywhere else.](optimization-convexity_files/figure-html/tangent-line-r-1.png)](optimization-convexity_files/figure-html/tangent-line-r-1.png "Figure 2: The tangent line s = 2x - 1 of f(x) = x^2 at y = 1 (Example 2). It touches the graph at (1, 1) and lies below it everywhere else, as in Example 3.")
>
> ## Python
>
> [![Plot of the parabola f of x equals x squared for x from -1 to 3, in blue, and the straight line s equals 2 x minus 1 in dashed vermilion. The line touches the parabola at the point (1, 1), marked by a vermilion circle, and lies below the parabola everywhere else.](optimization-convexity_files/figure-html/tangent-line-python-1.png)](optimization-convexity_files/figure-html/tangent-line-python-1.png "Figure 2: The tangent line s = 2x - 1 of f(x) = x^2 at y = 1 (Example 2). It touches the graph at (1, 1) and lies below it everywhere else, as in Example 3.")
>
> Figure 2: The [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) $s = 2x - 1$ of $f(x) = x^2$ at $y = 1$ ([Example 2](#exm-tangent-line)). It touches the [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) at $(1, 1)$ and lies below it everywhere else, as in [Example 3](#exm-convex-first-order).

# 2 Hessian tests

> **NOTE:**
>
> **Theorem 2 (Second-derivative test for convexity)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first and second partial derivatives that are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^p$.
>
> 1.  If $\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite) for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, then $f$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function). In symbols, the hypothesis holds when
>
>     $${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} {\mathbf{H}_{f}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \ge 0
>     \qquad \text{for all } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\in \mathbb{R}^{p}.
>     \tag{4}$$
>
> 2.  If $\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, then $f$ is [strictly convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex). In symbols, the hypothesis holds when
>
>     $${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} {\mathbf{H}_{f}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} > 0
>     \qquad \text{for all } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^{p} \text{ and all nonzero } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\in \mathbb{R}^{p}.
>     \tag{5}$$

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^p$. By [Theorem 4 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#thm-taylor-mv) with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{h}}\vphantom{h}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, there is a $\tau\in (0, 1)$ such that, with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}+ \tau(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$,
>
> $$\begin{aligned}
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) + {\mathopen{}\left(\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right)\mathclose{}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) + \frac{1}{2}\,{(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})}^{\top}\,\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}})\,(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> && \text{(}\href{optimization-optimality.html#thm-taylor-mv}{\text{Theorem~4 in Optimality Conditions in Several Variables}}\text{)}
> \\
> &\ge f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) + {\mathopen{}\left(\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right)\mathclose{}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}).
> && \text{(} \mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}) \text{ is positive semidefinite)}
> \end{aligned}$$
>
> This inequality is [Equation 3](#eq-supporting-hyperplane), so $f$ is convex by [Theorem 1](#thm-convex-first-order). Under the hypothesis of part 2 and with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, the quadratic-form term is positive, so the inequality is strict, and $f$ is strictly convex by the last sentence of [Theorem 1](#thm-convex-first-order).

> **NOTE:**
>
> **Example 4 (Using the Hessian to show convexity)**  
>
> - For a symmetric positive semidefinite $\mathbf{A}$, $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ has [Hessian](vector-calculus-hessian.llms.md#def-hessian) $2 \mathbf{A}$ (by the [Hessian of a quadratic form](vector-calculus-hessian.llms.md#thm-hessian-quadratic)), which is positive semidefinite because ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{h}}\vphantom{h}}}^{\top} (2 \mathbf{A}) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{h}}\vphantom{h}} = 2\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{h}}\vphantom{h}}}^{\top} \mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{h}}\vphantom{h}} \ge 0$; so $f$ is convex.
>
> - $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + x_2^2 - 2 x_1$ has Hessian $2 \mathbf{I}_2$ ([Example 10 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#exm-second-order-condition)), which is positive definite, so $f$ is strictly convex.
>
> - $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = e^{2x_1 + x_2} - x_1$ has Hessian $e^{u} \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$ with $u = 2x_1 + x_2$ (the [Hessian example](vector-calculus-hessian.llms.md#exm-hessian)), and
>
>   $$\begin{aligned}
>   {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{h}}\vphantom{h}}}^{\top}\,\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{h}}\vphantom{h}}
>   &= e^{u} (4 h_1^2 + 4 h_1 h_2 + h_2^2) \\
>   &= e^{u} (2 h_1 + h_2)^2 \\
>   &\ge 0,
>   \end{aligned}$$
>
>   so $f$ is convex. The Hessian is not positive definite ($\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{h}}\vphantom{h}} = {(1, -2)}^{\top}$ gives $0$), so part 2 does not apply, and in fact $f$ is not strictly convex: along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= t\,{(1, -2)}^{\top}$,
>
>   $$\begin{aligned}
>   u &= 2t - 2t \\
>   &= 0
>   \end{aligned}$$
>
>   and $f = 1 - t$ is linear in $t$, so the convexity inequality holds with equality there.

> **NOTE:**
>
> Show code
>
> ``` downlit
> ch_x1_ch <- seq(-1, 1, length.out = 101)
> ch_x2_ch <- seq(-3, 3, length.out = 101)
> ch_grid_ch <- tidyr::expand_grid(x1 = ch_x1_ch, x2 = ch_x2_ch)
> ch_u_ch <- 2 * ch_grid_ch$x1 + ch_grid_ch$x2
> ch_grid_ch$z <- exp(ch_u_ch) - ch_grid_ch$x1
> ch_line_x1_ch <- c(-1, 1)
> ch_line_x2_ch <- c(2, -2)
> ch_line_ch <- tibble::tibble(x1 = ch_line_x1_ch, x2 = ch_line_x2_ch)
> ch_aes_ch <- ggplot2::aes(x1, x2)
> ch_z_aes_ch <- ggplot2::aes(z = z)
> ggplot2::ggplot(ch_grid_ch, ch_aes_ch) +
>   ggplot2::geom_contour(ch_z_aes_ch, colour = "#0072B2", bins = 12) +
>   ggplot2::geom_line(
>     data = ch_line_ch, colour = "#D55E00", linetype = "dashed"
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
> ch_x1_ax = np.linspace(-1, 1, 101)
> ch_x2_ax = np.linspace(-3, 3, 101)
> ch_xx_ax, ch_yy_ax = np.meshgrid(ch_x1_ax, ch_x2_ax)
> ch_z_ax = np.exp(2 * ch_xx_ax + ch_yy_ax) - ch_xx_ax
> fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> ax.contour(ch_xx_ax, ch_yy_ax, ch_z_ax, levels=12, colors="#0072B2")
> ax.plot([-1, 1], [2, -2], "--", color="#D55E00")
> ax.set_xlabel("x1")
> ax.set_ylabel("x2")
> plt.show();
> ```
>
> ## R
>
> [![Contour plot of f(x) = exp(2 x1 + x2) - x1 for x1 from -1 to 1 and x2 from -3 to 3. The level curves are long parallel curves that run along the direction (1, -2), crowded together on the upper right and spread out on the lower left. A dashed vermilion line along that direction through the origin marks where f is linear.](optimization-convexity_files/figure-html/convex-hessian-fig-r-3.png)](optimization-convexity_files/figure-html/convex-hessian-fig-r-3.png "Figure 3: Level curves of the third function in Example 4. Along the dashed line through the origin in the direction {(1, -2)}^{\top} the function is linear, so the function is convex but not strictly convex.")
>
> ## Python
>
> [![Contour plot of f(x) = exp(2 x1 + x2) - x1 for x1 from -1 to 1 and x2 from -3 to 3. The level curves are long parallel curves that run along the direction (1, -2), crowded together on the upper right and spread out on the lower left. A dashed vermilion line along that direction through the origin marks where f is linear.](optimization-convexity_files/figure-html/convex-hessian-fig-python-1.png)](optimization-convexity_files/figure-html/convex-hessian-fig-python-1.png "Figure 3: Level curves of the third function in Example 4. Along the dashed line through the origin in the direction {(1, -2)}^{\top} the function is linear, so the function is convex but not strictly convex.")
>
> Figure 3: [Level curves](vector-calculus-gradients.llms.md#def-level-set) of the third [function](https://morrison-lab.github.io/mcs/functions.html#def-function) in [Example 4](#exm-convex-hessian). Along the dashed line through the origin in the [direction](vector-calculus-gradients.llms.md#def-direction) ${(1, -2)}^{\top}$ the function is [linear](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-linear-function), so the function is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) but not [strictly convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex).

> **NOTE:**
>
> Show code
>
> ``` downlit
> ch_x1_sf <- seq(-1, 1, length.out = 101)
> ch_x2_sf <- seq(-3, 3, length.out = 101)
> ch_grid_sf <- tidyr::expand_grid(x1 = ch_x1_sf, x2 = ch_x2_sf)
> ch_u_sf <- 2 * ch_grid_sf$x1 + ch_grid_sf$x2
> ch_value_sf <- exp(ch_u_sf) - ch_grid_sf$x1
> ch_n2_sf <- length(ch_x2_sf)
> ch_z_sf <- matrix(ch_value_sf, nrow = ch_n2_sf)
> ch_l_x1_sf <- seq(-1, 1, length.out = 21)
> ch_line_sf <- tibble::tibble(x1 = ch_l_x1_sf)
> ch_line_sf$x2 <- -2 * ch_line_sf$x1
> ch_lu_sf <- 2 * ch_line_sf$x1 + ch_line_sf$x2
> ch_line_sf$z <- exp(ch_lu_sf) - ch_line_sf$x1
> ch_dash_sf <- list(color = "#D55E00", dash = "dash", width = 5)
> ch_stops_sf <- c(0, 1)
> ch_cols_sf <- c("#CCE0F0", "#0072B2")
> ch_scale_sf <- list(ch_stops_sf, ch_cols_sf)
> ch_eye_sf <- list(x = 1.6, y = -1.6, z = 0.9)
> ch_camera_sf <- list(eye = ch_eye_sf)
> ch_xaxis_sf <- list(title = "x1")
> ch_yaxis_sf <- list(title = "x2")
> ch_zaxis_sf <- list(title = "f(x)")
> ch_scene_sf <- list(
>   xaxis = ch_xaxis_sf,
>   yaxis = ch_yaxis_sf,
>   zaxis = ch_zaxis_sf,
>   camera = ch_camera_sf
> )
> ch_legend_sf <- list(orientation = "h")
> plotly::plot_ly() |>
>   plotly::add_surface(
>     x = ch_x1_sf,
>     y = ch_x2_sf,
>     z = ch_z_sf,
>     colorscale = ch_scale_sf,
>     showscale = FALSE,
>     opacity = 0.8
>   ) |>
>   plotly::add_trace(
>     data = ch_line_sf,
>     x = ~x1,
>     y = ~x2,
>     z = ~z,
>     type = "scatter3d",
>     mode = "lines",
>     line = ch_dash_sf,
>     name = "f is linear"
>   ) |>
>   plotly::layout(scene = ch_scene_sf, legend = ch_legend_sf)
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
>     "Surface plot of f(x) = exp(2 x1 + x2) - x1 for x1 from -1 to 1 and x2 from "
>     "-3 to 3. The surface is a trough that rises steeply toward the upper "
>     "right, where 2 x1 plus x2 is large, and is nearly flat on the lower left. "
>     "A dashed vermilion straight line along the direction (1, -2) through the "
>     "origin lies on the surface, because f is linear there."
> )
>
> ch_x1_3d = np.linspace(-1, 1, 101)
> ch_x2_3d = np.linspace(-3, 3, 101)
> ch_xx_3d, ch_yy_3d = np.meshgrid(ch_x1_3d, ch_x2_3d)
> ch_z_3d = np.exp(2 * ch_xx_3d + ch_yy_3d) - ch_xx_3d
> ch_line_x1_3d = np.linspace(-1, 1, 21)
> ch_line_x2_3d = -2 * ch_line_x1_3d
> ch_line_z_3d = np.exp(2 * ch_line_x1_3d + ch_line_x2_3d) - ch_line_x1_3d
> fig = go.Figure(data=[
>     go.Surface(
>         x=ch_x1_3d,
>         y=ch_x2_3d,
>         z=ch_z_3d,
>         colorscale=[[0, "#CCE0F0"], [1, "#0072B2"]],
>         showscale=False,
>         opacity=0.6,
>         showlegend=False,
>     ),
>     go.Scatter3d(x=ch_line_x1_3d, y=ch_line_x2_3d, z=ch_line_z_3d,
>                  mode="lines",
>                  line=dict(color="#D55E00", width=5, dash="dash"),
>                  name="f is linear"),
> ])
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
> Figure 4: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of the third [function](https://morrison-lab.github.io/mcs/functions.html#def-function) in [Example 4](#exm-convex-hessian), the surface whose [level curves](vector-calculus-gradients.llms.md#def-level-set) are in [Figure 3](#fig-convex-hessian). Along the dashed line through the origin in the [direction](vector-calculus-gradients.llms.md#def-direction) ${(1, -2)}^{\top}$ the surface is a straight line, so the function is [linear](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-linear-function) there. The function is therefore [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) but not [strictly convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex).

> **NOTE:**
>
> **Example 5 (Strictly convex with a singular Hessian)** Part 2 is sufficient but not necessary. $f(x) = x^4$ has
>
> $$\begin{aligned}
> f''(0) &= 12 \cdot 0^2 \\
> &= 0,
> \end{aligned}$$
>
> so $\mathbf{H}_f(0) = [0]$ is [singular](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-invertible-matrix) and not [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). Yet $f$ is strictly convex, by the strict form of [Equation 3](#eq-supporting-hyperplane): for $x \ne y$,
>
> $$\begin{aligned}
> x^4 - y^4 - 4 y^3 (x - y)
> &= (x - y)(x^3 + x^2 y + x y^2 + y^3) - 4 y^3 (x - y)
> && \text{(factor } x^4 - y^4 \text{)}
> \\
> &= (x - y)(x^3 + x^2 y + x y^2 - 3 y^3)
> && \text{(collect the } y^3 \text{ terms)}
> \\
> &= (x - y)^2 (x^2 + 2 x y + 3 y^2)
> && \text{(} (x - y)(x^2 + 2 x y + 3 y^2) = x^3 + x^2 y + x y^2 - 3 y^3 \text{)}
> \\
> &= (x - y)^2 \mathopen{}\left((x + y)^2 + 2 y^2\right)\mathclose{},
> && \text{(complete the square)}
> \end{aligned}$$
>
> which is positive: $(x - y)^2 > 0$, and $(x + y)^2 + 2 y^2 = 0$ would need $y = 0$ and then
>
> $$\begin{aligned}
> x &= 0 \\
> &= y.
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 3 (A convex function has a positive semidefinite Hessian)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first and [second partial derivatives](vector-calculus-hessian.llms.md#def-second-partial-derivative) that are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^p$. If $f$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), then the [Hessian](vector-calculus-hessian.llms.md#def-hessian) $\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite) for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$.

> **NOTE:**
>
> *Proof*. Fix $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \in \mathbb{R}^p$. Let $h > 0$. By [Theorem 4 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#thm-taylor-mv) applied with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{h}}\vphantom{h}} = h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$, and again with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{h}}\vphantom{h}} = -h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$, there are $\tau_+, \tau_- \in (0, 1)$ with
>
> $$\begin{aligned}
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}})
> &= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + h\,{\mathopen{}\left(\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right)\mathclose{}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} + \frac{h^2}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top}\,\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}_+)\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> && \text{(}\href{optimization-optimality.html#thm-taylor-mv}{\text{Theorem~4 in Optimality Conditions in Several Variables}}\text{)}
> \\
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}})
> &= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) - h\,{\mathopen{}\left(\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right)\mathclose{}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} + \frac{h^2}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top}\,\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}_-)\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}},
> && \text{(}\href{optimization-optimality.html#thm-taylor-mv}{\text{Theorem~4 in Optimality Conditions in Several Variables}}\text{)}
> \end{aligned}$$
>
> where $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}_\pm = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\pm \tau_\pm h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$. Adding the two equations cancels the first-order summands:
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}) + f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}) - 2 f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> = \frac{h^2}{2}\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top}\mathopen{}\left(\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}_+) + \mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}_-)\right)\mathclose{}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}.$$
>
> Since $f$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \frac{1}{2}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}) + \frac{1}{2}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}})$,
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \le \frac{1}{2} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}) + \frac{1}{2} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- h\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}),$$
>
> so the left side of the previous display is nonnegative. Dividing by $h^2 / 2$ gives
>
> $${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top}\mathopen{}\left(\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}_+) + \mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}_-)\right)\mathclose{}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \ge 0
> \qquad \text{for every } h > 0.$$
>
> As $h \to 0$, both $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}_+$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{w}}\vphantom{w}}_-$ approach $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, and the entries of $\mathbf{H}_f$ are [continuous](vector-calculus-hessian.llms.md#def-continuous-several), so the left side approaches $2\,{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top}\,\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$. Therefore ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top}\,\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \ge 0$ for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$.

> **NOTE:**
>
> **Example 6 (The square of a sum)**  
>
> Let ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = (x_1 + x_2)^2$. This function is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), because it is the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of a [linear function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-linear-function). Its [Hessian](vector-calculus-hessian.llms.md#def-hessian) is
>
> $$\mathbf{H} = \begin{bmatrix}2 & 2 \\ 2 & 2\end{bmatrix}
> \tag{6}$$
>
> at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. For any $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= {(v_1, v_2)}^{\top}$, the [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-quadratic-forms.html#def-quadratic-form) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$ is $2 (v_1 + v_2)^2$, which is never negative. So the Hessian is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite), as [Theorem 3](#thm-convex-hessian-converse) says.

> **NOTE:**
>
> **Corollary 1 (Convex if and only if the Hessian is positive semidefinite)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first and [second partial derivatives](vector-calculus-hessian.llms.md#def-second-partial-derivative) that are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^p$. Then $f$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) [if and only if](https://morrison-lab.github.io/mcs/proof-writing.html#def-iff) the [Hessian](vector-calculus-hessian.llms.md#def-hessian) $\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite) for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$.

> **NOTE:**
>
> *Proof*. Part 1 of [Theorem 2](#thm-convex-hessian) proves that a [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite) [Hessian](vector-calculus-hessian.llms.md#def-hessian) at every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) makes $f$ [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), and [Theorem 3](#thm-convex-hessian-converse) proves that a convex $f$ has a positive semidefinite Hessian at every point.

> **NOTE:**
>
> **Example 7 (Convex along each axis but not convex)**  
>
> Let ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = x_1^2 + 4 x_1 x_2 + x_2^2$. With either coordinate held fixed, it is a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) of the other one. Its [Hessian](vector-calculus-hessian.llms.md#def-hessian) at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is
>
> $$\mathbf{H} = \begin{bmatrix}2 & 4 \\ 4 & 2\end{bmatrix}.
> \tag{7}$$
>
> For $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= {(1, -1)}^{\top}$, the [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-quadratic-forms.html#def-quadratic-form) is
>
> $$\begin{aligned}
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathbf{H} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> &= 2 - 8 + 2 \\
> &= -4.
> \end{aligned}
> \tag{8}$$
>
> So the Hessian is [not positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite), and [Corollary 1](#cor-convex-iff-hessian) says that $f$ is not [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function).

> **NOTE:**
>
> **Theorem 4 (A function convex at a point has a positive semidefinite Hessian there)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first and [second partial derivatives](vector-calculus-hessian.llms.md#def-second-partial-derivative) that are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^p$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 \in \mathbb{R}^p$. If $f$ is [convex at](optimization-convex-sets.llms.md#def-convex-at) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0$, then the [Hessian](vector-calculus-hessian.llms.md#def-hessian) $\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0)$ is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite): its [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form) is nonnegative at every [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector),
>
> $${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \ge 0
> \quad \text{for every } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \in \mathbb{R}^p.
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Let $r > 0$ be a radius for which $f$ is [convex on](optimization-convex-sets.llms.md#def-convex-on) the [open ball](vector-calculus-hessian.llms.md#def-ball) $B$ of radius $r$ around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0$, and fix $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \in \mathbb{R}^p$ with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$. For $h \in \mathopen{}\left(0, r / \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}\right)\mathclose{}$, the [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 + h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 - h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$ are in $B$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0$ is their midpoint, so convexity on $B$ gives
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0) \le \tfrac{1}{2} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 + h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}) + \tfrac{1}{2} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0 - h \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}).
> \tag{10}$$
>
> The proof of [Theorem 3](#thm-convex-hessian-converse) uses convexity only through this midpoint [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality), and only for $h$ near $0$. That proof, with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0$ and $h < r / \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}$, gives ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top}\,\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_0)\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \ge 0$. For $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, the [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form) is $0$.

> **NOTE:**
>
> **Example 8 (The Hessian condition can show that a function is not convex at a point, but cannot show that it is)**  
>
> - For $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 - x_2^2$, the [Hessian](vector-calculus-hessian.llms.md#def-hessian) is $\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \operatorname{diag}(2, -2)$ at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} = {(0, 1)}^{\top}$ gives ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top}\, \mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} = -2 < 0$, so $\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is not [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite). By [Theorem 4](#thm-convex-at-hessian), $f$ is not [convex at](optimization-convex-sets.llms.md#def-convex-at) any [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space).
>
> - For $f(x) = x^3$, the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $f''(0) = 0$ is nonnegative, so the conclusion of [Theorem 4](#thm-convex-at-hessian) holds at $0$, but $f$ is not convex at $0$. Take any $r > 0$, and let $\varepsilon= \tfrac{1}{2} r$. With $x = -\varepsilon$, $y = \tfrac{1}{2} \varepsilon$ and $t = \tfrac{1}{3}$, both points are in the [open ball](vector-calculus-hessian.llms.md#def-ball) of radius $r$ around $0$, and their [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) is $0$:
>
>   $$\begin{aligned}
>   t x + (1 - t) y
>   &= -\tfrac{1}{3} \varepsilon+ \tfrac{2}{3} \cdot \tfrac{1}{2} \varepsilon
>   && \text{(substitute)}
>   \\
>   &= 0,
>   && \text{(} \tfrac{2}{3} \cdot \tfrac{1}{2} = \tfrac{1}{3} \text{)}
>   \end{aligned}
>   \tag{11}$$
>
>   where $f(0) = 0$. The [chord](https://morrison-lab.github.io/mds/algebra-convexity.html#def-chord) is lower:
>
>   $$\begin{aligned}
>   \tfrac{1}{3} f(-\varepsilon) + \tfrac{2}{3} f\mathopen{}\left(\tfrac{1}{2} \varepsilon\right)\mathclose{}
>   &= -\tfrac{1}{3} \varepsilon^3 + \tfrac{2}{3} \cdot \tfrac{1}{8} \varepsilon^3
>   && \text{(substitute)}
>   \\
>   &= -\tfrac{1}{4} \varepsilon^3
>   && \text{(} -\tfrac{4}{12} + \tfrac{1}{12} = -\tfrac{3}{12} \text{)}
>   \\
>   &< 0.
>   && \text{(} \varepsilon> 0 \text{)}
>   \end{aligned}
>   \tag{12}$$
>
>   So the [converse](https://morrison-lab.github.io/mcs/proof-writing.html#def-converse) of [Theorem 4](#thm-convex-at-hessian) is false: a positive semidefinite Hessian at a point does not make $f$ [convex at](optimization-convex-sets.llms.md#def-convex-at) that point.
>
> [Figure 5](#fig-convex-at-hessian) draws the chord for $x^3$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > ch_x_ch <- seq(-1.2, 1.2, length.out = 241)
> > ch_graph_ch <- tibble::tibble(x = ch_x_ch, f = ch_x_ch^3) |>
> >   labelled::set_variable_labels(x = "x", f = "f(x)")
> > ch_ends_ch <- c(-1, 0.5)
> > ch_chord_ch <- tibble::tibble(x = ch_ends_ch, f = ch_ends_ch^3)
> > ch_mid_x_ch <- c(0, 0)
> > ch_mid_f_ch <- c(-0.25, 0)
> > ch_mid_ch <- tibble::tibble(x = ch_mid_x_ch, f = ch_mid_f_ch)
> > ch_mid_cols_ch <- c("#D55E00", "#0072B2")
> > ch_graph_ch |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x, y = f) +
> >   ggplot2::geom_line(colour = "#0072B2") +
> >   ggplot2::geom_line(
> >     data = ch_chord_ch, colour = "#D55E00", linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(data = ch_chord_ch, colour = "#D55E00", size = 2) +
> >   ggplot2::geom_point(data = ch_mid_ch, colour = ch_mid_cols_ch, size = 2) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > ch_x_py = np.linspace(-1.2, 1.2, 241)
> > ch_ends_py = np.array([-1, 0.5])
> > fig, ax = plt.subplots(figsize=(6, 3.5))
> > ax.plot(ch_x_py, ch_x_py**3, color="#0072B2")
> > ax.plot(ch_ends_py, ch_ends_py**3, "--o", color="#D55E00", markersize=4)
> > ax.plot([0], [-0.25], "o", color="#D55E00", markersize=4)
> > ax.plot([0], [0], "o", color="#0072B2", markersize=4)
> > ax.set_xlabel("x")
> > ax.set_ylabel("f(x)")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![The graph of f(x) = x^3 for x from -1.2 to 1.2, flat at the origin. A dashed vermilion chord joins (-1, -1) and (0.5, 0.125) and passes through (0, -0.25), below the graph's value 0 at x = 0.](optimization-convexity_files/figure-html/convex-at-hessian-r-1.png)](optimization-convexity_files/figure-html/convex-at-hessian-r-1.png "Figure 5: The graph of f(x) = x^3 from Example 8, with \varepsilon= 1. Above x = 0, the dashed chord from -1 to \tfrac{1}{2} is at height -\tfrac{1}{4}, which is below f(0) = 0, although f''(0) = 0.")
> >
> > ## Python
> >
> > [![The graph of f(x) = x^3 for x from -1.2 to 1.2, flat at the origin. A dashed vermilion chord joins (-1, -1) and (0.5, 0.125) and passes through (0, -0.25), below the graph's value 0 at x = 0.](optimization-convexity_files/figure-html/convex-at-hessian-python-1.png)](optimization-convexity_files/figure-html/convex-at-hessian-python-1.png "Figure 5: The graph of f(x) = x^3 from Example 8, with \varepsilon= 1. Above x = 0, the dashed chord from -1 to \tfrac{1}{2} is at height -\tfrac{1}{4}, which is below f(0) = 0, although f''(0) = 0.")
> >
> > Figure 5: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of $f(x) = x^3$ from [Example 8](#exm-convex-at-hessian), with $\varepsilon= 1$. Above $x = 0$, the dashed [chord](https://morrison-lab.github.io/mds/algebra-convexity.html#def-chord) from $-1$ to $\tfrac{1}{2}$ is at height $-\tfrac{1}{4}$, which is below $f(0) = 0$, although $f''(0) = 0$.

> **NOTE:**
>
> **Theorem 5 (Second-derivative test for concavity)** Let $f : \mathbb{R}^p \to \mathbb{R}$ have first and [second partial derivatives](vector-calculus-hessian.llms.md#def-second-partial-derivative) that are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^p$.
>
> 1.  $f$ is [concave](https://morrison-lab.github.io/mds/algebra-convexity.html#def-concave) [if and only if](https://morrison-lab.github.io/mcs/proof-writing.html#def-iff) $-\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite) for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$.
> 2.  If $-\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p$, then $f$ is [strictly concave](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-concave).

> **NOTE:**
>
> *Proof*. Its negative $-f$ has the [second partial derivatives](vector-calculus-hessian.llms.md#def-second-partial-derivative) $-\frac{\partial}{\partial x_j}\frac{\partial}{\partial x_k} f$, which are [continuous on](vector-calculus-hessian.llms.md#def-continuous-on) $\mathbb{R}^p$, so its [Hessian](vector-calculus-hessian.llms.md#def-hessian) is $\mathbf{H}_{-f}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = -\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$.
>
> 1.  By the [definition of a concave function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-concave), $f$ is [concave](https://morrison-lab.github.io/mds/algebra-convexity.html#def-concave) [if and only if](https://morrison-lab.github.io/mcs/proof-writing.html#def-iff) $-f$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function). By [Corollary 1](#cor-convex-iff-hessian) applied to $-f$, that holds [if and only if](https://morrison-lab.github.io/mcs/proof-writing.html#def-iff) $-\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite) for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$.
> 2.  Part 2 of [Theorem 2](#thm-convex-hessian), applied to $-f$, makes $-f$ [strictly convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex), so $f$ is [strictly concave](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-concave) by the [definition of a strictly concave function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-concave).

> **NOTE:**
>
> **Example 9 (A strictly concave quadratic function)** Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 1 - x_1^2 - x_2^2$ for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(x_1, x_2)}^{\top}$. Its [Hessian](vector-calculus-hessian.llms.md#def-hessian) is $\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = -2 \mathbf{I}_2$ at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, so $-\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 2 \mathbf{I}_2$. For every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$,
>
> $$\begin{aligned}
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathopen{}\left(2 \mathbf{I}_2\right)\mathclose{} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> &= 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}
> && \text{(} \mathbf{I}_2 \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \text{)}
> \\
> &= 2 \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}^2
> && \text{(} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} = \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}^2 \text{)}
> \\
> &> 0,
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} \ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\text{)}
> \end{aligned}$$
>
> so $-\mathbf{H}_f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and $f$ is [strictly concave](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-concave) by part 2 of [Theorem 5](#thm-concave-hessian). [Figure 6](#fig-concave-hessian) shows the dome that its [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) forms.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > cc_x_cc <- seq(-1.5, 1.5, length.out = 41)
> > cc_square_cc <- cc_x_cc^2
> > cc_sum_cc <- outer(cc_square_cc, cc_square_cc, "+")
> > cc_dome_cc <- 1 - cc_sum_cc
> > cc_stops_cc <- c(0, 1)
> > cc_blue_cols_cc <- c("#CCE0F0", "#0072B2")
> > cc_blue_cc <- list(cc_stops_cc, cc_blue_cols_cc)
> > cc_eye_cc <- list(x = 1.6, y = -1.6, z = 0.9)
> > cc_camera_cc <- list(eye = cc_eye_cc)
> > cc_xtitle_cc <- list(text = "First coordinate, x1")
> > cc_ytitle_cc <- list(text = "Second coordinate, x2")
> > cc_ztitle_cc <- list(text = "Function value, f(x)")
> > cc_xaxis_cc <- list(title = cc_xtitle_cc)
> > cc_yaxis_cc <- list(title = cc_ytitle_cc)
> > cc_zaxis_cc <- list(title = cc_ztitle_cc)
> > cc_scene_cc <- list(
> >   aspectmode = "cube",
> >   xaxis = cc_xaxis_cc,
> >   yaxis = cc_yaxis_cc,
> >   zaxis = cc_zaxis_cc,
> >   camera = cc_camera_cc
> > )
> > plotly::plot_ly() |>
> >   plotly::add_surface(
> >     x = cc_x_cc,
> >     y = cc_x_cc,
> >     z = cc_dome_cc,
> >     colorscale = cc_blue_cc,
> >     showscale = FALSE
> >   ) |>
> >   plotly::layout(scene = cc_scene_cc)
> > ```
> >
> > Show code
> >
> > ``` python
> > import html
> > import numpy as np
> > import plotly.graph_objects as go
> >
> > fig_alt = (
> >     "Surface plot of f(x) = 1 - x1^2 - x2^2 for x1 and x2 from -1.5 to 1.5, a "
> >     "dome with its highest point, height 1, at the origin, falling off "
> >     "equally in every direction."
> > )
> >
> > cc_axis_3d = np.linspace(-1.5, 1.5, 41)
> > cc_x1_3d, cc_x2_3d = np.meshgrid(cc_axis_3d, cc_axis_3d)
> > cc_dome_3d = 1 - cc_x1_3d**2 - cc_x2_3d**2
> > cc_surface_3d = go.Surface(
> >     x=cc_axis_3d, y=cc_axis_3d, z=cc_dome_3d,
> >     colorscale=[[0, "#CCE0F0"], [1, "#0072B2"]], showscale=False)
> > fig = go.Figure(cc_surface_3d)
> > cc_scene_3d = {
> >     "aspectmode": "cube",
> >     "xaxis": {"title": "First coordinate, x1", "nticks": 5},
> >     "yaxis": {"title": "Second coordinate, x2", "nticks": 5},
> >     "zaxis": {"title": "Function value, f(x)", "nticks": 5},
> >     "camera": {"eye": {"x": 1.8, "y": -1.8, "z": 1}},
> > }
> > cc_margin_3d = {"l": 0, "r": 0, "t": 0, "b": 0}
> > fig.update_layout(
> >     scene=cc_scene_3d, margin=cc_margin_3d,
> >     legend={"orientation": "h"});
> > print(
> >     "```{=html}\n"
> >     + f'<div role="img" aria-label="{html.escape(fig_alt)}">\n'
> >     + fig.to_html(full_html=False, include_plotlyjs="cdn")
> >     + "\n</div>\n```"
> > )
> > ```
> >
> > ## R
> >
> > ## Python
> >
> > Figure 6: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of the [strictly concave function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-concave) $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 1 - x_1^2 - x_2^2$ of [Example 9](#exm-concave-hessian) is a dome with its highest point at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$.

> **NOTE:**
>
> **Corollary 2 (Stationary points of a convex function are global minimizers)** If $f$ is as in [Theorem 1](#thm-convex-first-order) and convex, then every stationary point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ of $f$ ([Definition 1 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#def-stationary-point)) is a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer).

> **NOTE:**
>
> *Proof*. For every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$,
>
> $$\begin{aligned}
> f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &\ge f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) + {\mathopen{}\left(\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)\right)\mathclose{}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)
> && \text{(}\href{#eq-supporting-hyperplane}{\text{Equation~3}}\text{ with } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* \text{)}
> \\
> &= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*) + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*)
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^* \text{ is stationary)}
> \\
> &= f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*).
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} = 0 \text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 10 (A convex function, and a non-convex one)**  
>
> - $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + x_2^2 - 2 x_1$ is convex by [Theorem 2](#thm-convex-hessian), since its Hessian is $2 \mathbf{I}_2$ ([Example 10 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#exm-second-order-condition)), so its stationary point ${(1, 0)}^{\top}$ ([Example 2 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#exm-stationary-point)) is a global minimizer, as completing the square showed in [Example 3 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#exm-first-order-condition).
> - Without convexity, a stationary point need not be a minimizer at all: $x_1^2 - x_2^2$ has the stationary point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, which is not a minimizer ([Example 3 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#exm-first-order-condition)).
> - The corollary says nothing about whether a minimizer exists: $e^{2x_1 + x_2} - x_1$ is convex ([Example 4](#exm-convex-hessian)) but has no stationary point, and so no local minimizer ([Example 3 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#exm-first-order-condition)).
>
> [Figure 7](#fig-convex-stationary) draws one slice of each of the first two [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > cs_t <- seq(-2, 2, length.out = 101)
> > cs_names <- c("Convex function", "Non-convex function")
> > cs_curves <- tibble::tibble(
> >   input = c(cs_t + 1, cs_t),
> >   value = c(cs_t^2 - 1, -cs_t^2),
> >   panel = rep(cs_names, each = 101)
> > )
> > cs_points <- tibble::tibble(
> >   input = c(1, 0),
> >   value = c(-1, 0),
> >   panel = cs_names
> > )
> > ggplot2::ggplot(cs_curves, ggplot2::aes(x = input, y = value)) +
> >   ggplot2::geom_line(color = "#0072B2") +
> >   ggplot2::geom_point(data = cs_points, size = 3) +
> >   ggplot2::facet_wrap("panel", scales = "free_x") +
> >   ggplot2::labs(x = "Input that varies", y = "Value")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > cs_t_ax = np.linspace(-2, 2, 101)
> > fig, (ax_convex, ax_saddle) = plt.subplots(
> >     1, 2, figsize=(6, 3.5), sharey=True, layout="constrained"
> > )
> > cs_line = ax_convex.plot(cs_t_ax + 1, cs_t_ax**2 - 1, color="#0072B2")
> > cs_line = ax_convex.plot(1, -1, "o", color="black")
> > ax_convex.set_title("Convex function");
> > ax_convex.set_xlabel("Input that varies")
> > ax_convex.set_ylabel("Value")
> > cs_line = ax_saddle.plot(cs_t_ax, -(cs_t_ax**2), color="#0072B2")
> > cs_line = ax_saddle.plot(0, 0, "o", color="black")
> > ax_saddle.set_title("Non-convex function");
> > ax_saddle.set_xlabel("Input that varies")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Two panels, each with a curve and a black point where the slope is 0. Left: a parabola that opens upward, with its lowest point at input 1 and value minus 1. Right: a parabola that opens downward, with its highest point at input 0 and value 0.](optimization-convexity_files/figure-html/convex-stationary-fig-r-1.png)](optimization-convexity_files/figure-html/convex-stationary-fig-r-1.png "Figure 7: Each panel is a slice through the stationary point of one function in Example 10. On the left, the second coordinate is 0, and the convex function is lowest at its stationary point. On the right, the first coordinate is 0, and the other function is highest at its stationary point.")
> >
> > ## Python
> >
> > [![Two panels, each with a curve and a black point where the slope is 0. Left: a parabola that opens upward, with its lowest point at input 1 and value minus 1. Right: a parabola that opens downward, with its highest point at input 0 and value 0.](optimization-convexity_files/figure-html/convex-stationary-fig-python-1.png)](optimization-convexity_files/figure-html/convex-stationary-fig-python-1.png "Figure 7: Each panel is a slice through the stationary point of one function in Example 10. On the left, the second coordinate is 0, and the convex function is lowest at its stationary point. On the right, the first coordinate is 0, and the other function is highest at its stationary point.")
> >
> > Figure 7: Each panel is a slice through the [stationary point](optimization-optimality.llms.md#def-stationary-point) of one function in [Example 10](#exm-convex-stationary). On the left, the second coordinate is $0$, and the [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) is lowest at its stationary point. On the right, the first coordinate is $0$, and the other function is highest at its stationary point.

# 3 One-sided derivatives

> **NOTE:**
>
> **Theorem 6 (For a convex function, a nonpositive left-hand derivative and a nonnegative right-hand derivative give a global minimum)** Let $f : \mathbb{R}\to \mathbb{R}$ be a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) whose [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) at $c$ exist. If the [left-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-derivative) is at most $0$ and the [right-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-derivative) is at least $0$, then $c$ is a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of $f$:
>
> $$\mathopen{}\left(f'_-(c) \le 0 \text{ and } f'_+(c) \ge 0\right)\mathclose{}
> \implies
> f(c) \le f(x) \text{ for every } x \in \mathbb{R}.
> \tag{13}$$

> **NOTE:**
>
> *Proof*. Fix $h \ne 0$ and $t$ in $(0, 1]$. Convexity at the [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $c + h$ and $c$, with [weight](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) $t$ on $c + h$, gives
>
> $$f(c + th) \le t f(c + h) + (1 - t) f(c),
> \tag{14}$$
>
> and subtracting $f(c)$ from both sides gives
>
> $$f(c + th) - f(c) \le t \mathopen{}\left(f(c + h) - f(c)\right)\mathclose{}.
> \tag{15}$$
>
> Suppose $h > 0$. Dividing [Equation 15](#eq-one-sided-derivative-convex-chord) by the positive number $th$ gives
>
> $${\frac{f\mathopen{}\left(c + th\right)\mathclose{} - f\mathopen{}\left(c\right)\mathclose{}}{th}} \le {\frac{f\mathopen{}\left(c + h\right)\mathclose{} - f\mathopen{}\left(c\right)\mathclose{}}{h}}.
> \tag{16}$$
>
> The left side is the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) at the step $th$. The step is positive and [tends to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) $0$ as $t \to 0^+$. So the left side tends to $f'_+(c)$. The right side does not depend on $t$. A [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) keeps the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality):
>
> $$f'_+(c) \le {\frac{f\mathopen{}\left(c + h\right)\mathclose{} - f\mathopen{}\left(c\right)\mathclose{}}{h}}.
> \tag{17}$$
>
> Multiplying by $h > 0$ gives $f(c + h) - f(c) \ge h f'_+(c)$, and $h f'_+(c) \ge 0$, so $f(c + h) - f(c) \ge 0$.
>
> Suppose $h < 0$. Dividing [Equation 15](#eq-one-sided-derivative-convex-chord) by the negative number $th$ reverses the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality):
>
> $${\frac{f\mathopen{}\left(c + th\right)\mathclose{} - f\mathopen{}\left(c\right)\mathclose{}}{th}} \ge {\frac{f\mathopen{}\left(c + h\right)\mathclose{} - f\mathopen{}\left(c\right)\mathclose{}}{h}}.
> \tag{18}$$
>
> The step $th$ is now negative and tends to $0$ as $t \to 0^+$. So the left side tends to $f'_-(c)$. The limit keeps the inequality:
>
> $$f'_-(c) \ge {\frac{f\mathopen{}\left(c + h\right)\mathclose{} - f\mathopen{}\left(c\right)\mathclose{}}{h}}.
> \tag{19}$$
>
> Multiplying by $h < 0$ reverses the inequality again: $f(c + h) - f(c) \ge h f'_-(c)$, which is at least $0$, because $h < 0$ and $f'_-(c) \le 0$.
>
> In both cases $f(c + h) \ge f(c)$.

> **NOTE:**
>
> **Example 11 (A convex corner with a zero one-sided derivative)** Take $f(w) = \max\mathopen{}\left\{w^2, w^2 + w\right\}\mathclose{}$, which is $w^2$ for $w \le 0$ and $w^2 + w$ for $w > 0$. $w^2$ and $w^2 + w$ each have the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $2 > 0$, so each is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) by [Theorem 2](#thm-convex-hessian), and $f$ is a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) by [Theorem 3 in Convex Sets and Functions](optimization-convex-sets.llms.md#thm-convex-max). For $h > 0$ the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) $\mathopen{}\left(f(h) - f(0)\right)\mathclose{} / h$ is $h + 1$, and for $h < 0$ it is $h$, so the [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) at $0$ are
>
> $$\begin{aligned}
> f'_+(0) &= 1, \\
> f'_-(0) &= 0.
> \end{aligned}
> \tag{20}$$
>
> The [left-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-derivative) is $0$, not negative, so the [strict one-sided derivative test](optimization-critical-points.llms.md#thm-one-sided-derivative-strict) does not apply. [Theorem 6](#thm-one-sided-derivative-convex) does: $f'_-(0) = 0 \le 0$ and $f'_+(0) = 1 \ge 0$, so $0$ is a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of $f$. The right panel of [the one-sided derivative figure](optimization-critical-points.llms.md#fig-one-sided-derivative-test) draws $f$.

> **NOTE:**
>
> **Exercise 1 (A convex corner that faces the other way)** Let $g(w) = \max\mathopen{}\left\{w^2, w^2 - w\right\}\mathclose{}$, which is $w^2 - w$ for $w < 0$ and $w^2$ for $w \ge 0$. $g$ is the mirror image $g(w) = f(-w)$ of the [function](https://morrison-lab.github.io/mcs/functions.html#def-function) $f$ in [Example 11](#exm-one-sided-derivative-convex).
>
> > **TIP:**
> >
> > Show that $g$ is a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) with [Theorem 2](#thm-convex-hessian) and [Theorem 3 in Convex Sets and Functions](optimization-convex-sets.llms.md#thm-convex-max), find its [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) at $0$, and compare them with [Theorem 6](#thm-one-sided-derivative-convex).
>
> Use the [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) of $g$ at $0$ to decide whether $0$ is a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of $g$.

> **NOTE:**
>
> *Solution 1*. Yes: $0$ is a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of $g$.
>
> $w^2$ and $w^2 - w$ each have the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $2 > 0$, so each is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) by [Theorem 2](#thm-convex-hessian), and $g$ is a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) by [Theorem 3 in Convex Sets and Functions](optimization-convex-sets.llms.md#thm-convex-max).
>
> For $h > 0$ the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) $\mathopen{}\left(g(h) - g(0)\right)\mathclose{} / h$ is $h$, and for $h < 0$ it is $h - 1$, so the [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) at $0$ are
>
> $$\begin{aligned}
> g'_+(0) &= 0, \\
> g'_-(0) &= -1.
> \end{aligned}
> \tag{21}$$
>
> $g'_-(0) = -1 \le 0$ and $g'_+(0) = 0 \ge 0$, so [Theorem 6](#thm-one-sided-derivative-convex) says that $0$ is a global minimizer of $g$.

> **NOTE:**
>
> *Remark 2* (Without convexity, the non-strict condition does not give a minimum). [Theorem 6](#thm-one-sided-derivative-convex) needs $f$ to be a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function). $h(x) = x^3$ is not [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function): at the midpoint of $-1$ and $0$, $h(-1/2) = -1/8$ lies above the [chord](https://morrison-lab.github.io/mds/algebra-convexity.html#def-chord)’s height $\mathopen{}\left(h(-1) + h(0)\right)\mathclose{} / 2 = -1/2$. $h$ is [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $0$ with $h'(0) = 0$, so both of its [one-sided derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative) at $0$ are $0$, and $h'_-(0) \le 0$ and $h'_+(0) \ge 0$ both hold. Yet $h(x) < 0 = h(0)$ for every $x < 0$, so $0$ is not even a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) of $h$. The [strict one-sided derivative test](optimization-critical-points.llms.md#thm-one-sided-derivative-strict) does not apply either, because neither one-sided derivative is strictly signed.

# 4 Convex optimization problems

> **NOTE:**
>
> **Definition 2 (Convex optimization problem, convex problem)** A [minimization problem](optimization-constrained.llms.md#def-minimization-problem) whose [objective function](optimization-constrained.llms.md#def-objective-function) is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) and whose [feasible set](optimization-constrained.llms.md#def-feasible-set) is a [convex set](optimization-convex-sets.llms.md#def-convex-set) is a **convex optimization problem** (or **convex problem**) [\[3\]](#ref-wikipedia_convex_optimization).

> **NOTE:**
>
> **Example 12 (Minimizing over a line, and over a circle)** Let $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = x_1^2 + x_2^2$. Its [Hessian](vector-calculus-hessian.llms.md#def-hessian) is $2 \mathbf{I}_2$ at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, which is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite), so $f$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) by part 1 of [Theorem 2](#thm-convex-hessian).
>
> - Minimizing $f$ subject to $3 x_1 + 4 x_2 = 5$, as in [the example of a minimization problem](optimization-constrained.llms.md#exm-minimization-problem), is a [convex problem](#def-convex-optimization-problem). Its [feasible set](optimization-constrained.llms.md#def-feasible-set) $L = \mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^2 : 3 x_1 + 4 x_2 = 5\right\}\mathclose{}$ is a [convex set](optimization-convex-sets.llms.md#def-convex-set): for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in L$ and $t \in [0, 1]$,
>
>   $$\begin{aligned}
>   3 \mathopen{}\left(t x_1 + (1 - t) y_1\right)\mathclose{} + 4 \mathopen{}\left(t x_2 + (1 - t) y_2\right)\mathclose{}
>   &= t \mathopen{}\left(3 x_1 + 4 x_2\right)\mathclose{} + (1 - t) \mathopen{}\left(3 y_1 + 4 y_2\right)\mathclose{}
>   && \text{(distribute and regroup)}
>   \\
>   &= 5 t + 5 (1 - t)
>   && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in L \text{)}
>   \\
>   &= 5,
>   && \text{(arithmetic)}
>   \end{aligned}$$
>
>   so $t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in L$.
>
> - Minimizing the same $f$ subject to $x_1^2 + x_2^2 = 1$ is not a [convex problem](#def-convex-optimization-problem), because its [feasible set](optimization-constrained.llms.md#def-feasible-set), the [unit circle](https://morrison-lab.github.io/mds/algebra-trigonometry.html#def-unit-circle) $C$, is not a [convex set](optimization-convex-sets.llms.md#def-convex-set): ${(1, 0)}^{\top}$ and ${(-1, 0)}^{\top}$ are in $C$, but with $t = \tfrac{1}{2}$ the point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ is not, since $0^2 + 0^2 = 0 \ne 1$.
>
> [Figure 8](#fig-convex-optimization-problem) shows both feasible sets.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > cop_x1_fc <- seq(-1.5, 2.5, length.out = 2)
> > cop_x2_fc <- (5 - 3 * cop_x1_fc) / 4
> > cop_line_fc <- tibble::tibble(x1 = cop_x1_fc, x2 = cop_x2_fc)
> > cop_angle_fc <- seq(0, 2 * pi, length.out = 201)
> > cop_cos_fc <- cos(cop_angle_fc)
> > cop_sin_fc <- sin(cop_angle_fc)
> > cop_circle_fc <- tibble::tibble(x1 = cop_cos_fc, x2 = cop_sin_fc)
> > cop_line_pts_x1_fc <- c(-1, 1)
> > cop_line_pts_x2_fc <- c(2, 0.5)
> > cop_line_pts_fc <- tibble::tibble(
> >   x1 = cop_line_pts_x1_fc,
> >   x2 = cop_line_pts_x2_fc
> > )
> > cop_circle_pts_x1_fc <- c(-1, 1)
> > cop_circle_pts_x2_fc <- c(0, 0)
> > cop_circle_pts_fc <- tibble::tibble(
> >   x1 = cop_circle_pts_x1_fc,
> >   x2 = cop_circle_pts_x2_fc
> > )
> > cop_origin_fc <- tibble::tibble(x1 = 0, x2 = 0)
> > cop_aes_fc <- ggplot2::aes(x = x1, y = x2)
> > ggplot2::ggplot() +
> >   ggplot2::geom_line(
> >     data = cop_line_fc, mapping = cop_aes_fc, colour = "#0072B2"
> >   ) +
> >   ggplot2::geom_point(
> >     data = cop_line_pts_fc, mapping = cop_aes_fc,
> >     colour = "#0072B2", size = 3
> >   ) +
> >   ggplot2::geom_path(
> >     data = cop_circle_fc, mapping = cop_aes_fc, colour = "#D55E00"
> >   ) +
> >   ggplot2::geom_line(
> >     data = cop_circle_pts_fc, mapping = cop_aes_fc,
> >     colour = "#D55E00", linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(
> >     data = cop_circle_pts_fc, mapping = cop_aes_fc,
> >     colour = "#D55E00", size = 3
> >   ) +
> >   ggplot2::geom_point(
> >     data = cop_origin_fc, mapping = cop_aes_fc,
> >     colour = "#D55E00", shape = 21, fill = "white", size = 3
> >   ) +
> >   ggplot2::coord_fixed() +
> >   ggplot2::labs(x = "x1", y = "x2")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > cop_x1_fc = np.array([-1.5, 2.5])
> > cop_angle_fc = np.linspace(0, 2 * np.pi, 201)
> > fig, ax = plt.subplots(figsize=(4.5, 4.5), layout="constrained")
> > ax.plot(cop_x1_fc, (5 - 3 * cop_x1_fc) / 4, color="#0072B2");
> > ax.plot([-1, 1], [2, 0.5], "o", color="#0072B2", markersize=8);
> > ax.plot(np.cos(cop_angle_fc), np.sin(cop_angle_fc), color="#D55E00");
> > ax.plot([-1, 1], [0, 0], "o--", color="#D55E00", markersize=8);
> > ax.plot(0, 0, "o", color="#D55E00", markerfacecolor="white", markersize=8);
> > ax.set_aspect("equal");
> > ax.set_xlabel("x1");
> > ax.set_ylabel("x2");
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Two feasible sets in the plane. A blue line, 3 x1 + 4 x2 = 5, holds two blue points, (-1, 2) and (1, 0.5), and the segment between them lies on the line. A vermilion unit circle holds two vermilion points, (1, 0) and (-1, 0); the dashed segment between them crosses the inside of the circle, through an open circle at the origin, which is not on the circle.](optimization-convexity_files/figure-html/convex-optimization-problem-r-3.png)](optimization-convexity_files/figure-html/convex-optimization-problem-r-3.png "Figure 8: The two feasible sets of Example 12. The segment between two points of the line stays on the line, so minimizing over the line is a convex problem. The segment between two points of the circle leaves it, through \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, so minimizing over the circle is not.")
> >
> > ## Python
> >
> > [![Two feasible sets in the plane. A blue line, 3 x1 + 4 x2 = 5, holds two blue points, (-1, 2) and (1, 0.5), and the segment between them lies on the line. A vermilion unit circle holds two vermilion points, (1, 0) and (-1, 0); the dashed segment between them crosses the inside of the circle, through an open circle at the origin, which is not on the circle.](optimization-convexity_files/figure-html/convex-optimization-problem-python-1.png)](optimization-convexity_files/figure-html/convex-optimization-problem-python-1.png "Figure 8: The two feasible sets of Example 12. The segment between two points of the line stays on the line, so minimizing over the line is a convex problem. The segment between two points of the circle leaves it, through \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, so minimizing over the circle is not.")
> >
> > Figure 8: The two [feasible sets](optimization-constrained.llms.md#def-feasible-set) of [Example 12](#exm-convex-optimization-problem). The segment between two points of the line stays on the line, so minimizing over the line is a [convex problem](#def-convex-optimization-problem). The segment between two points of the circle leaves it, through $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, so minimizing over the circle is not.

# 5 Bounds from tangent lines

> **NOTE:**
>
> **Theorem 7 (The exponential function lies above its tangent line at zero)** For every [real](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers) $x$,
>
> $${\operatorname{exp}\mathopen{}\left\{x\right\}\mathclose{}} \ge 1 + x,$$
>
> with equality exactly when $x = 0$.

> **NOTE:**
>
> *Proof*. Let $g(x) = {\operatorname{exp}\mathopen{}\left\{x\right\}\mathclose{}} - 1 - x$. The [exponential function](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) has [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) ${\operatorname{exp}\mathopen{}\left\{x\right\}\mathclose{}} > 0$ at every $x$, so it is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) by [Theorem 2](#thm-convex-hessian). The [function](https://morrison-lab.github.io/mcs/functions.html#def-function) $g$ differs from it by a [linear function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-linear-function), so $g$ is convex too. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $g$ is $\frac{d g(x)}{d x} = {\operatorname{exp}\mathopen{}\left\{x\right\}\mathclose{}} - 1$, which is $0$ at $x = 0$. By [Corollary 2](#cor-convex-stationary), $0$ is a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of $g$, and $g(0) = 0$, so $g(x) \ge 0$ for every $x$.
>
> Suppose $g(x) = 0$ for some $x$. Then $x$ is also a global minimizer of $g$, and so a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer). [Fermat’s theorem](optimization-optimality.llms.md#thm-fermat) gives $\frac{d g(x)}{d x} = {\operatorname{exp}\mathopen{}\left\{x\right\}\mathclose{}} - 1 = 0$. Then ${\operatorname{exp}\mathopen{}\left\{x\right\}\mathclose{}} = 1 = {\operatorname{exp}\mathopen{}\left\{0\right\}\mathclose{}}$, which gives $x = 0$ because the exponential function is injective.

> **NOTE:**
>
> **Example 13 (The bound at three values)** [Figure 9](#fig-exp-above-tangent) draws the [exponential function](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) and its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) at $0$:
>
> - At $x = 1$, ${\operatorname{exp}\mathopen{}\left\{x\right\}\mathclose{}}$ is about $2.718$ and $1 + x$ is $2$.
> - At $x = -1$, ${\operatorname{exp}\mathopen{}\left\{x\right\}\mathclose{}}$ is about $0.368$ and $1 + x$ is $0$.
> - At $x = 0$, both are $1$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > exponents <- seq(-2, 1.5, by = 0.05)
> > exp_grid <- tibble::tibble(x = exponents) |>
> >   dplyr::mutate(curve = exp(x), tangent = 1 + x) |>
> >   labelled::set_variable_labels(
> >     x = "Exponent, x",
> >     curve = "Value"
> >   )
> > exp_grid |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x, y = curve) +
> >   ggplot2::geom_line(colour = "#0072B2", linewidth = 1) +
> >   ggplot2::geom_line(
> >     ggplot2::aes(y = tangent),
> >     colour = "#D55E00",
> >     linetype = "dashed"
> >   )
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > exp_x = np.linspace(-2, 1.5, 71)
> > exp_curve = np.exp(exp_x)
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.plot(exp_x, exp_curve, color="#0072B2")
> > ax.plot(exp_x, 1 + exp_x, "--", color="#D55E00")
> > ax.set_xlabel("Exponent, x")
> > ax.set_ylabel("Value")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![The blue curve exp(x) and the dashed vermilion line 1 + x, for x from -2 to 1.5. They touch at x equal to 0, where both are 1, and the curve is above the line everywhere else.](optimization-convexity_files/figure-html/exp-above-tangent-r-3.png)](optimization-convexity_files/figure-html/exp-above-tangent-r-3.png "Figure 9: The exponential function (solid blue) and its tangent line at 0 (dashed) touch only at 0.")
> >
> > ## Python
> >
> > [![The blue curve exp(x) and the dashed vermilion line 1 + x, for x from -2 to 1.5. They touch at x equal to 0, where both are 1, and the curve is above the line everywhere else.](optimization-convexity_files/figure-html/exp-above-tangent-python-1.png)](optimization-convexity_files/figure-html/exp-above-tangent-python-1.png "Figure 9: The exponential function (solid blue) and its tangent line at 0 (dashed) touch only at 0.")
> >
> > Figure 9: The [exponential function](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) (solid blue) and its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) at $0$ (dashed) touch only at $0$.

> **NOTE:**
>
> **Corollary 3 (The natural logarithm lies below its tangent line at one)** For every $t > 0$,
>
> $${\operatorname{log}\mathopen{}\left\{t\right\}\mathclose{}} \le t - 1,$$
>
> with equality exactly when $t = 1$.

> **NOTE:**
>
> *Proof*. Put $x = {\operatorname{log}\mathopen{}\left\{t\right\}\mathclose{}}$, so that ${\operatorname{exp}\mathopen{}\left\{x\right\}\mathclose{}} = t$ by the [inverse relation of the logarithm and the exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#thm-exp-log-inverse). By [Theorem 7](#thm-exp-above-tangent), $t = {\operatorname{exp}\mathopen{}\left\{x\right\}\mathclose{}} \ge 1 + x = 1 + {\operatorname{log}\mathopen{}\left\{t\right\}\mathclose{}}$, which is ${\operatorname{log}\mathopen{}\left\{t\right\}\mathclose{}} \le t - 1$. Equality holds exactly when $x = 0$, that is, when ${\operatorname{log}\mathopen{}\left\{t\right\}\mathclose{}} = 0$, that is, when $t = 1$.

> **NOTE:**
>
> **Example 14 (The bound at two and at one half)**  
>
> At $t = 2$, ${\operatorname{log}\mathopen{}\left\{t\right\}\mathclose{}}$ is about $0.693$, which is at most $t - 1 = 1$. At $t = 0.5$, ${\operatorname{log}\mathopen{}\left\{t\right\}\mathclose{}}$ is about $-0.693$, which is at most $t - 1 = -0.5$.

# Definitions on this page

- [Definition 1 (Tangent plane)](#def-tangent-plane)
- [Definition 2 (Convex optimization problem, convex problem)](#def-convex-optimization-problem)

Back to top

## References

\[1\]

H. Zhou, “Optimization and multivariate calculus.” Lecture notes for Biostat 216, Mathematical Methods for Biostatistics, University of California, Los Angeles, 2024. Accessed: Oct. 05, 2026. \[Online\]. Available: <https://ucla-biostat-216.github.io/2024fall/slides/13-optim/13-optim.html>

\[2\]

Wikipedia contributors, “Tangent space — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Tangent_space>

\[3\]

Wikipedia contributors, “Convex optimization — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Convex_optimization>
