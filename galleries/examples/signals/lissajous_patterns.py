"""
===========================================
Lissajous Patterns
===========================================

A 3x3 grid of parametric curves like the ones you see on an
oscilloscope when you feed two sine waves into the X and Y inputs.
"""

import matplotlib.pyplot as plt
import numpy as np

# Parameter sweep: (a, b, phi)
params = [
    (1, 1, 0.0),
    (2, 1, np.pi / 2),
    (3, 2, np.pi / 4),
    (1, 2, np.pi / 3),
    (2, 3, np.pi / 6),
    (3, 1, np.pi / 8),
    (1, 3, np.pi / 2),
    (2, 2, np.pi / 4),
    (3, 3, 0.0),
]

t = np.linspace(0, 2 * np.pi, 1000)

fig, axs = plt.subplots(3, 3, figsize=(8, 8))
for ax, (a, b, phi) in zip(axs.ravel(), params):
    x = np.sin(a * t + phi)
    y = np.sin(b * t)
    ax.plot(x, y, color="teal", linewidth=1.0)
    ax.set_title(f"a={a}, b={b}, φ={phi:.2f}", fontsize=9)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_aspect("equal")

fig.suptitle("Lissajous Patterns", fontsize=14)
plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods and modules is shown in this example:
#
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.set_title`
#    - `matplotlib.axes.Axes.set_xticks`
#    - `matplotlib.axes.Axes.set_yticks`
#    - `matplotlib.axes.Axes.set_aspect`
#    - `matplotlib.figure.Figure.suptitle`
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.pyplot.tight_layout`
#    - `matplotlib.pyplot.show`
#
# .. tags::
#
#    plot-type: parametric
#    level: beginner
