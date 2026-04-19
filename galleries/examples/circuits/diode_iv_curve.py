"""
===============
Diode I-V Curve
===============

This example demonstrates the current-voltage relationship of a p-n junction 
diode. It visualizes the exponential increase in current once the forward 
bias voltage reaches the 'knee' (approximately 0.7V).
"""

import matplotlib.pyplot as plt
import numpy as np

# Data generation using the Shockley diode model
voltage = np.linspace(-0.2, 0.85, 500)
saturation_current = 2e-9
thermal_voltage = 0.0259

# Calculate current in mA
current_milliamps = 1e3 * saturation_current * np.expm1(
    np.clip(voltage / thermal_voltage, -40, 25)
)

knee_voltage = 0.68
knee_current_milliamps = 1e3 * saturation_current * np.expm1(
    knee_voltage / thermal_voltage
)

# Plotting code
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(voltage, current_milliamps, color="crimson", linewidth=2,
        label="Shockley diode model")
ax.axvline(knee_voltage, color="gray", linestyle="--", linewidth=1,
           label="Forward knee")

ax.annotate("Knee region", xy=(knee_voltage, knee_current_milliamps),
            xytext=(0.45, 18), textcoords="data",
            arrowprops={"arrowstyle": "->", "color": "black"})

ax.set(xlabel="Diode Voltage (V)", ylabel="Current (mA)",
       title="Silicon Diode I-V Characteristic", ylim=(-0.01, 25))
ax.legend(loc="upper left")
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.axes.Axes.annotate`
#    - `matplotlib.axes.Axes.axvline`
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.set`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner
