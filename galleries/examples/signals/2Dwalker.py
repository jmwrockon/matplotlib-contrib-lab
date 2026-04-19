"""
==========================
Two-Dimensional Random Walk
==========================

A 2D random walk models the path of a particle that takes successive
steps in random directions. This example plots the walker trajectory
and highlights the starting and ending positions.
"""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(12)
n_steps = 250
step_length = 0.2

angles = rng.uniform(0, 2 * np.pi, n_steps)
dx = step_length * np.cos(angles)
dy = step_length * np.sin(angles)

x = np.concatenate(([0.0], np.cumsum(dx)))
y = np.concatenate(([0.0], np.cumsum(dy)))

fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(x, y, color="steelblue", linewidth=1.2, label="Walker path")
ax.scatter(x[0], y[0], color="seagreen", s=60, zorder=3, label="Start")
ax.scatter(x[-1], y[-1], color="crimson", s=60, zorder=3, label="End")

ax.set_title("2D Random Walk")
ax.set_xlabel("x position")
ax.set_ylabel("y position")
ax.set_aspect("equal")
ax.grid(True, alpha=0.3)
ax.legend(loc="upper right")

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
#    - `matplotlib.axes.Axes.set_aspect`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: scatter
#    level: beginner
