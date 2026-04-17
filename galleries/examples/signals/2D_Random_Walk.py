"""
=================================
2D Random Walk (Discrete steps)
=================================

A simple 2D random walk uses discrete steps chosen uniformly from {-1, +1}
for each axis. The plot shows the trajectory, the cloud of visited points,
and highlights the start (green) and end (red) positions.
"""

import matplotlib.pyplot as plt
import numpy as np

# Parameters
n_steps = 1000
seed = 2026  # deterministic seed for reproducibility

# Generate 1000 random steps choosing from {-1, +1} for both x and y
rng = np.random.default_rng(seed)
steps = rng.choice([-1, 1], size=(n_steps, 2))

# Cumulative sum to get positions at each step
positions = np.cumsum(steps, axis=0)

x, y = positions[:, 0], positions[:, 1]

fig, ax = plt.subplots(figsize=(6, 6))
# path
ax.plot(x, y, lw=0.8, color='tab:blue', label='Trajectory')
# visited points (faint to show density)
ax.scatter(x, y, s=6, alpha=0.15, color='tab:blue')
# start and end markers
ax.scatter(x[0], y[0], color='tab:green', s=50, label='Start')
ax.scatter(x[-1], y[-1], color='tab:red', s=50, label='End')

ax.set_aspect('equal')
ax.set_xlabel('X position')
ax.set_ylabel('Y position')
ax.set_title('2D Random Walk (steps in {−1, +1})')
ax.legend(loc='upper left')
ax.grid(alpha=0.3)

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
#
# .. tags::
#
#    plot-type: scatter
#    level: beginner
