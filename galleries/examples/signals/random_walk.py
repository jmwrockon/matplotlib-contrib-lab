# 2D random walk: simulate a walker taking random unit steps in x and y.
# Plot the path as a line and mark the start and end points with scatter.
# Use set_aspect('equal') so the walk looks correct on screen.

"""Random walk (2D)

Simple 2D random walk example. At each step both x and y move by ±1. The cumulative path is plotted with a line; start and end points are 
highlighted with scatter markers. Demonstrates numpy RNG and basic matplotlib usage (plot, scatter, set_aspect). 
""" 
import numpy as np 
import matplotlib.pyplot as plt

# Data: 1000 two-dimensional ±1 steps, cumulative sum -> path

rng = np.random.default_rng(0) 
steps = rng.choice([-1, 1], size=(1000, 2)) 
path = np.cumsum(steps, axis=0) 
x, y = path.T

# Plot

fig, ax = plt.subplots(figsize=(6, 6)) 
ax.plot(x, y, lw=0.8, color="tab:blue", alpha=0.8, label="trajectory")

# Mark start and end

ax.scatter(x[0], y[0], c="green", s=40, zorder=3, label="start") 
ax.scatter(x[-1], y[-1], c="red", s=40, zorder=3, label="end")

# Optional sampled points to show wandering

ax.scatter(x[::100], y[::100], c="C2", s=10, alpha=0.7, label="sampled points")

ax.set_title("2D Random Walk — 1000 steps") 
ax.set_xlabel("X") 
ax.set_ylabel("Y") 
ax.set_aspect("equal", adjustable="box") 
ax.legend(loc="upper left") 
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
#
# .. tags::
#
#    plot-type: line
#    level: beginner