"""
========================
Projectile Trajectories
========================

Projectile motion follows a parabolic path when drag is neglected
and gravity is constant. This example compares trajectories for
several launch angles at the same initial speed.
"""

import matplotlib.pyplot as plt
import numpy as np

# create a projectile trajectory plot for several launch angles at the same initial speed
# constants g and v0, and angles in degrees and radians given
# For each angle, compute the time of flight, create a time array from 0 to t_flight,
# compute x and y coordinates, and plot the trajectory on the same axes with a label.

g = 9.81                    # m/s^2
v0 = 25.0                   # m/s
angles_deg = np.array([20, 30, 40, 50, 60, 70])
angles_rad = np.deg2rad(angles_deg)

fig, ax = plt.subplots(figsize=(8, 5))

for angle_deg, angle_rad in zip(angles_deg, angles_rad):
	t_flight = 2.0 * v0 * np.sin(angle_rad) / g
	t = np.linspace(0.0, t_flight, 300)
	x = v0 * np.cos(angle_rad) * t
	y = v0 * np.sin(angle_rad) * t - 0.5 * g * t**2
	ax.plot(x, y, linewidth=1.5, label=f"{angle_deg} deg")

ax.set_xlabel("Horizontal distance (m)")
ax.set_ylabel("Vertical height (m)")
ax.set_title("Projectile Trajectories at Different Launch Angles")
ax.set_aspect("equal", adjustable="box")
ax.legend(title="Launch angle")
ax.grid(True, alpha=0.3)



plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.set_xlabel` / `matplotlib.pyplot.xlabel`
#    - `matplotlib.axes.Axes.set_ylabel` / `matplotlib.pyplot.ylabel`
#    - `matplotlib.axes.Axes.set_title` / `matplotlib.pyplot.title`
#    - `matplotlib.axes.Axes.set_aspect` / `matplotlib.pyplot.axis`
#    - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
#    - `matplotlib.axes.Axes.grid` / `matplotlib.pyplot.grid`
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.pyplot.show`
#
# .. tags::
#
#    plot-type: line
#    level: beginner
