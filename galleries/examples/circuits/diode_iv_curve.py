"""
==========================
Diode I-V Characteristic Curve
==========================

The I-V characteristic of a diode follows the Shockley equation and exhibits
exponential behavior in forward bias and near-zero current in reverse bias.
This example plots the characteristic and marks key operating regions.
"""

import matplotlib.pyplot as plt
import numpy as np

# Diode parameters
I_s = 1e-14          # Saturation current (A)
V_T = 0.026          # Thermal voltage at room temperature (V)
V = np.linspace(-1, 0.8, 1000)

# Shockley diode equation: I = I_s * (exp(V/V_T) - 1)
I = I_s * (np.exp(V / V_T) - 1)

# Clamp current for visualization
I = np.maximum(I, -I_s)

fig, ax = plt.subplots(figsize=(8, 5))
ax.semilogy(V, np.abs(I) + 1e-16, color="steelblue", linewidth=2, label="Diode characteristic")

# Mark forward and reverse bias regions
ax.axvline(0, color="gray", linestyle="--", linewidth=0.8, alpha=0.7)
ax.axhline(I_s, color="coral", linestyle=":", linewidth=0.9, alpha=0.7, label="Saturation current")

ax.set_xlabel("Voltage (V)")
ax.set_ylabel("Current (A, log scale)")
ax.set_title("Diode I-V Characteristic: $I = I_s \\left(e^{V/V_T} - 1\\right)$")
ax.set_xlim(-1, 0.8)
ax.grid(True, alpha=0.3, which="both")
ax.legend(loc="upper left")

plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.axes.Axes.semilogy` / `matplotlib.pyplot.semilogy`
#    - `matplotlib.axes.Axes.axvline` / `matplotlib.pyplot.axvline`
#    - `matplotlib.axes.Axes.axhline` / `matplotlib.pyplot.axhline`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner
