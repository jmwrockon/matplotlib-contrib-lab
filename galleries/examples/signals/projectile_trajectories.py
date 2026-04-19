"""
==========================
Projectile Trajectories
==========================

Projectile motion combines constant-velocity horizontal motion with constant
acceleration vertical motion due to gravity. This example visualizes the trajectories
of multiple projectiles launched at different angles from the same initial velocity.
"""

import matplotlib.pyplot as plt
import numpy as np

# Parameters
initial_velocity = 20.0  # m/s
angles = np.array([15, 30, 45, 60, 75])  # degrees
g = 9.81  # m/s^2
time_of_flight_max = 2 * initial_velocity * np.sin(np.radians(45)) / g

fig, ax = plt.subplots(figsize=(10, 6))

# Plot trajectory for each launch angle
colors = plt.cm.viridis(np.linspace(0, 1, len(angles)))
for angle, color in zip(angles, colors):
    angle_rad = np.radians(angle)
    
    # Time array (until projectile hits ground or reaches max time)
    t_max = 2 * initial_velocity * np.sin(angle_rad) / g
    t = np.linspace(0, t_max, 200)
    
    # Compute horizontal and vertical positions
    x = initial_velocity * np.cos(angle_rad) * t
    y = initial_velocity * np.sin(angle_rad) * t - 0.5 * g * t**2
    
    ax.plot(x, y, linewidth=2.0, label=f'{angle}°', color=color)

ax.set_xlabel('Horizontal Distance (m)')
ax.set_ylabel('Vertical Height (m)')
ax.set_title(f'Projectile Trajectories (Initial Velocity: {initial_velocity} m/s)')
ax.legend(title='Launch Angle', loc='upper right')
ax.grid(True, alpha=0.3)
ax.set_xlim(0, None)
ax.set_ylim(0, None)
ax.set_aspect('equal')

plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.set_xlabel` / `matplotlib.pyplot.xlabel`
#    - `matplotlib.axes.Axes.set_ylabel` / `matplotlib.pyplot.ylabel`
#    - `matplotlib.axes.Axes.set_title` / `matplotlib.pyplot.title`
#    - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
#    - `matplotlib.axes.Axes.grid` / `matplotlib.pyplot.grid`
#
# .. tags::
#
#    plot-type: line
#    level: beginner
