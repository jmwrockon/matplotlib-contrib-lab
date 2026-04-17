"""
Projectile trajectories at different launch angles.

This example shows the paths of a projectile launched at several different
angles with the same initial speed, under gravity only. It is useful for
engineers because it helps compare how launch angle changes range and height.
"""

import matplotlib.pyplot as plt
import numpy as np
# Physical parameters
g = 9.81  # gravity (m/s^2)
v0 = 20  # initial velocity (m/s)
angles = [30, 45, 60]  # launch angles (degrees)
colors = ['blue', 'green', 'red']

fig, ax = plt.subplots(figsize=(8, 6))
for angle, color in zip(angles, colors):
    theta = np.deg2rad(angle)
    t_flight = 2 * v0 * np.sin(theta) / g
    t = np.linspace(0, t_flight, 100)
    x = v0 * np.cos(theta) * t
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2
    ax.plot(x, y, color=color, linewidth=1.5, label=f'{angle}°')

ax.set_xlabel('Horizontal distance (m)')
ax.set_ylabel('Height (m)')
ax.set_title('Projectile Trajectories for Different Launch Angles')
ax.legend(loc='upper right')
ax.grid(True, alpha=0.3)
ax.set_xlim(0, None)
ax.set_ylim(0, None)

plt.tight_layout()
plt.show()