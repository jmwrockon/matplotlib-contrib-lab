"""Voltage divider sweep.

This example shows how the output voltage of a two-resistor voltage divider
changes as the lower resistor is swept over a wide range. It is useful for
visualizing how resistor selection affects the fraction of source voltage
seen at the output.
"""

import matplotlib.pyplot as plt
import numpy as np

vin = 5.0
r1 = 1000.0
r2 = np.linspace(0, 10000, 200)
v_out = vin * r2 / (r1 + r2)

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(r2, v_out, label=r"$V_{out} = V_{in}\frac{R_2}{R_1 + R_2}$")
ax.axhline(vin / 2, color="gray", linestyle="dashed", linewidth=1.5,
           label="Half of input voltage")
ax.annotate("Midpoint", xy=(1000, 2.5), xytext=(2500, 3.0),
            arrowprops=dict(arrowstyle="->"))
ax.set_title("Voltage Divider Output vs. Lower Resistor Value")
ax.set_xlabel(r"Lower Resistor $R_2$ (Ohms)")
ax.set_ylabel(r"Output Voltage $V_{out}$ (V)")
ax.set_xlim(0, 10000)
ax.set_ylim(0, 5.2)
ax.legend()
ax.grid(True, alpha=0.3)

plt.show()