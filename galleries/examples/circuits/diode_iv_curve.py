"""
===========================================
Diode I-V Curve
===========================================

This example demonstrates the current vs voltage characteristic of a 
pn-junction diode. At 0.6 V is the "knee" which determines when the 
diode turns on. This helps engineers design circuits since different 
diodes have different knee voltages.
"""

import matplotlib.pyplot as plt
import numpy as np

V = np.linspace(-0.1, 0.7, 500)
I = 1e-12 * (np.exp(V / 0.026) - 1)

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(V, I, color="tab:blue", linewidth=1.6, label="Diode I-V curve")
ax.axhline(0, color="gray", linestyle="--", linewidth=1)

knee_voltage = 0.6
knee_current = 1e-12 * (np.exp(knee_voltage / 0.026) - 1)
ax.annotate(
    "Knee voltage\n≈ 0.6 V",
    xy=(knee_voltage, knee_current),
    xytext=(0.35, 0.25),
    textcoords="axes fraction",
    arrowprops=dict(arrowstyle="->", color="black"),
    bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8),
)

ax.set_xlabel("Voltage (V)")
ax.set_ylabel("Current (A)")
ax.set_title("PN-junction diode current-voltage characteristic")
ax.set_xlim(-0.1, 0.7)
ax.set_ylim(-1e-12, 0.06)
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
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.axhline` / `matplotlib.pyplot.axhline`
#    - `matplotlib.axes.Axes.annotate` / `matplotlib.pyplot.annotate`
#
# .. tags::
#
#    plot-type: line
#    level: beginner