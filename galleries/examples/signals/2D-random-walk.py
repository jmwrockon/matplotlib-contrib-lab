"""
================================
2D Random Walk Simulation
================================

This example demonstrates a two-dimensional random walk, which models 
Brownian motion and diffusion processes by taking random unit steps in 
Cartesian coordinates.
"""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(42)
steps = rng.uniform(-1, 1, size=(1000, 2))
path = np.cumsum(steps, axis=0)

x = path[:, 0]
y = path[:, 1]

fig, ax = plt.subplots(figsize=(8, 8))
ax.plot(x, y, color='tab:blue', linewidth=1)
ax.scatter(x[0], y[0], color='tab:green', s=50, label='Start')
ax.scatter(x[-1], y[-1], color='tab:red', s=50, label='End')

ax.set_aspect('equal')
ax.grid(True)
ax.set_xlabel('X position')
ax.set_ylabel('Y position')
ax.legend()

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
#    - `matplotlib.axes.Axes.set_aspect`
#
# .. tags::
#
#    plot-type: scatter
#    level: beginner