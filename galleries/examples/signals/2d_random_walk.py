"""
=====================================
2-D Random Walk with Coloured Path
=====================================
 
A 2-D random walk models diffusion, Brownian motion, and many stochastic
processes in physics, biology, and finance.  At each step the walker moves
one unit in a direction drawn uniformly from [0, 2π).  The path is coloured
by step number so the temporal evolution is immediately visible; the start
and end positions are highlighted with scatter markers.
"""
 
# --- Your plotting code here (15-30 lines) ---
# Use plt.subplots(), ax.plot(), ax.set(), etc.
# Generate data with numpy (linspace, random, exp, sin, etc.)

import matplotlib.pyplot as plt
import numpy as np
 
rng = np.random.default_rng(42)
 
n_steps = 1_000
 
angles = rng.uniform(0, 2 * np.pi, n_steps)
dx = np.cos(angles)
dy = np.sin(angles)
 
x = np.concatenate([[0], np.cumsum(dx)])
y = np.concatenate([[0], np.cumsum(dy)])
 
fig, ax = plt.subplots(figsize=(6, 6))
 
# Colour each segment by step number for temporal context.
steps = np.arange(len(x))
for i in range(n_steps):
    alpha = 0.5 + 0.5 * i / n_steps          # fade in opacity over time
    ax.plot(x[i:i+2], y[i:i+2],
            color=plt.cm.viridis(i / n_steps),
            linewidth=0.8, alpha=alpha)
 
# Mark the start (green) and end (red) positions.
ax.scatter(*zip((x[0], y[0]), (x[-1], y[-1])),
           color=["green", "red"], s=60, zorder=5,
           label=["Start", "End"])
 
ax.set_aspect("equal")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title(f"2-D Random Walk ({n_steps:,} steps)")
ax.legend(["Start", "End"], loc="best")
ax.grid(True, alpha=0.3)
 
plt.tight_layout()
plt.show()
