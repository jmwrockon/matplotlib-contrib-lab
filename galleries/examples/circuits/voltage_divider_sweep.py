"""
========================================
Voltage Divider Sweep
========================================

The output voltage of a resistive voltage divider depends on the ratio
of the load resistance R2 to the series resistance R1. This example plots
how V_out changes as R2 varies, illustrating the nonlinear response and
the critical point where V_out reaches half the supply voltage.
"""

import matplotlib.pyplot as plt
import numpy as np

# Define the resistance range and parameters
R1 = 1000  # series resistance in ohms (fixed)
V_in = 5.0  # input voltage in volts
R2 = np.linspace(0, 10000, 200)  # load resistance in ohms (swept)

# Calculate output voltage: V_out = V_in * R2 / (R1 + R2)
V_out = V_in * R2 / (R1 + R2)

fig, ax = plt.subplots(figsize=(8, 5))

# Plot the voltage divider curve
ax.plot(R2, V_out, color="#457b9d", linewidth=2.0, label="$V_{out}$")

# Add horizontal reference line at half supply voltage
V_half = V_in / 2
ax.axhline(y=V_half, color="gray", linestyle="--", linewidth=0.8,
           label=f"Half Supply = {V_half} V")

# Find and annotate the point where V_out = V_half
# Solving V_half = V_in * R2 / (R1 + R2) gives R2 = R1
R2_half = R1
V_out_half = V_in * R2_half / (R1 + R2_half)
ax.annotate(f"V_out = {V_out_half:.2f} V\nat R2 = {R2_half} Ω",
            xy=(R2_half, V_out_half), xytext=(R2_half + 2000, V_out_half + 0.3),
            arrowprops=dict(arrowstyle="->", color="red", lw=1),
            fontsize=9, ha="left", bbox=dict(boxstyle="round,pad=0.3",
                                              facecolor="yellow", alpha=0.7))

ax.set_xlabel("Load Resistance R2 (Ω)")
ax.set_ylabel("Output Voltage $V_{out}$ (V)")
ax.set_title(f"Voltage Divider: $V_{{out}} = V_{{in}} \\cdot \\frac{{R_2}}{{R_1 + R_2}}$ "
             f"(R1 = {R1} Ω, $V_{{in}}$ = {V_in} V)")
ax.legend(loc="lower right", fontsize=9)
ax.set_xlim(0, 10000)
ax.set_ylim(0, V_in * 1.1)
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
#    - `matplotlib.axes.Axes.axhline`
#    - `matplotlib.axes.Axes.annotate`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner