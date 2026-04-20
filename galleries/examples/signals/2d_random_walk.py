"""2D Random Walk

Random walk in two dimensions constructed from unit steps with
random directions. This simple example visualizes the trajectory of a
walker (Brownian-like motion) and highlights the start and end points.
"""

import matplotlib.pyplot as plt
import numpy as np

# Parameters
n_steps = 1000
seed = 1

rng = np.random.default_rng(seed)
# random directions (unit steps)
theta = rng.uniform(0.0, 2.0 * np.pi, size=n_steps)
steps = np.column_stack((np.cos(theta), np.sin(theta)))
# cumulative sum -> positions
pos = steps.cumsum(axis=0)
x, y = pos[:, 0], pos[:, 1]

fig, ax = plt.subplots(figsize=(6, 6))
# path
ax.plot(x, y, linewidth=0.9, color="tab:blue", label="Path")
# start and end
ax.scatter(0.0, 0.0, color="tab:green", s=30, label="Start")
ax.scatter(x[-1], y[-1], color="tab:red", s=30, label="End")

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_title("2D Random Walk (unit step directions)")
ax.set_aspect("equal", adjustable="box")
ax.grid(True, alpha=0.25)
ax.legend()

plt.tight_layout()
plt.show()

# %%
# .. admonition:: References
#
#    This example demonstrates the use of:
#
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.scatter` / `matplotlib.pyplot.scatter`
#    - `matplotlib.axes.Axes.set_aspect`
#
# .. tags::
#
#    plot-type: line, scatter
#    level: beginner
