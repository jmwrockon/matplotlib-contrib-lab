"""
 ======================
 2D Random Walk Trajectory
 ======================

 A 2D random walk models cumulative position drift from random step
 perturbations. This example generates Gaussian-distributed steps and
 plots the resulting path with marked start and end points.
 """

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(7)
n_steps = 800
steps = rng.normal(loc=0.0, scale=1.0, size=(n_steps, 2))
path = np.vstack(([0.0, 0.0], np.cumsum(steps, axis=0)))

x = path[:, 0]
y = path[:, 1]

fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(x, y, color="steelblue", linewidth=1.0, label="Walk path")
ax.scatter(x[0], y[0], color="seagreen", s=40, zorder=3, label="Start")
ax.scatter(x[-1], y[-1], color="crimson", s=40, zorder=3, label="End")
ax.set_xlabel("x position")
ax.set_ylabel("y position")
ax.set_title("2D Random Walk")
ax.legend(loc="best")
ax.grid(True, alpha=0.3)
ax.set_aspect("equal", adjustable="box")
ax.margins(0.05)

plt.tight_layout()
plt.show()