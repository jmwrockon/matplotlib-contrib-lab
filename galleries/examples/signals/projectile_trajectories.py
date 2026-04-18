"""
=================================
Projectile Trajectories
=================================

Plot trajectories of a projectile launched at six different angles with
the same initial speed under uniform gravity (no air resistance). This
example shows how range and maximum height vary with launch angle.
"""

import matplotlib.pyplot as plt
import numpy as np

# Physical parameters
g = 9.8  # gravity (m/s^2)
v0 = 20.0  # launch speed (m/s)
angles_deg = np.linspace(15, 75, 6)

fig, ax = plt.subplots(figsize=(8, 5))
for angle in angles_deg:
    theta = np.deg2rad(angle)
    T = 2 * v0 * np.sin(theta) / g          # time of flight
    t = np.linspace(0, T, 200)
    x = v0 * np.cos(theta) * t
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2
    ax.plot(x, y, label=f"{angle:.0f}\u00b0")

ax.set_xlabel("Horizontal distance (m)")
ax.set_ylabel("Vertical height (m)")
ax.set_title("Projectile trajectories for various launch angles")
ax.set_aspect('equal', 'box')
ax.legend(title="Launch angle")
ax.grid(True, alpha=0.3)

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
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.set_aspect`
#    - `matplotlib.axes.Axes.legend`
#    - `matplotlib.pyplot.show`
#
# .. tags::
#
#    plot-type: line
#    level: beginner
