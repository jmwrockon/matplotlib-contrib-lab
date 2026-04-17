"""
=======================
Projectile trajectories
=======================

Plot ideal projectile trajectories for multiple launch angles at fixed initial
speed (no air drag). This example uses ``plt.subplots``, ``Axes.plot``,
``Axes.set``, ``Axes.legend``, ``Axes.grid``, and ``Axes.set_aspect``.
"""

import matplotlib.pyplot as plt
import numpy as np

g = 9.81
v0 = 30.0
angles_deg = [15, 25, 35, 45, 55, 65]

fig, ax = plt.subplots(figsize=(7, 5), constrained_layout=True)
for angle_deg in angles_deg:
    theta = np.deg2rad(angle_deg)
    t_flight = 2.0 * v0 * np.sin(theta) / g
    t = np.linspace(0.0, t_flight, 250)
    x = v0 * np.cos(theta) * t
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2
    ax.plot(x, y, lw=2.0, label=f"{angle_deg}°")

ax.set(xlabel="Horizontal distance (m)", ylabel="Height (m)")
ax.set_title("Projectile trajectories for different launch angles")
ax.legend(title="Angle")
ax.grid(True, alpha=0.35)
ax.set_aspect("equal", adjustable="box")

plt.show()
