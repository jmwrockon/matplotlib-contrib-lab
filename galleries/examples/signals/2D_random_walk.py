"""
=================================
2D Random Walk (Lattice Walk)
=================================

A simple 2D random walk on a square lattice demonstrating how a path
can diffuse over time. This example generates a sequence of +/-1
steps in x and y, accumulates the path, and visualizes the trajectory
with the start and end points highlighted.
"""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(1)
steps = rng.choice([-1, 1], size=(1000, 2))
path = np.cumsum(steps, axis=0)

fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(path[:, 0], path[:, 1], color="tab:blue", linewidth=0.8, label="Trajectory")
ax.scatter(path[0, 0], path[0, 1], color="tab:green", s=40, label="Start")
ax.scatter(path[-1, 0], path[-1, 1], color="tab:red", s=40, label="End")

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_title("2D Random Walk on a Square Lattice")
ax.legend(loc="upper left")
ax.set_aspect("equal", adjustable="box")
ax.grid(alpha=0.25)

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
#    - `numpy.random.Generator.choice` / `numpy.random.default_rng`
#
# .. tags::
#
#    plot-type: scatter
#    level: beginner
