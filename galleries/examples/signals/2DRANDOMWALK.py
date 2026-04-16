"""
=================================
2D Random Walks (Discrete Steps)
=================================

A simple 2D random walk demonstrates how positional noise accumulates
when successive steps are taken with random direction and magnitude.
This is useful for visualizing diffusion-like behavior and for teaching
stochastic processes in signal and systems contexts.
"""

import matplotlib.pyplot as plt
import numpy as np

# generate a 2D random walk with normally-distributed increments
rng = np.random.default_rng(seed=1)
N = 500
steps = rng.normal(loc=0.0, scale=1.0, size=(N, 2))
pos = np.cumsum(steps, axis=0)

fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(pos[:, 0], pos[:, 1], color="tab:blue", linewidth=1.0, label="Path")
# color the scatter by time to show progression
ax.scatter(pos[:, 0], pos[:, 1], c=np.linspace(0, 1, N), cmap="viridis", s=12, alpha=0.8)
# mark start and end points
ax.scatter(pos[0, 0], pos[0, 1], color="green", s=60, marker="o", label="Start")
ax.scatter(pos[-1, 0], pos[-1, 1], color="red", s=60, marker="X", label="End")

ax.set_title("2D Random Walk (Gaussian steps)")
ax.set_xlabel("X position")
ax.set_ylabel("Y position")
ax.set_aspect("equal", adjustable="box")
ax.grid(alpha=0.3)
ax.legend(loc="upper left")

plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.scatter` / `matplotlib.pyplot.scatter`
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.set_title`
#    - `matplotlib.axes.Axes.set_xlabel`
#    - `matplotlib.axes.Axes.set_ylabel`
#    - `matplotlib.axes.Axes.set_aspect`
#
# .. tags::
#
#    plot-type: scatter
#    level: beginner