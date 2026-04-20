"""
===============================
Projectile Trajectory
===============================

This example simulates the trajectory of a projectile launched at an angle,
demonstrating the parabolic motion under the influence of gravity. It shows
the path from launch to landing, highlighting the effects of initial velocity
and launch angle.
"""

import matplotlib.pyplot as plt
import numpy as np

# Simulation parameters
v0 = 20.0        # Initial velocity (m/s)
theta = 45.0     # Launch angle (degrees)
g = 9.81         # Gravitational acceleration (m/s²)

# Calculate maximum time of flight
t_max = 2 * v0 * np.sin(np.radians(theta)) / g
t = np.linspace(0, t_max, 200)

# Calculate position components
x = v0 * np.cos(np.radians(theta)) * t
y = v0 * np.sin(np.radians(theta)) * t - 0.5 * g * t**2

# Create the plot
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(x, y, 'b-', linewidth=2, label='Trajectory')
ax.scatter([0], [0], color='red', s=50, zorder=5, label='Launch point')
ax.scatter([x[-1]], [0], color='green', s=50, zorder=5, label='Landing point')

# Configure axes
ax.set_xlabel('Horizontal Distance (m)')
ax.set_ylabel('Height (m)')
ax.set_title('Projectile Trajectory: $v_0 = 20$ m/s, $\\theta = 45^\\circ$')
ax.legend(loc='upper right')
ax.grid(True, alpha=0.3)
ax.set_xlim(0, max(x) * 1.05)
ax.set_ylim(0, max(y) * 1.1)
ax.set_aspect('equal')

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
#    - `matplotlib.axes.Axes.set_xlabel` / `matplotlib.pyplot.xlabel`
#    - `matplotlib.axes.Axes.set_ylabel` / `matplotlib.pyplot.ylabel`
#    - `matplotlib.axes.Axes.set_title` / `matplotlib.pyplot.title`
#    - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
#    - `matplotlib.axes.Axes.grid` / `matplotlib.pyplot.grid`
#    - `matplotlib.axes.Axes.set_xlim` / `matplotlib.pyplot.xlim`
#    - `matplotlib.axes.Axes.set_ylim` / `matplotlib.pyplot.ylim`
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.pyplot.tight_layout`
#    - `matplotlib.pyplot.show`
#
# .. tags::
#
#    plot-type: line
#    level: beginner