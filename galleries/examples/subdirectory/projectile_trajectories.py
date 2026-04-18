"""Showcase of projectile trajectories.

This example demonstrates how an object moves through the air under the influence of gravity, following a parabolic path. The plot illustrates the trajectories of projectiles launched at different angles, highlighting how the launch angle affects the range and height of the projectile.This is useful for engineers because it helps them predict motion and accurately design systems.
"""

import matplotlib.pyplot as plt # pyright: ignore[reportMissingModuleSource]
import numpy as np # pyright: ignore[reportMissingImports]

# Parameters for projectile motion
v0 = 20.0  # initial speed (m/s)
g = 9.81   # gravity (m/s^2)
angles = np.deg2rad([15, 30, 45, 60])  # launch angles in radians

# Time vector: long enough to include full flight for the steepest angle
t = np.linspace(0, 2 * v0 / g, 500)

fig, ax = plt.subplots(figsize=(7, 5))
for angle in angles:
    vx = v0 * np.cos(angle)
    vy = v0 * np.sin(angle)
    x = vx * t
    y = vy * t - 0.5 * g * t**2
    mask = y >= 0  # only plot while projectile is above ground
    ax.plot(x[mask], y[mask], label=f"{int(np.rad2deg(angle))}°")

ax.set_xlabel('Range (m)')
ax.set_ylabel('Height (m)')
ax.set_title('Projectile trajectories for different launch angles')
ax.set_aspect('equal', adjustable='box')
ax.legend()
plt.tight_layout()
plt.show()