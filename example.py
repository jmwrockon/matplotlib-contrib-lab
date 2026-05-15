"""
Projectile Trajectory Gallery Example
-------------------------------------

This module generates and visualizes projectile motion trajectories under
uniform gravitational acceleration. It demonstrates how varying launch
angles and initial speeds affects range, height, and flight time.

The example uses NumPy to compute trajectories and Matplotlib to produce
a multi-curve comparison plot suitable for a gallery-style visualization.
Each curve represents a different launch condition, computed from the
standard kinematic equations for projectile motion (no air resistance).
"""



import numpy as np
import matplotlib.pyplot as plt

g = 9.81
t = np.linspace(0, 5, 300)

launch_configs = [
    (40, 20),
    (50, 22),
    (60, 24),
    (70, 26)
]

plt.figure(figsize=(8, 5))

for angle_deg, v0 in launch_configs:
    theta = np.deg2rad(angle_deg)
    x = v0 * np.cos(theta) * t
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2

    mask = y >= 0
    plt.plot(x[mask], y[mask], label=f"{angle_deg}°, {v0} m/s")

plt.title("Projectile Motion Trajectories")
plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Vertical Height (m)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()