"""2D random walk.

Shows how a particle moves randomly step by step.
Useful for understanding diffusion-like motion.
"""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(1234)

steps = rng.choice([-1, 1], size=(1000, 2))
path = np.cumsum(steps, axis=0)

fig, ax = plt.subplots(figsize=(6, 6))

ax.plot(path[:, 0], path[:, 1], label="Path")
ax.scatter(path[0, 0], path[0, 1], label="Start")
ax.scatter(path[-1, 0], path[-1, 1], label="End")

ax.set_title("2D Random Walk")
ax.set_xlabel("X Position")
ax.set_ylabel("Y Position")
ax.set_aspect("equal")
ax.legend()

plt.show()