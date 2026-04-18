"""
================================
Voltage Divider Sweep
================================

A voltage divider is a fundamental circuit that produces an output voltage
proportional to the input voltage and the ratio of load resistance to total
resistance. This example sweeps the load resistor to visualize the output
voltage response and identify the source impedance effect.
"""

import matplotlib.pyplot as plt
import numpy as np

# Circuit parameters
V_in = 5.0            # Input voltage (V)
R1 = 1000.0           # Series resistor (Ω)
R2_values = np.linspace(10, 10000, 500)  # Load resistor sweep (10 Ω to 10 kΩ)

# Voltage divider equation: V_out = V_in * R2 / (R1 + R2)
V_out = V_in * R2_values / (R1 + R2_values)

# Ideal case (no loading effect): V_out = 2.5V when R1 = R2 = 1kΩ
R2_ideal = 1000.0
V_out_ideal = V_in * R2_ideal / (R1 + R2_ideal)

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(R2_values / 1000, V_out, color="steelblue", linewidth=1.5, label="Actual V_out")
ax.axhline(y=V_out_ideal, color="coral", linestyle="--", linewidth=1.0, label=f"Ideal (R₁ = R₂ = 1 kΩ)")

ax.set_xlabel("Load Resistance R₂ (kΩ)")
ax.set_ylabel("Output Voltage (V)")
ax.set_title("Voltage Divider: $V_{out} = V_{in} \\cdot \\frac{R_2}{R_1 + R_2}$")
ax.legend(loc="lower right")
ax.set_ylim(0, 5.5)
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
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.axhline` / `matplotlib.pyplot.axhline`
#    - `matplotlib.axes.Axes.set_xlabel` / `matplotlib.axes.Axes.set_ylabel`
#    - `matplotlib.axes.Axes.set_title`
#    - `matplotlib.axes.Axes.legend`
#    - `matplotlib.axes.Axes.grid`
#    - `matplotlib.pyplot.tight_layout`
#    - `numpy.linspace`
#
# .. tags::
#
#    plot-type: line
#    level: beginner

