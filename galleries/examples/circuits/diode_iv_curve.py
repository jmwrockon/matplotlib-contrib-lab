"""
=================================
Diode I-V Characteristic Curve
=================================

A pn-junction diode exhibits exponential current-voltage behavior. This example
plots the diode's I-V characteristic, highlighting the "knee" region where
conduction increases dramatically with small voltage changes.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate diode data
V = np.linspace(-0.1, 0.7, 500)  # Voltage (V)
Is = 1e-12                         # Saturation current (A)
Vt = 0.026                         # Thermal voltage at 300K (V)
I = Is * (np.exp(V / Vt) - 1)     # Diode equation

fig, ax = plt.subplots(figsize=(8, 5))

# Plot I-V characteristic
ax.plot(V, I * 1e3, color="steelblue", linewidth=1.5, label="Diode I-V curve")

# Add horizontal line at 0 mA for reference
ax.axhline(0, color="black", linewidth=0.8, linestyle="-", alpha=0.3)

# Annotate the "knee" of the curve (around 0.6V)
knee_idx = np.argmin(np.abs(V - 0.6))
knee_V = V[knee_idx]
knee_I = I[knee_idx]
ax.annotate("Knee region\n(exponential growth)",
            xy=(knee_V, knee_I * 1e3),
            xytext=(0.45, 500),
            arrowprops=dict(arrowstyle="->", color="red", lw=1.5),
            fontsize=10, color="red", ha="center")

# Set labels and title
ax.set_xlabel("Voltage (V)")
ax.set_ylabel("Current (mA)")
ax.set_title("pn-Junction Diode: $I = I_s(e^{V/V_T} - 1)$")
ax.set_xlim(-0.1, 0.7)
ax.set_ylim(-0.1, 1000)
ax.grid(True, alpha=0.3)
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
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.axhline` / `matplotlib.pyplot.axhline`
#    - `matplotlib.axes.Axes.annotate` / `matplotlib.pyplot.annotate`
#    - `matplotlib.axes.Axes.set_xlabel` / `matplotlib.axes.Axes.set_ylabel`
#    - `matplotlib.axes.Axes.set_title` / `matplotlib.axes.Axes.set_xlim`
#
# .. tags::
#
#    plot-type: line
#    level: beginner