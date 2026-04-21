"""
================================
Projectile Trajectories
================================

Demonstrates how launch angle affects the trajectory of a projectile
under gravity with no air resistance. Useful for visualizing kinematics
in engineering and physics applications.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate and plot trajectories for six launch angles
v0 = 50  # initial speed in m/s
g = 9.8  # gravitational acceleration in m/s^2
angles = [15, 30, 45, 60, 75, 90]  # launch angles in degrees

fig, ax = plt.subplots(figsize=(10, 6))

for angle in angles:
    theta = np.radians(angle)
    # Time of flight
    T = 2 * v0 * np.sin(theta) / g
    t = np.linspace(0, T, 200)
    # Parametric equations
    x = v0 * np.cos(theta) * t
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2
    ax.plot(x, y, label=f'{angle}°')

ax.set_xlabel('Horizontal Distance (m)')
ax.set_ylabel('Vertical Height (m)')
ax.set_title('Projectile Trajectories at Different Launch Angles')
ax.legend(title='Launch Angle')
ax.set_aspect('equal')
ax.grid(True, alpha=0.3)
ax.set_ylim(bottom=0)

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
#    - `matplotlib.axes.Axes.set_aspect`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner