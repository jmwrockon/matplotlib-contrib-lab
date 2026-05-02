"""
Projectile Trajectories
=======================

This example demonstrates the trajectories of projectiles launched at different angles
and initial velocities. The motion is modeled using basic kinematic equations, assuming
constant gravitational acceleration and no air resistance.

The plot shows the paths of projectiles launched at three different angles (30°, 45°, 60°)
with the same initial velocity. This visualization is useful for understanding the effect
of launch angle on the range and height of a projectile.

"""

import numpy as np
import matplotlib.pyplot as plt

# Constants
g = 9.81  # Acceleration due to gravity (m/s^2)
v0 = 20.0  # Initial velocity (m/s)
angles = [30, 45, 60]  # Launch angles in degrees

# Generate data for each angle
t = np.linspace(0, 2 * v0 * np.sin(np.radians(60)) / g, 500)  # Time array
trajectories = [
    (t, v0 * np.cos(np.radians(angle)) * t, v0 * np.sin(np.radians(angle)) * t - 0.5 * g * t**2)
    for angle in angles
]

# Plot the trajectories
plt.figure(figsize=(8, 6))
for angle, (t, x, y) in zip(angles, trajectories):
    plt.plot(x, y, label=f"{angle}°")

# Add labels, title, legend, and grid
plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Vertical Distance (m)")
plt.title("Projectile Trajectories at Different Launch Angles")
plt.legend(title="Launch Angle")
plt.grid(True)

# Show the plot
plt.show()