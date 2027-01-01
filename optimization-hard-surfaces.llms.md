# Hard Cost Surfaces

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 14:56:24 (PST)

# 1 Crossing a narrow valley

> **NOTE:**
>
> **Definition 1 (Rosenbrock function)** The **Rosenbrock function** is the [polynomial](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial) on $\mathbb{R}^2$
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \stackrel{\text{def}}{=}100\mathopen{}\left(x_2 - x_1^2\right)\mathclose{}^2 + \mathopen{}\left(1 - x_1\right)\mathclose{}^2,
> \qquad \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(x_1, x_2)}^{\top}.$$
>
> It is a standard test problem for optimizers [\[1\]](#ref-wikipedia_rosenbrock_function).

> **NOTE:**
>
> **Example 1 (Values of the Rosenbrock function)** We evaluate the [Rosenbrock function](#def-rosenbrock-function) at the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $(1, 1)$, at the origin, and at the standard starting point $(-1.2, 1)$. Then we evaluate it along the curve $x_2 = x_1^2$, which is the floor of a narrow, curved valley.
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

[Figure 1](#fig-rosenbrock-function) shows the valley from above, and [Figure 2](#fig-rosenbrock-function-3d) shows how steep its sides are.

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
> [![Contour plot of the Rosenbrock function over first coordinates from -2 to 2 and second coordinates from -1 to 3. The contours are nested curved bands around a narrow parabola-shaped valley along the dashed curve x2 equals x1 squared, with steep walls on both sides. Three marked points, each with its own colour and shape: the minimizer at (1, 1) on the valley floor, a blue circle, the origin on the valley floor, a green square, and the standard starting point (-1.2, 1), an orange triangle, on the left, just outside the dashed curve.](optimization-hard-surfaces_files/figure-html/rosenbrock-contours-r-1.png)](optimization-hard-surfaces_files/figure-html/rosenbrock-contours-r-1.png "Figure 1: Level curves of the Rosenbrock function, with the curve x_2 = x_1^2 (dashed) along the floor of the valley. The minimizer, the origin and the starting point are marked.")
>
> ## Python
>
> [![Contour plot of the Rosenbrock function over first coordinates from -2 to 2 and second coordinates from -1 to 3. The contours are nested curved bands around a narrow parabola-shaped valley along the dashed curve x2 equals x1 squared, with steep walls on both sides. Three marked points, each with its own colour and shape: the minimizer at (1, 1) on the valley floor, a blue circle, the origin on the valley floor, a green square, and the standard starting point (-1.2, 1), an orange triangle, on the left, just outside the dashed curve.](optimization-hard-surfaces_files/figure-html/rosenbrock-contours-python-1.png)](optimization-hard-surfaces_files/figure-html/rosenbrock-contours-python-1.png "Figure 1: Level curves of the Rosenbrock function, with the curve x_2 = x_1^2 (dashed) along the floor of the valley. The minimizer, the origin and the starting point are marked.")
>
> Figure 1: [Level curves](vector-calculus-gradients.llms.md#def-level-curve) of the [Rosenbrock function](#def-rosenbrock-function), with the curve $x_2 = x_1^2$ (dashed) along the floor of the valley. The [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), the origin and the starting point are marked.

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
> Figure 2: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of the [Rosenbrock function](#def-rosenbrock-function), the surface whose [level curves](vector-calculus-gradients.llms.md#def-level-curve) are in [Figure 1](#fig-rosenbrock-function), with the curve $x_2 = x_1^2$ (dashed) along the bottom of the valley. The [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), the origin and the starting point are marked.

> **NOTE:**
>
> **Exercise 1 (Slope of the Rosenbrock function)** Let $f$ be the [Rosenbrock function](#def-rosenbrock-function).
>
> Compute the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $f$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$.

> **NOTE:**
>
> *Solution 1*. The first [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) of $f$ involves both [coordinates](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-coordinates), and the second involves only $x_1$. The chain rule, applied to each term, gives both [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative):
>
> $$\begin{aligned}
> &\frac{\partial}{\partial x_1} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}
> \\
> &\quad = 200 {\mathopen{}\left(x_2 - x_1^2\right)\mathclose{}} \mathopen{}\left(-2 x_1\right)\mathclose{} + 2 \mathopen{}\left(1 - x_1\right)\mathclose{} \mathopen{}\left(-1\right)\mathclose{}
> \\
> &\quad = -400 x_1 {\mathopen{}\left(x_2 - x_1^2\right)\mathclose{}} - 2 \mathopen{}\left(1 - x_1\right)\mathclose{},
> \end{aligned}
> \tag{1}$$
>
> and
>
> $$\frac{\partial}{\partial x_2} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}
> = 200 {\mathopen{}\left(x_2 - x_1^2\right)\mathclose{}}.
> \tag{2}$$
>
> They are the entries of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative):
>
> $$\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) =
> \begin{bmatrix}
> -400 x_1 {\mathopen{}\left(x_2 - x_1^2\right)\mathclose{}} - 2 \mathopen{}\left(1 - x_1\right)\mathclose{} \\
> 200 {\mathopen{}\left(x_2 - x_1^2\right)\mathclose{}}
> \end{bmatrix}.
> \tag{3}$$

The next code block compares [Equation 3](#eq-rosenbrock-gradient) with central finite differences at the starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $(-1.2, 1)$.

## R

Show code

``` downlit
rosenbrock_grad_rg <- function(x) {
  gap <- x[1]^2 - x[2]
  c(400 * x[1] * gap - 2 * (1 - x[1]), -200 * gap)
}

start_rg <- c(-1.2, 1)
h_rg <- 1e-5
rise_first_rg <- rosenbrock_rf(-1.2 + h_rg, 1) -
  rosenbrock_rf(-1.2 - h_rg, 1)
rise_second_rg <- rosenbrock_rf(-1.2, 1 + h_rg) -
  rosenbrock_rf(-1.2, 1 - h_rg)
rises_rg <- c(rise_first_rg, rise_second_rg)
rbind(
  formula = rosenbrock_grad_rg(start_rg),
  differences = rises_rg / (2 * h_rg)
)
#>               [,1] [,2]
#> formula     -215.6  -88
#> differences -215.6  -88
```

## Python

Show code

``` python
import numpy as np


def rosenbrock_grad_rg(x):
    gap = x[0] ** 2 - x[1]
    return np.array([400 * x[0] * gap - 2 * (1 - x[0]), -200 * gap])


start_rg = np.array([-1.2, 1.0])
h_rg = 1e-5
rise_first_rg = (
    rosenbrock_rf(-1.2 + h_rg, 1) - rosenbrock_rf(-1.2 - h_rg, 1)
)
rise_second_rg = (
    rosenbrock_rf(-1.2, 1 + h_rg) - rosenbrock_rf(-1.2, 1 - h_rg)
)
rises_rg = np.array([rise_first_rg, rise_second_rg])
print("formula:    ", rosenbrock_grad_rg(start_rg))
#> formula:     [-215.6  -88. ]
print("differences:", rises_rg / (2 * h_rg))
#> differences: [-215.60000005  -88.        ]
```

The formula and the differences agree.

> **NOTE:**
>
> **Exercise 2 (First step on the Rosenbrock function)** [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) on the [Rosenbrock function](#def-rosenbrock-function) $f$ starts from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}} = {(-1.2, 1)}^{\top}$, with [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s= 0.001$.
>
> Compute the first [iterate](optimization-newton.llms.md#def-iterate), ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(1)}}$.

> **NOTE:**
>
> *Solution 2*. At the starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space), ${\mathopen{}\left(x_2 - x_1^2\right)\mathclose{}}$ is $-0.44$ and $1 - x_1$ is $2.2$. So the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of [Equation 3](#eq-rosenbrock-gradient) is
>
> $$\begin{aligned}
> \nabla f({{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}})
> &= \begin{bmatrix}480 \times (-0.44) - 4.4 \\ 200 \times (-0.44)\end{bmatrix}
> \\
> &= \begin{bmatrix}-215.6 \\ -88\end{bmatrix}.
> \end{aligned}
> \tag{4}$$
>
> The first [iterate](optimization-newton.llms.md#def-iterate) follows from [Definition 1 in Gradient Descent](optimization-gradient-descent.llms.md#def-gradient-descent) and [Equation 4](#eq-rosenbrock-start-gradient):
>
> $$\begin{aligned}
> {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(1)}}
> &= \begin{bmatrix}-1.2 \\ 1\end{bmatrix} - 0.001 \begin{bmatrix}-215.6 \\ -88\end{bmatrix}
> \\
> &= \begin{bmatrix}-0.9844 \\ 1.088\end{bmatrix}.
> \end{aligned}
> \tag{5}$$
>
> This one step lowers $f$ from $24.2$ to $5.35$.

> **NOTE:**
>
> **Exercise 3 (A thousand steps along the valley)** Continue the [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) of [Exercise 2](#exr-rosenbrock-first-step) to $1000$ steps.
>
> Compare the last [iterate](optimization-newton.llms.md#def-iterate) with the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $(1, 1)$.

> **NOTE:**
>
> *Solution 3*.
>
> ## R
>
> Show code
>
> ``` downlit
> n_steps_rg <- 1000
> path_rg <- matrix(start_rg, n_steps_rg + 1, 2, byrow = TRUE)
> for (k in seq_len(n_steps_rg)) {
>   slope_rg <- rosenbrock_grad_rg(path_rg[k, ])
>   path_rg[k + 1, ] <- path_rg[k, ] - 0.001 * slope_rg
> }
> last_rg <- path_rg[n_steps_rg + 1, ]
> square_rg <- sum((last_rg - c(1, 1))^2)
> distance_rg <- sqrt(square_rg)
> last_value_rg <- rosenbrock_rf(last_rg[1], last_rg[2])
> c(last_rg, value = last_value_rg, distance = distance_rg)
> #>                         value  distance 
> #> 0.3272628 0.1040128 0.4535290 1.1204323
> ```
>
> ## Python
>
> Show code
>
> ``` python
> n_steps_rg = 1000
> path_rg = np.tile(start_rg, (n_steps_rg + 1, 1))
> for k in range(n_steps_rg):
>     slope_rg = rosenbrock_grad_rg(path_rg[k])
>     path_rg[k + 1] = path_rg[k] - 0.001 * slope_rg
> last_rg = path_rg[-1]
> square_rg = np.sum((last_rg - 1) ** 2)
> distance_rg = np.sqrt(square_rg)
> print("last iterate:", last_rg)
> #> last iterate: [0.32726277 0.1040128 ]
> last_value_rg = rosenbrock_rf(last_rg[0], last_rg[1])
> print("value:", last_value_rg)
> #> value: 0.45352902482768304
> print("distance:", distance_rg)
> #> distance: 1.1204322541478484
> ```
>
> The last [iterate](optimization-newton.llms.md#def-iterate) is about $(0.33, 0.1)$. It is still $1.12$ away from the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $(1, 1)$. The distance at the start was 2.2.
>
> The first step lowered the function by 18.8, and the other $999$ steps together lowered it by only 4.9. [Figure 3](#fig-rosenbrock-path) shows why. The first step lands on the valley floor. The rest follow the floor, where the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) is small.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # The same contour levels as in the first figure of the valley.
> > levels_rg <- c(1, 3, 10, 30, 100, 300, 1000)
> > path_data_rg <- data.frame(x1 = path_rg[, 1], x2 = path_rg[, 2])
> > ends_rg <- rbind(start_rg, last_rg, c(1, 1))
> > names_rg <- c("start", "after 1000 steps", "minimizer")
> > ends_data_rg <- data.frame(
> >   name = names_rg,
> >   x1 = ends_rg[, 1],
> >   x2 = ends_rg[, 2]
> > )
> > colours_rg <- c("#D55E00", "#8E4585", "#0072B2")
> > shapes_rg <- c(17, 18, 16)
> > aes_rg <- ggplot2::aes(x1, x2)
> > contour_aes_rg <- ggplot2::aes(z = f)
> > ends_aes_rg <- ggplot2::aes(colour = name, shape = name)
> > ggplot2::ggplot(rf_grid, aes_rg) +
> >   ggplot2::geom_contour(
> >     contour_aes_rg,
> >     colour = "grey60",
> >     breaks = levels_rg # check-unexplained-choices: allow
> >   ) +
> >   ggplot2::geom_path(data = path_data_rg, linewidth = 0.8) +
> >   ggplot2::geom_point(ends_aes_rg, data = ends_data_rg, size = 3) +
> >   ggplot2::scale_colour_manual(values = colours_rg, limits = names_rg) +
> >   ggplot2::scale_shape_manual(values = shapes_rg, limits = names_rg) +
> >   ggplot2::coord_equal(xlim = c(-2, 2), ylim = c(-1, 3)) +
> >   ggplot2::labs(
> >     x = "first coordinate", y = "second coordinate",
> >     colour = NULL, shape = NULL
> >   ) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > # The same contour levels as in the first figure of the valley.
> > levels_rg = [1, 3, 10, 30, 100, 300, 1000]
> > heights_rg = rosenbrock_rf(g1_rf, g2_rf)
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.contour(g1_rf, g2_rf, heights_rg, levels=levels_rg, colors="grey")
> > ax.plot(path_rg[:, 0], path_rg[:, 1], color="black")
> > ax.plot(start_rg[0], start_rg[1], "^", color="#D55E00",
> >         markersize=8, label="start")
> > ax.plot(last_rg[0], last_rg[1], "D", color="#8E4585",
> >         markersize=8, label="after 1000 steps")
> > ax.plot(1, 1, "o", color="#0072B2", markersize=8, label="minimizer")
> > ax.set_aspect("equal")
> > ax.set_xlim(-2, 2)
> > #> (-2.0, 2.0)
> > ax.set_ylim(-1, 3)
> > #> (-1.0, 3.0)
> > ax.set_xlabel("first coordinate")
> > ax.set_ylabel("second coordinate")
> > fig.legend(loc="outside lower center", ncol=3)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Contour plot of the Rosenbrock function over first coordinates from -2 to 2 and second coordinates from -1 to 3, with the path of 1000 gradient descent steps. From the start at (-1.2, 1), an orange triangle, the path drops onto the curved valley floor in one step. It then follows the floor down past the origin and ends at a purple diamond near (0.33, 0.10), far short of the minimizer at (1, 1), a blue circle.](optimization-hard-surfaces_files/figure-html/rosenbrock-path-figure-r-1.png)](optimization-hard-surfaces_files/figure-html/rosenbrock-path-figure-r-1.png "Figure 3: The path of 1000 gradient descent steps on the Rosenbrock function, from the start in Exercise 2, over the level curves. The levels are those of Figure 1, about three times apart, because equal gaps would leave the valley floor empty.")
> >
> > ## Python
> >
> > [![Contour plot of the Rosenbrock function over first coordinates from -2 to 2 and second coordinates from -1 to 3, with the path of 1000 gradient descent steps. From the start at (-1.2, 1), an orange triangle, the path drops onto the curved valley floor in one step. It then follows the floor down past the origin and ends at a purple diamond near (0.33, 0.10), far short of the minimizer at (1, 1), a blue circle.](optimization-hard-surfaces_files/figure-html/rosenbrock-path-figure-python-1.png)](optimization-hard-surfaces_files/figure-html/rosenbrock-path-figure-python-1.png "Figure 3: The path of 1000 gradient descent steps on the Rosenbrock function, from the start in Exercise 2, over the level curves. The levels are those of Figure 1, about three times apart, because equal gaps would leave the valley floor empty.")
> >
> > Figure 3: The path of $1000$ [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) steps on the [Rosenbrock function](#def-rosenbrock-function), from the start in [Exercise 2](#exr-rosenbrock-first-step), over the [level curves](vector-calculus-gradients.llms.md#def-level-curve). The levels are those of [Figure 1](#fig-rosenbrock-function), about three times apart, because equal gaps would leave the valley floor empty.

# 2 Ending in one of several wells

> **NOTE:**
>
> **Definition 2 (Basin of attraction)** For given [step lengths](optimization-gradient-descent.llms.md#def-gradient-descent), the **basin of attraction** of a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ under [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) is the [set](https://morrison-lab.github.io/mcs/sets.html#def-set) of starting points ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{(0)}}$ from which the [iterates](optimization-newton.llms.md#def-iterate) [converge](optimization-newton.llms.md#def-vector-sequence-limit) to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^*$ [\[2\]](#ref-wikipedia_attractor).

> **NOTE:**
>
> **Example 2 (Basins of a double-well function)** Let $f(x) = x^4 - 2x^2$, so $\frac{\partial}{\partial x} f(x) = 4x(x - 1)(x + 1)$ and the [stationary points](optimization-optimality.llms.md#def-stationary-point) are $-1$, $0$ and $1$. Both $-1$ and $1$ are [local minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), with $f(\pm 1) = -1$, and $0$ is a [local maximizer](optimization-optimality.llms.md#def-local-maximizer). We run [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with the fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s= 0.05$ for 200 steps from the starting points $-1.5$, $-0.5$, $-0.1$, $0.1$, $0.5$, $1.5$ and $3$, and for three steps from ${{x}^{(0)}} = 4$.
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
> for step in range(3):
>     basin_far_bs.append(basin_next_bs(basin_far_bs[-1]))
> print([float(f"{v:.3g}") for v in basin_far_bs])
> #> [4.0, -8.0, 92.8, -160000.0]
> ```
>
> Each of the six starts between $-1.5$ and $1.5$ ends at $-1$ or $1$, whichever lies on its own side of $0$, so for these starts the sign of the starting point decides which of the two the run reaches. A run from $0$ itself never moves, because $\frac{\partial}{\partial x} f(0) = 0$. The [basin of attraction](#def-basin-of-attraction) of $1$ is not all of $(0, \infty)$: the first step from ${{x}^{(0)}} = 3$ lands at $-1.8$, on the other side of $0$, and the run ends at $-1$. From ${{x}^{(0)}} = 4$ the [iterates](optimization-newton.llms.md#def-iterate), starting with ${{x}^{(0)}}$ itself, are $4$, $-8$, $92.8$ and $-1.6\times 10^{5}$, which grow in [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) at every step shown. Both of these starts are far from $0$, where the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is large and so the step $s\frac{\partial}{\partial x} f(x)$ is long. From ${{x}^{(0)}} = 3$ that step is $96\,s$ long, so the first step stays on the positive side of $0$ only when $s$ is below $0.03125$. So the basin of $1$ depends on $s$, and with $s= 0.05$ the basin is not a half-line.
>
> [Figure 4](#fig-basin-of-attraction) shows the runs that stay on their own side of $0$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # Uses basin_step_bs and basin_starts_bs from the example above.
> > basin_runs_bf <- matrix(0, nrow = 31, ncol = 6)
> > basin_runs_bf[1, ] <- basin_starts_bs[1:6]
> > for (i in 1:30) {
> >   basin_prev_bf <- basin_runs_bf[i, ]
> >   basin_slope_bf <- 4 * basin_prev_bf^3 - 4 * basin_prev_bf
> >   basin_runs_bf[i + 1, ] <- basin_prev_bf - basin_step_bs * basin_slope_bf
> > }
> > basin_side_bf <- ifelse(
> >   basin_starts_bs[1:6] > 0, "start above 0", "start below 0"
> > )
> > basin_x_bf <- as.vector(basin_runs_bf)
> > basin_side_all_bf <- rep(basin_side_bf, each = 31)
> > basin_paths_bf <- tibble::tibble(x = basin_x_bf, side = basin_side_all_bf)
> > basin_paths_bf$cost <- basin_paths_bf$x^4 - 2 * basin_paths_bf$x^2
> > basin_grid_bf <- seq(-1.6, 1.6, length.out = 321)
> > basin_curve_bf <- tibble::tibble(
> >   x = basin_grid_bf, cost = basin_grid_bf^4 - 2 * basin_grid_bf^2
> > )
> > basin_colours_bf <- c("start above 0" = "#0072B2", "start below 0" = "#D55E00")
> > ggplot2::ggplot(basin_curve_bf, ggplot2::aes(x, cost)) +
> >   ggplot2::geom_line(colour = "grey60") +
> >   ggplot2::geom_point(
> >     data = basin_paths_bf,
> >     ggplot2::aes(colour = side, shape = side), alpha = 0.7
> >   ) +
> >   ggplot2::scale_colour_manual(values = basin_colours_bf) +
> >   ggplot2::labs(x = "x", y = "f(x)", colour = NULL, shape = NULL) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > def basin_cost_bf(x):
> >     return x ** 4 - 2 * x ** 2
> >
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > grid_bf = np.linspace(-1.6, 1.6, 321)
> > ax.plot(grid_bf, basin_cost_bf(grid_bf), color="grey")
> > for start in sorted(basin_starts_bs[:6], reverse=True):
> >     x = [start]
> >     for step in range(30):
> >         x.append(basin_next_bs(x[-1]))
> >     x = np.array(x)
> >     above = start > 0
> >     ax.plot(x, basin_cost_bf(x), linestyle="", alpha=0.7,
> >             color="#0072B2" if above else "#D55E00",
> >             marker="o" if above else "^",
> >             label=("start above 0" if above else "start below 0")
> >             if abs(start) == 0.1 else None)
> > ax.set_xlabel("x")
> > ax.set_ylabel("f(x)")
> > fig.legend(loc="outside lower center", ncol=2)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the double-well function x to the fourth minus 2 x squared for x from -1.6 to 1.6, a grey W-shaped curve with minima of -1 at x of -1 and 1 and a local maximum of 0 at x of 0. Points mark the gradient descent iterates from six starting values, three positive and three negative. Positive starts, drawn as blue circles, slide down the right well to 1. Negative starts, drawn as orange triangles, slide down the left well to -1.](optimization-hard-surfaces_files/figure-html/basin-iterates-r-1.png)](optimization-hard-surfaces_files/figure-html/basin-iterates-r-1.png "Figure 4: Gradient descent with step length 0.05 on the double-well function of Example 2, from six starting points between -1.5 and 1.5. Each run settles at the local minimizer on its own side of the local maximizer at 0.")
> >
> > ## Python
> >
> > [![Plot of the double-well function x to the fourth minus 2 x squared for x from -1.6 to 1.6, a grey W-shaped curve with minima of -1 at x of -1 and 1 and a local maximum of 0 at x of 0. Points mark the gradient descent iterates from six starting values, three positive and three negative. Positive starts, drawn as blue circles, slide down the right well to 1. Negative starts, drawn as orange triangles, slide down the left well to -1.](optimization-hard-surfaces_files/figure-html/basin-iterates-python-1.png)](optimization-hard-surfaces_files/figure-html/basin-iterates-python-1.png "Figure 4: Gradient descent with step length 0.05 on the double-well function of Example 2, from six starting points between -1.5 and 1.5. Each run settles at the local minimizer on its own side of the local maximizer at 0.")
> >
> > Figure 4: [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $0.05$ on the double-well [function](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Example 2](#exm-basin-of-attraction), from six starting points between $-1.5$ and $1.5$. Each run settles at the [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) on its own side of the [local maximizer](optimization-optimality.llms.md#def-local-maximizer) at $0$.

> **NOTE:**
>
> **Proposition 1 (Divergence of gradient descent on the double-well function)** Let $f(x) = x^4 - 2x^2$, and run [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$. If ${{x}^{(0)}}$ satisfies
>
> $${{x}^{(0)}}^2 > 1 + \frac{1}{2s},$$
>
> then $\mathopen{}\left|{{x}^{(t)}}\right|\mathclose{} \to \infty$ as $t \to \infty$.

> **NOTE:**
>
> *Proof*. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $\frac{\partial}{\partial x} f(x) = 4x^3 - 4x$, so one step of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) gives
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
> **Example 3 (Two steps from a start that is too far out)**  
>
> Take the [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s= 0.1$. The right-hand side in [Proposition 1](#prp-double-well-divergence) is then $1 + 1 / 0.2 = 6$, and the start ${{x}^{(0)}} = 2.5$ is past it, because $2.5^2 = 6.25$. [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) moves to
>
> $$\begin{aligned}
> {{x}^{(1)}} &= 2.5 - 0.1 \mathopen{}\left(4 \cdot 2.5^3 - 4 \cdot 2.5\right)\mathclose{} \\
> &= -2.75.
> \end{aligned}
> \tag{6}$$
>
> The next step reaches about $4.47$. Each step lands on the other side of $0$, farther out than before.

> **NOTE:**
>
> **Corollary 1 (Basins of the double-well function are bounded)** Let $f(x) = x^4 - 2x^2$, and run [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) with a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s> 0$. Every start ${{x}^{(0)}}$ in the [basin of attraction](#def-basin-of-attraction) of a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) of $f$ satisfies
>
> $${{x}^{(0)}}^2 \le 1 + \frac{1}{2s}.$$

> **NOTE:**
>
> *Proof*. The [iterates](optimization-newton.llms.md#def-iterate) from a start in the basin [converge](optimization-newton.llms.md#def-vector-sequence-limit) to a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), so they do not [diverge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-diverges-to-infinity) $\infty$. By [Proposition 1](#prp-double-well-divergence), the start therefore does not satisfy ${{x}^{(0)}}^2 > 1 + 1 / (2s)$.

> **NOTE:**
>
> **Example 4 (Divergent starts on the double-well function for three step lengths)** For $f(x) = x^4 - 2x^2$, [Proposition 1](#prp-double-well-divergence) says that [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) [diverges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-diverges-to-infinity) $\infty$ from every start with $\mathopen{}\left|{{x}^{(0)}}\right|\mathclose{}$ above $\sqrt{1 + 1 / (2s)}$. This [bound](https://morrison-lab.github.io/mcs/sets.html#def-bound) is $7.14$ for $s= 0.01$, $3.32$ for $s= 0.05$, and $2.45$ for $s= 0.1$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $4x^3 - 4x$ is unbounded, as is the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $12x^2 - 4$, so the step $s\frac{\partial}{\partial x} f(x)$ grows without bound with $x$, and a far start overshoots. By [Proposition 1](#prp-double-well-divergence), every fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) fails to [converge](optimization-newton.llms.md#def-vector-sequence-limit) from some starts. A larger step length lowers the bound, so more starts are guaranteed to diverge. By [Corollary 1](#cor-double-well-basin-bound), each [basin of attraction](#def-basin-of-attraction) lies within the same [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval), which narrows as $s$ grows. In the earlier [basin example](#exm-basin-of-attraction), $s= 0.05$, and the start $4$ lies above the bound $3.32$, which is why its [iterates](optimization-newton.llms.md#def-iterate) grow. [Figure 5](#fig-double-well-divergence) shows the three bounds.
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
> > ax.axvline(4, linestyle=":", color="black")
> > ax.set_yticks(range(3), [str(s) for s in dwf_step_py])
> > ax.set_xlabel("starting point")
> > ax.set_ylabel("step length")
> > plt.show();
> > ```
> >
> > ## R
> >
> > [![Three horizontal bars on a number line from -8 to 8, one for each step length 0.01, 0.05 and 0.1. Each bar has a blue middle part, where the result gives no guarantee, and vermilion end parts beyond plus and minus the bound, where divergence is guaranteed. The bound is about 7.1 for 0.01, 3.3 for 0.05 and 2.5 for 0.1, so the vermilion parts grow as the step length grows. A vertical dotted line at 4 lies in the vermilion part for 0.05 and 0.1 and in the blue part for 0.01.](optimization-hard-surfaces_files/figure-html/double-well-divergence-fig-r-1.png)](optimization-hard-surfaces_files/figure-html/double-well-divergence-fig-r-1.png "Figure 5: For each step length, the vermilion parts mark the starting points x with \mathopen{}\left|x\right|\mathclose{} > \sqrt{1 + 1 / (2s)}, from which Proposition 1 guarantees divergence; the blue part is the rest, where it gives no guarantee. The dotted line is the start 4 of the earlier basin example.")
> >
> > ## Python
> >
> > [![Three horizontal bars on a number line from -8 to 8, one for each step length 0.01, 0.05 and 0.1. Each bar has a blue middle part, where the result gives no guarantee, and vermilion end parts beyond plus and minus the bound, where divergence is guaranteed. The bound is about 7.1 for 0.01, 3.3 for 0.05 and 2.5 for 0.1, so the vermilion parts grow as the step length grows. A vertical dotted line at 4 lies in the vermilion part for 0.05 and 0.1 and in the blue part for 0.01.](optimization-hard-surfaces_files/figure-html/double-well-divergence-fig-python-1.png)](optimization-hard-surfaces_files/figure-html/double-well-divergence-fig-python-1.png "Figure 5: For each step length, the vermilion parts mark the starting points x with \mathopen{}\left|x\right|\mathclose{} > \sqrt{1 + 1 / (2s)}, from which Proposition 1 guarantees divergence; the blue part is the rest, where it gives no guarantee. The dotted line is the start 4 of the earlier basin example.")
> >
> > Figure 5: For each [step length](optimization-gradient-descent.llms.md#def-gradient-descent), the vermilion parts mark the starting points $x$ with $\mathopen{}\left|x\right|\mathclose{} > \sqrt{1 + 1 / (2s)}$, from which [Proposition 1](#prp-double-well-divergence) guarantees divergence; the blue part is the rest, where it gives no guarantee. The dotted line is the start $4$ of the earlier [basin example](#exm-basin-of-attraction).

> **NOTE:**
>
> **Exercise 4 (Mark every zero-gradient point on a surface)** Let
>
> $${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = {\mathopen{}\left(x_1^2 - 1\right)\mathclose{}}^{2} + {\mathopen{}\left(x_2^2 - 1\right)\mathclose{}}^{2}.
> \tag{7}$$
>
> Find every [stationary point](optimization-optimality.llms.md#def-stationary-point) of $f$.
>
> > **NOTE:**
> >
> > Adapted in structure from the optimization-challenges question in Logan Sizemore’s Spring 2025 course.

> **NOTE:**
>
> *Solution 4*. Each term of $f$ involves one coordinate, so for $i= 1, 2$
>
> $$\begin{aligned}
> \frac{\partial}{\partial x_{i}} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}
> &= \frac{\partial}{\partial x_{i}} {\mathopen{}\left(x_{i}^2 - 1\right)\mathclose{}}^{2}
> && \text{(the other term does not involve } x_{i} \text{)}
> \\
> &= 4 x_{i} {\mathopen{}\left(x_{i}^2 - 1\right)\mathclose{}}.
> && \text{(chain rule)}
> \end{aligned}
> \tag{8}$$
>
> This [partial derivative](vector-calculus-gradients.llms.md#def-partial-derivative) is $0$ exactly when $x_{i} \in \mathopen{}\left\{-1, 0, 1\right\}\mathclose{}$. The two partial derivatives are the entries of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative), so $\nabla f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ exactly when both are $0$, so there are $3 \times 3 = 9$ [stationary points](optimization-optimality.llms.md#def-stationary-point), one for each choice of $x_1$ and $x_2$ from those three values. [Figure 6](#fig-surface-stationary-points) marks them.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > ssp_axis_sp <- seq(-2, 2, length.out = 201)
> > ssp_grid_sp <- tidyr::expand_grid(x1 = ssp_axis_sp, x2 = ssp_axis_sp)
> > ssp_grid_sp <- dplyr::mutate(ssp_grid_sp, f = (x1^2 - 1)^2 + (x2^2 - 1)^2)
> > ssp_roots_sp <- c(-1, 0, 1)
> > ssp_points_sp <- tidyr::expand_grid(x1 = ssp_roots_sp, x2 = ssp_roots_sp)
> > ssp_levels_sp <- c(0.25, 1, 1.5, 4)
> > ssp_aes_sp <- ggplot2::aes(x1, x2)
> > ssp_z_sp <- ggplot2::aes(
> >   z = f,
> >   colour = factor(ggplot2::after_stat(level))
> > )
> > ggplot2::ggplot(ssp_grid_sp, ssp_aes_sp) +
> >   ggplot2::geom_contour(ssp_z_sp, breaks = ssp_levels_sp) +
> >   ggplot2::geom_point(data = ssp_points_sp, colour = "#D55E00", size = 2.5) +
> >   ggplot2::scale_colour_viridis_d(name = "f(x)", end = 0.85) +
> >   ggplot2::coord_fixed(expand = FALSE) +
> >   ggplot2::labs(x = "first coordinate, x1", y = "second coordinate, x2") +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > ssp_axis_sp = np.linspace(-2, 2, 201)
> > ssp_x1_sp, ssp_x2_sp = np.meshgrid(ssp_axis_sp, ssp_axis_sp)
> > ssp_f_sp = (ssp_x1_sp**2 - 1) ** 2 + (ssp_x2_sp**2 - 1) ** 2
> > ssp_p1_sp, ssp_p2_sp = np.meshgrid([-1, 0, 1], [-1, 0, 1])
> > fig, ax = plt.subplots(figsize=(5, 5), layout="constrained")
> > lines = ax.contour(ssp_x1_sp, ssp_x2_sp, ssp_f_sp, levels=[0.25, 1, 1.5, 4],
> >                    cmap="viridis", vmax=5)
> > ax.clabel(lines, fmt="%g")
> > ssp_flat1_sp = ssp_p1_sp.ravel()
> > ssp_flat2_sp = ssp_p2_sp.ravel()
> > ax.plot(ssp_flat1_sp, ssp_flat2_sp, "o", color="#D55E00")
> > ax.set_aspect("equal")
> > ax.set_xlabel("first coordinate, x1")
> > ax.set_ylabel("second coordinate, x2")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Contour plot of the function over the two coordinates, each from -2 to 2, with contour lines at heights 0.25, 1, 1.5 and 4. Nine vermilion dots form a three by three grid at -1, 0 and 1 in each coordinate. The lines at height 0.25 are four small loops, one around each corner dot. The line at height 1 passes through the four dots at the middles of the grid's edges. The line at height 1.5 has an outer loop around all nine dots and a small inner loop around the center dot. The line at height 4 is one closed curve around all nine dots.](optimization-hard-surfaces_files/figure-html/surface-stationary-points-r-3.png)](optimization-hard-surfaces_files/figure-html/surface-stationary-points-r-3.png "Figure 6: Level curves of the function in Equation 7 at the heights 0.25, 1, 1.5, and 4. The heights are chosen so that each kind of level curve appears: the marked points are at the heights 0, 1, and 2, so the figure shows one level at 1, one between each two neighboring heights, and one above all three. Dots mark its nine stationary points. ")
> >
> > ## Python
> >
> > [![Contour plot of the function over the two coordinates, each from -2 to 2, with contour lines at heights 0.25, 1, 1.5 and 4. Nine vermilion dots form a three by three grid at -1, 0 and 1 in each coordinate. The lines at height 0.25 are four small loops, one around each corner dot. The line at height 1 passes through the four dots at the middles of the grid's edges. The line at height 1.5 has an outer loop around all nine dots and a small inner loop around the center dot. The line at height 4 is one closed curve around all nine dots.](optimization-hard-surfaces_files/figure-html/surface-stationary-points-python-1.png)](optimization-hard-surfaces_files/figure-html/surface-stationary-points-python-1.png "Figure 6: Level curves of the function in Equation 7 at the heights 0.25, 1, 1.5, and 4. The heights are chosen so that each kind of level curve appears: the marked points are at the heights 0, 1, and 2, so the figure shows one level at 1, one between each two neighboring heights, and one above all three. Dots mark its nine stationary points. ")
> >
> > Figure 6: [Level curves](vector-calculus-gradients.llms.md#def-level-curve) of the [function](https://morrison-lab.github.io/mcs/functions.html#def-function) in [Equation 7](#eq-four-wells) at the heights $0.25$, $1$, $1.5$, and $4$. The heights are chosen so that each kind of level curve appears: the marked [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) are at the heights $0$, $1$, and $2$, so the figure shows one level at $1$, one between each two neighboring heights, and one above all three. Dots mark its nine [stationary points](optimization-optimality.llms.md#def-stationary-point).

> **NOTE:**
>
> **Exercise 5 (Classify every zero-gradient point on a surface)** Classify each [stationary point](optimization-optimality.llms.md#def-stationary-point) in [Solution 4](#sol-surface-stationary-points) as a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), a [local maximizer](optimization-optimality.llms.md#def-local-maximizer), or a [saddle point](optimization-optimality.llms.md#def-saddle-point).

> **NOTE:**
>
> *Solution 5*. Differentiating [Equation 8](#eq-surface-partials) again gives the [second partial derivatives](vector-calculus-hessian.llms.md#def-second-partial-derivative):
>
> $$\begin{aligned}
> \frac{\partial}{\partial x_{i}} \mathopen{}\left(\frac{\partial}{\partial x_{i}} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}\right)\mathclose{}
> &= \frac{\partial}{\partial x_{i}} \mathopen{}\left(4 x_{i}^3 - 4 x_{i}\right)\mathclose{}
> && \text{(expand }\href{#eq-surface-partials}{\text{Equation~8}}\text{)}
> \\
> &= 12 x_{i}^2 - 4.
> && \text{(power rule)}
> \end{aligned}
> \tag{9}$$
>
> The mixed second partial derivatives are $0$, because $\frac{\partial}{\partial x_1} {f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$ does not involve $x_2$. So the [Hessian matrix](vector-calculus-hessian.llms.md#def-hessian) is diagonal, with entry $8$ where $x_{i}$ is $-1$ or $1$ and entry $-4$ where $x_{i}$ is $0$.
>
> - **Neither** $x_1$ nor $x_2$ is $0$ (four cases). The Hessian matrix is $8 \mathbb{I}$, which is [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), so by [Theorem 5 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#thm-second-order-condition) each is a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer). Here ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = 0$.
> - **Both** $x_1$ and $x_2$ are $0$ (one case). The Hessian matrix is $-4 \mathbb{I}$, so [Theorem 5 in Optimality Conditions in Several Variables](optimization-optimality.llms.md#thm-second-order-condition) applies to $-f$, and the origin is a [local maximizer](optimization-optimality.llms.md#def-local-maximizer) of $f$. Here ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = 2$.
> - **Exactly one of** $x_1$ and $x_2$ is $0$ (four cases). Moving that one a little way makes $f$ smaller than $1$, since ${\mathopen{}\left(x_{i}^2 - 1\right)\mathclose{}}^{2} < 1$ for $x_{i} \ne 0$ with $\mathopen{}\left|x_{i}\right|\mathclose{} < 1$. Moving the other a little way makes $f$ larger than $1$, since ${\mathopen{}\left(x_{i}^2 - 1\right)\mathclose{}}^{2} > 0$ for $x_{i}$ near $-1$ or $1$ but at neither. So each is a [saddle point](optimization-optimality.llms.md#def-saddle-point). Here ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = 1$.
>
> [Figure 7](#fig-surface-level-sets-3d) shows the nine [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) on the surface.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > sls_axis_sf <- seq(-2, 2, length.out = 101)
> > sls_grid_sf <- tidyr::expand_grid(x1 = sls_axis_sf, x2 = sls_axis_sf)
> > sls_value_sf <- (sls_grid_sf$x1^2 - 1)^2 + (sls_grid_sf$x2^2 - 1)^2
> > sls_z_sf <- matrix(sls_value_sf, nrow = 101)
> > sls_type_sf <- c("local minimizer", "saddle point", "local maximizer")
> > sls_color_sf <- c("#0072B2", "#D55E00", "#000000")
> > sls_symbol_sf <- c("circle", "diamond", "cross")
> > sls_roots_sf <- c(-1, 0, 1)
> > sls_pts_sf <- tidyr::expand_grid(x1 = sls_roots_sf, x2 = sls_roots_sf)
> > # The number of coordinates equal to 0 decides the type.
> > sls_kind_sf <- 1 + (sls_pts_sf$x1 == 0) + (sls_pts_sf$x2 == 0)
> > sls_pts_sf$type <- sls_type_sf[sls_kind_sf]
> > sls_pts_sf$color <- sls_color_sf[sls_kind_sf]
> > sls_pts_sf$symbol <- sls_symbol_sf[sls_kind_sf]
> > # Lift the markers slightly so that the surface does not hide them.
> > sls_pts_sf$z <- (sls_pts_sf$x1^2 - 1)^2 + (sls_pts_sf$x2^2 - 1)^2 + 0.15
> > sls_marker_sf <- list(color = ~color, size = 5, symbol = ~symbol)
> > sls_stops_sf <- c(0, 1)
> > sls_cols_sf <- c("#E5E5E5", "#808080")
> > sls_scale_sf <- list(sls_stops_sf, sls_cols_sf)
> > sls_eye_sf <- list(x = 1.6, y = -1.6, z = 1.8)
> > sls_camera_sf <- list(eye = sls_eye_sf)
> > sls_x_title_sf <- list(text = "first coordinate, x1")
> > sls_y_title_sf <- list(text = "second coordinate, x2")
> > sls_z_title_sf <- list(text = "function value, f(x)")
> > sls_xaxis_sf <- list(title = sls_x_title_sf)
> > sls_yaxis_sf <- list(title = sls_y_title_sf)
> > sls_zaxis_sf <- list(title = sls_z_title_sf)
> > sls_scene_sf <- list(
> >   aspectmode = "cube",
> >   xaxis = sls_xaxis_sf,
> >   yaxis = sls_yaxis_sf,
> >   zaxis = sls_zaxis_sf,
> >   camera = sls_camera_sf
> > )
> > plotly::plot_ly() |>
> >   plotly::add_surface(
> >     x = sls_axis_sf,
> >     y = sls_axis_sf,
> >     z = sls_z_sf,
> >     colorscale = sls_scale_sf,
> >     showscale = FALSE,
> >     opacity = 0.7
> >   ) |>
> >   plotly::add_markers(
> >     data = sls_pts_sf,
> >     x = ~x1,
> >     y = ~x2,
> >     z = ~z,
> >     text = ~type,
> >     hoverinfo = "text",
> >     showlegend = FALSE,
> >     marker = sls_marker_sf
> >   ) |>
> >   plotly::layout(scene = sls_scene_sf)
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
> >     "Surface plot of the function over the two coordinates, each from -2 to 2. "
> >     "The surface has four wells and rises steeply toward the edges. "
> >     "Blue circles mark the four local minimizers, at the bottoms of the wells "
> >     "at height 0. Orange diamonds mark the four saddle points, at height 1, "
> >     "on the ridges between neighboring wells. A black cross marks the local "
> >     "maximizer, at height 2 above the origin."
> > )
> >
> >
> > def sls_f_3d(x1, x2):
> >     return (x1**2 - 1) ** 2 + (x2**2 - 1) ** 2
> >
> >
> > sls_axis_3d = np.linspace(-2, 2, 101)
> > sls_x1_3d, sls_x2_3d = np.meshgrid(sls_axis_3d, sls_axis_3d)
> > sls_points_3d = {
> >     "local minimizer": ("#0072B2", "circle", [(-1, -1), (-1, 1), (1, -1), (1, 1)]),
> >     "saddle point": ("#D55E00", "diamond", [(0, -1), (0, 1), (-1, 0), (1, 0)]),
> >     "local maximizer": ("#000000", "cross", [(0, 0)]),
> > }
> > sls_value_3d = sls_f_3d(sls_x1_3d, sls_x2_3d)
> > sls_surface_3d = go.Surface(
> >     x=sls_axis_3d, y=sls_axis_3d, z=sls_value_3d,
> >     colorscale=[[0, "#E5E5E5"], [1, "#808080"]],
> >     showscale=False, opacity=0.6, showlegend=False)
> > fig = go.Figure(sls_surface_3d)
> > for name, (color, symbol, pts) in sls_points_3d.items():
> >     p1, p2 = np.array(pts).T
> >     # Lift the markers slightly so that the surface does not hide them.
> >     sls_lifted_3d = sls_f_3d(p1, p2) + 0.15
> >     sls_marker_3d = {"color": color, "size": 4, "symbol": symbol}
> >     sls_trace_3d = go.Scatter3d(
> >         x=p1, y=p2, z=sls_lifted_3d, mode="markers",
> >         marker=sls_marker_3d, name=name)
> >     fig.add_trace(sls_trace_3d);
> > sls_scene_3d = {
> >     "aspectmode": "cube",
> >     "xaxis_title": "first coordinate, x1",
> >     "yaxis_title": "second coordinate, x2",
> >     "zaxis_title": "function value, f(x)",
> >     "camera": {"eye": {"x": 1.6, "y": -1.6, "z": 1.8}},
> > }
> > fig.update_layout(scene=sls_scene_3d, legend={"orientation": "h"});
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
> > Figure 7: The [graph](https://morrison-lab.github.io/mcs/functions.html#def-graph) of the [function](https://morrison-lab.github.io/mcs/functions.html#def-function) in [Equation 7](#eq-four-wells), with its [stationary points](optimization-optimality.llms.md#def-stationary-point) marked by type: [circles](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-circle) for the four [local minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer), diamonds for the four [saddle points](optimization-optimality.llms.md#def-saddle-point), and a cross for the [local maximizer](optimization-optimality.llms.md#def-local-maximizer).

> **NOTE:**
>
> **Exercise 6 (Find the starting points that lead to no minimizer)** [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) runs on the function in [Equation 7](#eq-four-wells) with a fixed [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s$.
>
> From which starting [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) can the [iterates](optimization-newton.llms.md#def-iterate) [converge](optimization-newton.llms.md#def-vector-sequence-limit) to a point that is not a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer)?

> **NOTE:**
>
> *Solution 6*. The [iterates](optimization-newton.llms.md#def-iterate) can [converge](optimization-newton.llms.md#def-vector-sequence-limit) to such a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) only from a start for which $x_1$ or $x_2$ is $0$ at some step.
>
> By [Equation 8](#eq-surface-partials), one step of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) changes $x_1$ and $x_2$ separately:
>
> $$\begin{aligned}
> {{x_{i}}^{(t+ 1)}}
> &= {{x_{i}}^{(t)}} - 4 s{{x_{i}}^{(t)}} {\mathopen{}\left({\mathopen{}\left({{x_{i}}^{(t)}}\right)\mathclose{}}^{2} - 1\right)\mathclose{}}
> && \text{(}\href{#eq-surface-partials}{\text{Equation~8}}\text{)}
> \\
> &= {{x_{i}}^{(t)}} \mathopen{}\left(1 + 4 s{\mathopen{}\left(1 - {\mathopen{}\left({{x_{i}}^{(t)}}\right)\mathclose{}}^{2}\right)\mathclose{}}\right)\mathclose{}.
> && \text{(factor out } {{x_{i}}^{(t)}} \text{)}
> \end{aligned}
> \tag{10}$$
>
> - If ${{x_{i}}^{(t)}} = 0$, then ${{x_{i}}^{(t+ 1)}} = 0$.
> - If ${{x_{i}}^{(t)}} \ne 0$ and $\mathopen{}\left|{{x_{i}}^{(t)}}\right|\mathclose{} < 1$, then $\mathopen{}\left|{{x_{i}}^{(t+ 1)}}\right|\mathclose{} > \mathopen{}\left|{{x_{i}}^{(t)}}\right|\mathclose{}$: the step moves $x_{i}$ away from $0$. So ${{x_{i}}^{(t)}}$ cannot [converge](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) to $0$ unless it is exactly $0$ at some step.
>
> Every [stationary point](optimization-optimality.llms.md#def-stationary-point) that is not a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer) has $x_1 = 0$ or $x_2 = 0$. So the iterates converge to one of them only if $x_1$ or $x_2$ is exactly $0$ at some step. A start on an axis does this: from ${(0, 0.5)}^{\top}$, $x_1$ stays $0$, and with a short enough step the iterates converge to the [saddle point](optimization-optimality.llms.md#def-saddle-point) ${(0, 1)}^{\top}$. From the origin they never move.
>
> A start away from the axes gets there only if a step lands exactly on $0$. By [Equation 10](#eq-surface-step), that needs ${\mathopen{}\left({{x_{i}}^{(t)}}\right)\mathclose{}}^{2} = 1 + 1 / (4 s)$ at some step. From every other start, gradient descent does not converge to a saddle point, though it can be slow near one, where the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) is small.

> **NOTE:**
>
> **Exercise 7 (Count the pieces of each level set)** Let $f$ be the function in [Equation 7](#eq-four-wells).
>
> Sketch the [level set](vector-calculus-gradients.llms.md#def-level-set) ${{{f}^{-1}\mathopen{}\left(\mathopen{}\left\{c\right\}\mathclose{}\right)\mathclose{}}}$ for
>
> - a small positive value of $c$,
> - $c= 1$,
> - a value of $c$ between $1$ and $2$, and
> - a value of $c$ above $2$.
>
> How many separate pieces does each one have?
>
> > **NOTE:**
> >
> > Adapted in structure from the optimization-challenges question in Logan Sizemore’s Spring 2025 course.

> **NOTE:**
>
> *Solution 7*. [Figure 6](#fig-surface-stationary-points) draws one [level set](vector-calculus-gradients.llms.md#def-level-set) of each kind.
>
> - **Small positive** $c$: four pieces. Each is a small loop around one of the four [local minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer).
> - $c= 1$: one piece. The four loops have grown until neighboring ones touch, and they touch at the four [saddle points](optimization-optimality.llms.md#def-saddle-point), where ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = 1$.
> - $c$ between $1$ and $2$: two pieces. The loops have merged into one outer curve around all nine [stationary points](optimization-optimality.llms.md#def-stationary-point), and a small inner loop surrounds the [local maximizer](optimization-optimality.llms.md#def-local-maximizer) at the origin, where ${f\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = 2$.
> - $c> 2$: one piece. Only the outer curve is left.
>
> The number of pieces changes only at the heights of stationary points. For a small $c$, each piece surrounds one local minimizer, so the number of pieces is the number of local minimizers.

# 3 Slowing down on a plateau

> **NOTE:**
>
> **Definition 3 (Plateau)** Let $f : \mathbb{R}^p \to \mathbb{R}$ be a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) with a [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) at every point of a region, and let $\epsilon > 0$ be a tolerance. The region is a **plateau** of $f$ if the [Euclidean norm](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-norm) of the gradient satisfies
>
> $$0 < \mathopen{}\left\lVert\frac{\partial}{\partial \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right\rVert\mathclose{} < \epsilon$$
>
> at every point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ of the region. The function is then nearly flat on the region, and the region contains no [stationary point](optimization-optimality.llms.md#def-stationary-point).

> **NOTE:**
>
> **Example 5 (A cost with no stationary point)**  
>
> Let $f(x) = \log\mathopen{}\left(1 + \text{e}^{-x}\right)\mathclose{}$. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $\frac{\partial}{\partial x} f(x) = -1 / (1 + \text{e}^{x})$, which is negative for every $x$, so $f$ has no [stationary point](optimization-optimality.llms.md#def-stationary-point) at all.
>
> At $x = 0$ the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) has size $0.5$. At $x = 10$ it has size $4.54\times 10^{-5}$, which is small but not zero. A step of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) subtracts the gradient times the [step length](optimization-gradient-descent.llms.md#def-gradient-descent). The gradient is negative, so the [iterates](optimization-newton.llms.md#def-iterate) keep moving to the right, more and more slowly. With tolerance $\epsilon = 10^{-4}$, the region $x \ge 10$ is a plateau ([Definition 3](#def-plateau)). A run that enters this plateau has not converged; the run has only slowed down.

[Figure 8](#fig-plateau) shows how the size of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) falls.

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
> ax.plot(plateau_marks_pf, 1 / (1 + np.exp(plateau_marks_pf)),
>         color="#D55E00", marker="^", markersize=8, linestyle="")
> ax.set_yscale("log")
> ax.set_xlabel("x")
> ax.set_ylabel("Size of the gradient (log scale)")
> plt.show()
> ```
>
> ## R
>
> [![Plot of the size of the gradient of the function log of 1 plus e to the minus x, against x from -5 to 15, on a logarithmic vertical axis. A solid blue curve falls from about 0.99 at x of -5 to about 0.0000003 at x of 15. It is always positive and never reaches 0. Two vermilion triangles mark x of 0, where the size is 0.5, and x of 10, where it is about 0.00005.](optimization-hard-surfaces_files/figure-html/plateau-size-r-1.png)](optimization-hard-surfaces_files/figure-html/plateau-size-r-1.png "Figure 8: The size of the gradient of the function in Example 5, with x = 0 and x = 10 marked. The size shrinks toward 0 as x grows but is never 0, which is why descent slows down on a plateau without stopping at a stationary point.")
>
> ## Python
>
> [![Plot of the size of the gradient of the function log of 1 plus e to the minus x, against x from -5 to 15, on a logarithmic vertical axis. A solid blue curve falls from about 0.99 at x of -5 to about 0.0000003 at x of 15. It is always positive and never reaches 0. Two vermilion triangles mark x of 0, where the size is 0.5, and x of 10, where it is about 0.00005.](optimization-hard-surfaces_files/figure-html/plateau-size-python-1.png)](optimization-hard-surfaces_files/figure-html/plateau-size-python-1.png "Figure 8: The size of the gradient of the function in Example 5, with x = 0 and x = 10 marked. The size shrinks toward 0 as x grows but is never 0, which is why descent slows down on a plateau without stopping at a stationary point.")
>
> Figure 8: The size of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of the [function](https://morrison-lab.github.io/mcs/functions.html#def-function) in [Example 5](#exm-plateau), with $x = 0$ and $x = 10$ marked. The size shrinks toward $0$ as $x$ grows but is never $0$, which is why descent slows down on a [plateau](#def-plateau) without stopping at a [stationary point](optimization-optimality.llms.md#def-stationary-point).

# 4 Overshooting at a cliff

> **NOTE:**
>
> **Exercise 8 (One step where the function is steep)** Let ${f\mathopen{}\left(x\right)\mathclose{}} = \text{e}^{-10 x} + x^2$. One step of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) starts from ${{x}^{(0)}} = -0.5$, with [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $s= 0.01$.
>
> Is ${f\mathopen{}\left({{x}^{(1)}}\right)\mathclose{}}$ smaller than ${f\mathopen{}\left({{x}^{(0)}}\right)\mathclose{}}$?

> **NOTE:**
>
> *Solution 8*. No: the step makes $f$ larger. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is
>
> $$\frac{\partial}{\partial x} {f\mathopen{}\left(x\right)\mathclose{}} = -10 \text{e}^{-10 x} + 2x,
> \tag{11}$$
>
> which is $-1485.1$ at $x= -0.5$. So the step lands at
>
> $$\begin{aligned}
> {{x}^{(1)}}
> &= {{x}^{(0)}} - s\left.{\frac{\partial}{\partial x} {f\mathopen{}\left(x\right)\mathclose{}}}\right|_{x= {{x}^{(0)}}}
> && \text{(}\href{optimization-gradient-descent.html#def-gradient-descent}{\text{Definition~1 in Gradient Descent}}\text{)}
> \\
> &\approx -0.5 - 0.01 \times \mathopen{}\left(-1485.1\right)\mathclose{}
> && \text{(}\href{#eq-cliff-derivative}{\text{Equation~11}}\text{)}
> \\
> &\approx 14.35.
> && \text{(arithmetic)}
> \end{aligned}
> \tag{12}$$
>
> The value of $f$ rises from ${f\mathopen{}\left({{x}^{(0)}}\right)\mathclose{}} \approx 148.7$ to ${f\mathopen{}\left({{x}^{(1)}}\right)\mathclose{}} \approx 206$ ([Figure 9](#fig-cliff-step)). The [step length](optimization-gradient-descent.llms.md#def-gradient-descent) is small, but the derivative is so large that the step passes the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) and climbs the other side.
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
> > ax.annotate("", xy=(cliff_next_cs, cliff_f_cs(cliff_next_cs)),
> >             xytext=(cliff_start_cs, cliff_f_cs(cliff_start_cs)),
> >             arrowprops=dict(arrowstyle="->", linestyle="--"))
> > ax.plot(cliff_start_cs, cliff_f_cs(cliff_start_cs), "o", color="#0072B2",
> >         markersize=8, label="start")
> > ax.plot(cliff_next_cs, cliff_f_cs(cliff_next_cs), "^", color="#D55E00",
> >         markersize=8, label="next iterate")
> > ax.set_xlabel("input, x")
> > ax.set_ylabel("function value, f(x)")
> > fig.legend(loc="outside lower center", ncol=2)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the function e to the minus 10 x plus x squared, for x from -0.52 to 15. The curve falls almost straight down from above 150 at the left edge to near 0, then rises slowly as a parabola to 225 at x of 15. A blue circle marks the start at x of -0.5, at height about 149. A dashed arrow runs from it to a vermilion triangle, the next iterate, at x of about 14.4 and height about 206.](optimization-hard-surfaces_files/figure-html/cliff-step-r-1.png)](optimization-hard-surfaces_files/figure-html/cliff-step-r-1.png "Figure 9: The function of Exercise 8, with the starting point and the first iterate of gradient descent. The step (dashed arrow) starts on the steep part at the left and lands higher than it began.")
> >
> > ## Python
> >
> > [![Plot of the function e to the minus 10 x plus x squared, for x from -0.52 to 15. The curve falls almost straight down from above 150 at the left edge to near 0, then rises slowly as a parabola to 225 at x of 15. A blue circle marks the start at x of -0.5, at height about 149. A dashed arrow runs from it to a vermilion triangle, the next iterate, at x of about 14.4 and height about 206.](optimization-hard-surfaces_files/figure-html/cliff-step-python-1.png)](optimization-hard-surfaces_files/figure-html/cliff-step-python-1.png "Figure 9: The function of Exercise 8, with the starting point and the first iterate of gradient descent. The step (dashed arrow) starts on the steep part at the left and lands higher than it began.")
> >
> > Figure 9: The [function](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Exercise 8](#exr-cliff-step), with the starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) and the first [iterate](optimization-newton.llms.md#def-iterate) of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent). The step (dashed arrow) starts on the steep part at the left and lands higher than it began.

> **NOTE:**
>
> **Definition 4 (Cliff, wall)** Let $f: \mathbb{R}^{p} \to \mathbb{R}$ have first [partial derivatives](vector-calculus-gradients.llms.md#def-partial-derivative). A **cliff** (also called a **wall**) of $f$ is a region of $\mathbb{R}^{p}$ where the [Euclidean norm](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-norm) of the [gradient](vector-calculus-gradients.llms.md#def-vector-derivative) of $f$ is much larger than in the region around it [\[3, Sec. 8.2.4\]](#ref-goodfellow2016deep), [\[4, Sec. 2.3\]](#ref-pascanu2013difficulty), [\[5\]](#ref-wiktionary_cliff), [\[6\]](#ref-wiktionary_wall).

> **NOTE:**
>
> **Example 6 (The cliff of** $\text{e}^{-10 x} + x^2$) For the function ${f\mathopen{}\left(x\right)\mathclose{}} = \text{e}^{-10 x} + x^2$ of [Exercise 8](#exr-cliff-step), the region $x< -0.2$ is a [cliff](#def-cliff). Both terms of the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) in [Equation 11](#eq-cliff-derivative) are negative there, and both grow in size as $x$ falls, so the derivative has size more than $74.3$ at every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the region. On the [interval](https://morrison-lab.github.io/mcs/sets.html#def-closed-interval) $\mathopen{}\left[0, 5\right]\mathclose{}$ to its right, the size of the derivative is at most $10$. [Figure 10](#fig-cliff) shades the region.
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
> > ax.plot(cliff_x_cf, cliff_size_cf, color="black")
> > ax.set_xlabel("input, x")
> > ax.set_ylabel("size of the derivative")
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the size of the derivative against x, for x from -0.5 to 5. The curve starts near 1500 at x of -0.5, falls steeply to about 70 at x of -0.2, and stays at or below 10 from x of 0 to x of 5, which looks flat on this scale. The part of the plot left of -0.2 is shaded.](optimization-hard-surfaces_files/figure-html/cliff-size-r-1.png)](optimization-hard-surfaces_files/figure-html/cliff-size-r-1.png "Figure 10: The size of the derivative in Equation 11. The shaded region is the cliff.")
> >
> > ## Python
> >
> > [![Plot of the size of the derivative against x, for x from -0.5 to 5. The curve starts near 1500 at x of -0.5, falls steeply to about 70 at x of -0.2, and stays at or below 10 from x of 0 to x of 5, which looks flat on this scale. The part of the plot left of -0.2 is shaded.](optimization-hard-surfaces_files/figure-html/cliff-size-python-1.png)](optimization-hard-surfaces_files/figure-html/cliff-size-python-1.png "Figure 10: The size of the derivative in Equation 11. The shaded region is the cliff.")
> >
> > Figure 10: The size of the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) in [Equation 11](#eq-cliff-derivative). The shaded region is the [cliff](#def-cliff).

# 5 Starting on the wrong side of a mountain

> **NOTE:**
>
> **Exercise 9 (Starting on the wrong side)** Let
>
> $${f\mathopen{}\left(x\right)\mathclose{}} = \frac{3}{1 + x^2} + \frac{1}{1 + \text{e}^{x}}.
> \tag{13}$$
>
> As $x\to \infty$, ${f\mathopen{}\left(x\right)\mathclose{}}$ falls toward $0$, and as $x\to -\infty$, ${f\mathopen{}\left(x\right)\mathclose{}}$ falls toward $1$.
>
> Can [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) from ${{x}^{(0)}} = -1$ reach a value of $f$ below $1$? Find the sign of the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $f$ on $x\le -1$ first.

> **NOTE:**
>
> *Solution 9*. No, whatever the [step lengths](optimization-gradient-descent.llms.md#def-gradient-descent) are.
>
> Let $x\le -1$, so that $\mathopen{}\left|x\right|\mathclose{} \ge 1$ and $x= -\mathopen{}\left|x\right|\mathclose{}$. Then
>
> $$\begin{aligned}
> \frac{\partial}{\partial x} {f\mathopen{}\left(x\right)\mathclose{}}
> &= -\frac{6x}{\mathopen{}\left(1 + x^2\right)\mathclose{}^2} - \frac{\text{e}^{x}}{\mathopen{}\left(1 + \text{e}^{x}\right)\mathclose{}^2}
> && \text{(differentiate }\href{#eq-mountain-function}{\text{Equation~13}}\text{)}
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
> \tag{14}$$
>
> [Gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) subtracts a positive multiple of the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative), so a step from any $x\le -1$ moves left. By [induction](https://morrison-lab.github.io/mcs/proof-writing.html#def-proof-by-induction), every [iterate](optimization-newton.llms.md#def-iterate) is at most $-1$.
>
> By [Equation 14](#eq-mountain-slope), $f$ is increasing on $x\le -1$, and ${f\mathopen{}\left(x\right)\mathclose{}} \to 1$ as $x\to -\infty$, so ${f\mathopen{}\left(x\right)\mathclose{}} > 1$ at every $x\le -1$. No iterate reaches a value below $1$.
>
> [Figure 11](#fig-mountain-side) shows the first 30 steps with step length $s= 0.5$. After 1000 steps the iterate is $-10.3$, where $f$ is about $1.028$.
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
> > for step in range(30):
> >     mtn_x_mf.append(mtn_x_mf[-1] - 0.5 * mtn_slope_mf(mtn_x_mf[-1]))
> > mtn_x_mf = np.array(mtn_x_mf)
> > mtn_grid_mf = np.linspace(-8, 8, 801)
> > fig, ax = plt.subplots(figsize=(5, 4), layout="constrained")
> > ax.plot(mtn_grid_mf, mtn_f_mf(mtn_grid_mf), color="grey")
> > ax.axhline(1, color="black", linestyle="--")
> > ax.plot(mtn_x_mf[1:], mtn_f_mf(mtn_x_mf[1:]), "^", color="#D55E00",
> >         label="later iterates")
> > ax.plot(mtn_x_mf[0], mtn_f_mf(mtn_x_mf[0]), "o", color="#0072B2",
> >         label="start")
> > ax.set_xlabel("input, x")
> > ax.set_ylabel("function value, f(x)")
> > fig.legend(loc="outside lower center", ncol=2)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the function 3 over 1 plus x squared, plus 1 over 1 plus e to the x, for x from -8 to 8. The curve has one peak, of height about 3.5, just left of 0. It falls toward 0 on the right and toward a dashed horizontal line at height 1 on the left. A blue circle marks the start at x of -1, on the left side of the peak. Vermilion triangles mark the 30 iterates after it, which move left and get closer together, and stay above the dashed line.](optimization-hard-surfaces_files/figure-html/mountain-side-r-1.png)](optimization-hard-surfaces_files/figure-html/mountain-side-r-1.png "Figure 11: The function of Equation 13, with the starting point and the first 30 later iterates of gradient descent from -1 with step length 0.5. The dashed line is at height 1.")
> >
> > ## Python
> >
> > [![Plot of the function 3 over 1 plus x squared, plus 1 over 1 plus e to the x, for x from -8 to 8. The curve has one peak, of height about 3.5, just left of 0. It falls toward 0 on the right and toward a dashed horizontal line at height 1 on the left. A blue circle marks the start at x of -1, on the left side of the peak. Vermilion triangles mark the 30 iterates after it, which move left and get closer together, and stay above the dashed line.](optimization-hard-surfaces_files/figure-html/mountain-side-python-1.png)](optimization-hard-surfaces_files/figure-html/mountain-side-python-1.png "Figure 11: The function of Equation 13, with the starting point and the first 30 later iterates of gradient descent from -1 with step length 0.5. The dashed line is at height 1.")
> >
> > Figure 11: The [function](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Equation 13](#eq-mountain-function), with the starting [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) and the first 30 later [iterates](optimization-newton.llms.md#def-iterate) of [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) from $-1$ with [step length](optimization-gradient-descent.llms.md#def-gradient-descent) $0.5$. The dashed line is at height $1$.

> **NOTE:**
>
> **Definition 5 (Mountain)** Let $f: \mathbb{R}^{p} \to \mathbb{R}$ be a [function](https://morrison-lab.github.io/mcs/functions.html#def-function). A **mountain** of $f$ is a region of $\mathbb{R}^{p}$ where the values of $f$ are much larger than in the regions around it [\[3, Sec. 8.2.7\]](#ref-goodfellow2016deep), [\[7\]](#ref-wiktionary_mountain).

> **NOTE:**
>
> **Example 7 (A mountain between two low regions)** For the function $f$ of [Equation 13](#eq-mountain-function), the [interval](https://morrison-lab.github.io/mcs/sets.html#def-closed-interval) $\mathopen{}\left[-1, 1\right]\mathclose{}$ is a [mountain](#def-mountain). Each term of ${f\mathopen{}\left(x\right)\mathclose{}}$ is at least its value at $x= 1$ on that interval, so ${f\mathopen{}\left(x\right)\mathclose{}} \ge {f\mathopen{}\left(1\right)\mathclose{}} \approx 1.77$ there. Where $\mathopen{}\left|x\right|\mathclose{} \ge 5$, the first term is at most $3 / 26$ and the second is less than $1$, so ${f\mathopen{}\left(x\right)\mathclose{}} < 1.12$.
>
> The mountain separates the low values on its left from the smaller ones on its right. The values on its left stay above $1$. By [Solution 9](#sol-mountain-side), [gradient descent](optimization-gradient-descent.llms.md#def-gradient-descent) from $x= -1$ never crosses it. [Figure 12](#fig-mountain) shades the interval.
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
> > ax.plot(mtn_x_mr, mtn_f_mr, color="black")
> > ax.set_xlabel("input, x")
> > ax.set_ylabel("function value, f(x)")
> > ax.set_ylim(bottom=0)
> > #> (0.0, 3.6781421915279586)
> > plt.show()
> > ```
> >
> > ## R
> >
> > [![Plot of the function 3 over 1 plus x squared, plus 1 over 1 plus e to the x, for x from -8 to 8. The curve has one peak, of height about 3.5, just left of 0. The interval from -1 to 1, under the peak, is shaded, and the curve is above 1.7 on it. The curve falls toward 1 on the left and toward 0 on the right.](optimization-hard-surfaces_files/figure-html/mountain-region-r-1.png)](optimization-hard-surfaces_files/figure-html/mountain-region-r-1.png "Figure 12: The function of Equation 13, which has one peak between two regions of smaller values. The shaded interval is the mountain.")
> >
> > ## Python
> >
> > [![Plot of the function 3 over 1 plus x squared, plus 1 over 1 plus e to the x, for x from -8 to 8. The curve has one peak, of height about 3.5, just left of 0. The interval from -1 to 1, under the peak, is shaded, and the curve is above 1.7 on it. The curve falls toward 1 on the left and toward 0 on the right.](optimization-hard-surfaces_files/figure-html/mountain-region-python-1.png)](optimization-hard-surfaces_files/figure-html/mountain-region-python-1.png "Figure 12: The function of Equation 13, which has one peak between two regions of smaller values. The shaded interval is the mountain.")
> >
> > Figure 12: The [function](https://morrison-lab.github.io/mcs/functions.html#def-function) of [Equation 13](#eq-mountain-function), which has one peak between two regions of smaller values. The shaded [interval](https://morrison-lab.github.io/mcs/sets.html#def-closed-interval) is the [mountain](#def-mountain).

# Definitions on this page

- [Definition 1 (Rosenbrock function)](#def-rosenbrock-function)
- [Definition 2 (Basin of attraction)](#def-basin-of-attraction)
- [Definition 3 (Plateau)](#def-plateau)
- [Definition 4 (Cliff, wall)](#def-cliff)
- [Definition 5 (Mountain)](#def-mountain)

Back to top

## References

\[1\]

Wikipedia contributors, “Rosenbrock function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Rosenbrock_function>

\[2\]

Wikipedia contributors, “Attractor — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Attractor>

\[3\]

I. Goodfellow, Y. Bengio, and A. Courville, *Deep learning*. MIT Press, 2016. Available: <https://www.deeplearningbook.org/>

\[4\]

R. Pascanu, T. Mikolov, and Y. Bengio, “On the difficulty of training recurrent neural networks,” in *Proceedings of the 30th international conference on machine learning*, 2013, pp. 1310–1318. Available: <https://arxiv.org/abs/1211.5063>

\[5\]

Wiktionary contributors, “Cliff — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/cliff>

\[6\]

Wiktionary contributors, “Wall — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/wall>

\[7\]

Wiktionary contributors, “Mountain — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/mountain>
