"""
================================
Voltage Divider Sweep
================================

This example demonstrates how the output voltage of a two-resistor
voltage divider changes as the resistance of the second resistor is
swept from 0 to 10k ohms. It is useful for understanding saturation
behavior as the output voltage approaches the supply voltage.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate data for voltage divider sweep
R2 = np.linspace(0, 10000, 1000)  # Load resistance from 0 to 10k ohms
Vin = 10.0  # Input voltage
R1 = 1000.0  # Source resistance

# Calculate output voltage
Vout = Vin * R2 / (R1 + R2)

# Create plot
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(R2, Vout, color="steelblue", linewidth=1.2, label="Vout")
ax.axhline(Vin, linestyle="--", color="coral", linewidth=0.9, label="Vin")

ax.set_xlabel("Load Resistance R2 (Ω)")
ax.set_ylabel("Voltage (V)")
ax.set_title("Voltage Divider: Output Voltage vs Load Resistance")
ax.legend(loc="lower right")
ax.set_xlim(0, 10000)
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
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.axhline` / `matplotlib.pyplot.axhline`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line