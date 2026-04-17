"""
====================================
Voltage Divider Output Voltage Sweep
====================================

A resistive voltage divider scales an input voltage based on the ratio of
two resistors. This example plots how the output voltage varies as one
resistor is swept across its range, demonstrating practical circuit behavior
for sensor conditioning and signal attenuation applications.
"""

import matplotlib.pyplot as plt
import numpy as np

# Voltage divider parameters
V_in = 5.0              # Input voltage (V)
R1 = 1000.0             # Fixed series resistor (ohms)
R2 = np.linspace(0, 10000, 200)  # Sweep load resistor (ohms)

# Calculate output voltage: V_out = V_in * R2 / (R1 + R2)
V_out = V_in * R2 / (R1 + R2)

fig, ax = plt.subplots(figsize=(9, 5.5))
ax.plot(R2, V_out, color="steelblue", linewidth=2, label="$V_{out} = 5.0 \\times R_2 / (1000 + R_2)$")

# Add reference lines at 50% (V_in / 2) and asymptotic behavior
ax.axhline(V_in / 2, color="coral", linestyle="--", linewidth=1, alpha=0.7, label=f"Half V_in ({V_in/2:.1f}V)")
ax.axhline(V_in, color="green", linestyle=":", linewidth=1, alpha=0.7, label=f"V_in ({V_in}V)")
ax.axvline(R1, color="purple", linestyle="--", linewidth=1, alpha=0.7, label=f"R$_1$ = {R1} Ω")

# Annotate key points
midpoint_idx = np.argmin(np.abs(V_out - V_in / 2))
ax.annotate(
    f"50% at R$_2$ = {R2[midpoint_idx]:.0f}Ω",
    xy=(R2[midpoint_idx], V_out[midpoint_idx]),
    xytext=(R2[midpoint_idx] + 1500, V_out[midpoint_idx] - 0.3),
    arrowprops={"arrowstyle": "->", "color": "black", "lw": 0.8},
    fontsize=9
)

ax.set_xlabel("Load Resistor $R_2$ (Ω)", fontsize=11)
ax.set_ylabel("Output Voltage $V_{out}$ (V)", fontsize=11)
ax.set_title("Resistive Voltage Divider: Output Voltage vs Load Resistance", fontsize=12, fontweight="bold")
ax.legend(loc="lower right", fontsize=9)
ax.grid(True, alpha=0.3)
ax.set_xlim(0, 10000)
ax.set_ylim(0, 5.5)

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
#    - `matplotlib.axes.Axes.axvline` / `matplotlib.pyplot.axvline`
#    - `matplotlib.axes.Axes.annotate` / `matplotlib.pyplot.annotate`
#    - `matplotlib.axes.Axes.set_title` / `matplotlib.pyplot.title`
#    - `matplotlib.axes.Axes.set_xlabel` / `matplotlib.pyplot.xlabel`
#    - `matplotlib.axes.Axes.set_ylabel` / `matplotlib.pyplot.ylabel`
#    - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
#    - `matplotlib.axes.Axes.grid` / `matplotlib.pyplot.grid`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner
