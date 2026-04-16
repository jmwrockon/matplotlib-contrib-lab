"""
============================================
Projectile Trajectories Without Air Drag
============================================

This example compares six launch angles for a projectile launched with
the same initial speed under constant gravity. It highlights how the
launch angle changes the range, peak height, and flight time.
"""

import matplotlib.pyplot as plt
import numpy as np

v0 = 20.0
g = 9.8
angles = np.deg2rad([15, 30, 45, 60, 75, 85])

fig, ax = plt.subplots(figsize=(8, 4.5))

for angle in angles:
	T = 2 * v0 * np.sin(angle) / g
	t = np.linspace(0, T, 200)
	x = v0 * np.cos(angle) * t
	y = v0 * np.sin(angle) * t - 0.5 * g * t**2
	ax.plot(x, y, label=f"{np.rad2deg(angle):.0f}°")

ax.set_xlabel("Horizontal distance (m)")
ax.set_ylabel("Height (m)")
ax.set_title("Projectile Trajectories at Different Launch Angles")
ax.set_aspect("equal", adjustable="box")
ax.legend(title="Launch angle", loc="upper right")
ax.set_xlim(left=0)
ax.set_ylim(bottom=0)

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
#    - `matplotlib.pyplot.show`
#
# .. tags::
#
#    plot-type: line
#    level: beginner