"""
=========================================
Voltage Divider Output vs. Swept Resistor
=========================================

This example shows how the output voltage of a two-resistor voltage divider
changes as one resistor (R2) is swept from 0 to 10 kΩ. This is a fundamental
circuit for understanding how sensor readings or reference voltages depend
on resistance in practical electronics.
"""

import matplotlib.pyplot as plt
import numpy as np

# Sweep R2 from 0 to 10 kΩ
R2 = np.linspace(0, 10000, 200)
V_in = 5.0
R1 = 1000.0
V_out = V_in * R2 / (R1 + R2)

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(R2, V_out, color='tab:blue', label=r"$V_{out}$ vs $R_2$")
ax.axhline(V_in, color='gray', linestyle='--', linewidth=1, label=r"$V_{in}$ (max)")
ax.axhline(0, color='gray', linestyle=':', linewidth=1)

# Annotate key points
ax.annotate("R2 = 0 Ω\nVout = 0 V", xy=(0, 0), xytext=(1000, 0.5),
            arrowprops=dict(arrowstyle="->"), fontsize=10)
ax.annotate("R2 → ∞\nVout → Vin", xy=(10000, V_in), xytext=(7000, 3.5),
            arrowprops=dict(arrowstyle="->"), fontsize=10)

ax.set(
    xlabel=r"$R_2$ ($\Omega$)",
    ylabel=r"$V_{out}$ (V)",
    title="Voltage Divider Output as $R_2$ is Swept"
)
ax.legend()
ax.grid(True, which='both', alpha=0.3)

plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.axes.Axes.plot`
#    - `matplotlib.axes.Axes.axhline`
#    - `matplotlib.axes.Axes.annotate`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner