"""
===========================================
Projectile Trajectories
===========================================

Projectile motion demonstrates the parabolic paths followed by objects launched
at different angles. This example plots trajectories for various launch angles
with the same initial speed, illustrating how angle affects range and maximum height.
"""

import matplotlib.pyplot as plt
import numpy as np

v0 = 20.0          # initial speed (m/s)
g = 9.81           # gravitational acceleration (m/s^2)
angles = np.array([15, 30, 45, 60, 75])  # launch angles (degrees)

fig, ax = plt.subplots(figsize=(10, 6))

for angle in angles:
    theta = np.radians(angle)
    t_flight = 2 * v0 * np.sin(theta) / g
    t = np.linspace(0, t_flight, 100)
    
    x = v0 * np.cos(theta) * t
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2
    
    ax.plot(x, y, linewidth=2, label=f"θ = {angle}°")

ax.set_xlabel("Horizontal Distance (m)", fontsize=11)
ax.set_ylabel("Vertical Distance (m)", fontsize=11)
ax.set_title("Projectile Trajectories: Launch Speed = 20 m/s", fontsize=12)
ax.set_aspect("equal")
ax.legend(loc="upper right", framealpha=0.9)
ax.grid(True, alpha=0.3)
ax.set_xlim(0, 45)
ax.set_ylim(0, 25)

plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.set_aspect` / `matplotlib.pyplot.set_aspect`
#    - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner