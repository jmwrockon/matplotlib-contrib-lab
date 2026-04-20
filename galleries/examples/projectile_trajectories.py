"""Projectile Trajectory with no air drag

This code simulates the trajectory of a projectile launched at an angle with an initial velocity, 
ignoring air resistance. The projectile's position is calculated using the equations of motion under
constant acceleration due to gravity. This helps engineers establish a baseline for designing projectiles and testing for future refrences.
"""

import matplotlib.pyplot as plt
import numpy as np
g = 9.81
v0 = 30.0
angles_deg = [20, 35, 50, 65]
t = np.linspace(0, 6.5, 500)

fig, ax = plt.subplots(figsize=(8, 4.5))

for angle in angles_deg:
    theta = np.deg2rad(angle)
    x = v0 * np.cos(theta) * t
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2
    valid = y >= 0
    ax.plot(x[valid], y[valid], linewidth=1.8, label=f"{angle}°")

ax.set_title("Ideal Projectile Trajectories")
ax.set_xlabel("Horizontal distance (m)")
ax.set_ylabel("Vertical height (m)")
ax.set_aspect("equal", adjustable="box")
ax.legend(title="Launch angle")
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()