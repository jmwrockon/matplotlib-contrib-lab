"""Projectile trajectories at multiple launch angles.

Plots the paths of a projectile launched at six angles (15, 30, 45,
60, 75, and 80 degrees) with the same initial speed under gravity,
with no air drag. Demonstrates how launch angle affects range and
peak height.
"""

import matplotlib.pyplot as plt
import numpy as np

v0 = 50.0
g = 9.8
angles_deg = [15, 30, 45, 60, 75, 80]

fig, ax = plt.subplots(figsize=(10, 6))

for angle_deg in angles_deg:
    angle_rad = np.deg2rad(angle_deg)
    T = 2 * v0 * np.sin(angle_rad) / g
    t = np.linspace(0, T, 200)
    x = v0 * np.cos(angle_rad) * t
    y = v0 * np.sin(angle_rad) * t - 0.5 * g * t**2
    ax.plot(x, y, label=f'{angle_deg}°')

ax.set_xlabel('Horizontal Distance (m)')
ax.set_ylabel('Height (m)')
ax.set_title('Projectile Trajectories at Various Launch Angles (v0 = 50 m/s)')
ax.legend(title='Launch Angle')
ax.set_ylim(bottom=0)
plt.tight_layout()
plt.show()