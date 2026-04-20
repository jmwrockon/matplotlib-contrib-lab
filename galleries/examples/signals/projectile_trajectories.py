"""
================================
Projectile Trajectories
================================

This example demonstrates projectile motion trajectories for different launch angles.
It shows how the range and height vary with the angle of projection.
"""

import matplotlib.pyplot as plt
import numpy as np

# Parameters
g = 9.81  # gravity (m/s^2)
v0 = 20   # initial velocity (m/s)
angles = [30, 45, 60]  # launch angles in degrees

# Time array
t_max = 2 * v0 * np.sin(np.radians(60)) / g  # maximum time for 60° launch
t = np.linspace(0, t_max, 100)

fig, ax = plt.subplots()
for angle in angles:
    theta = np.radians(angle)
    x = v0 * np.cos(theta) * t
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2
    # Only plot points where y >= 0 (before hitting ground)
    valid = y >= 0
    ax.plot(x[valid], y[valid], label=f'{angle}°')

ax.set_xlabel('Distance (m)')
ax.set_ylabel('Height (m)')
ax.set_title('Projectile Trajectories')
ax.set_aspect('equal')
ax.legend()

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
#    - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner