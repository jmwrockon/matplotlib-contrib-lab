"""Two-Dimensional Random Walk and Diffusion Simulation.
This example helps simulating Brownian motion and diffusion processes in two dimensions. It 
demonstrates the path traced by a walker taking random unit steps in x and y."""
import matplotlib.pyplot as plt
import numpy as np
# --- Your plotting code here (15-30 lines) ---
# Use plt.subplots(), ax.plot(), ax.set(), etc.
# Generate data with numpy (linspace, random, exp, sin, etc.)
# Generate a 2D random walk to visualize Brownian motion and diffusion.
# Create a 1000-step path using a modern NumPy random generator (default_rng).
# Define steps as random choices of [-1, 1] with a shape of (1000, 2).
# Compute the cumulative path using np.cumsum along the correct axis.
# Visualize the trajectory using ax.plot() for the path and ax.scatter()
# to emphasize the starting origin and the final displacement point.
# Use ax.set_aspect('equal') to maintain a 1:1 ratio for spatial accuracy
"""A simple 2D random walk (Brownian-like trajectory) produced by cumulative
sums of independent Gaussian steps. Shows how to simulate a planar stochastic
path and mark its start/end points.
"""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=42)
n_steps = 500
steps = rng.normal(loc=0.0, scale=1.0, size=(n_steps, 2))
positions = np.cumsum(steps, axis=0)
x, y = positions[:, 0], positions[:, 1]

fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(x, y, color="tab:blue", linewidth=1.0)
ax.plot(x[0], y[0], "o", color="green", label="start")
ax.plot(x[-1], y[-1], "X", color="red", label="end")

ax.set(xlabel="X position", ylabel="Y position", title="2D Random Walk Trajectory")
ax.legend(loc="best")
ax.grid(alpha=0.25)

plt.tight_layout()
plt.show()