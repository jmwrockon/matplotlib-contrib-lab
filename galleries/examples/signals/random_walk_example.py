"""2D Random Walk Example

This example demonstrates a simple random walk where a particle
moves in random +/- x and y steps. It helps visualize diffusion
and Brownian motion behavior.
"""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(1234)

# Generate random steps: +1 or -1 in x and y
steps = rng.choice([-1, 1], size=(1000, 2))

# Cumulative sum = path
path = np.cumsum(steps, axis=0)

# Plot
plt.figure(figsize=(6, 6))
plt.plot(path[:, 0], path[:, 1])
plt.title("2D Random Walk")
plt.xlabel("X position")
plt.ylabel("Y position")
plt.axis("equal")

plt.show()