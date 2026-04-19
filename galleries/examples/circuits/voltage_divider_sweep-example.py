"""
=====================================
Voltage Divider Sweep: Output Voltage
=====================================

This example shows how the output voltage of a voltage divider varies as the
lower resistor is swept across a range of values. It demonstrates how component
selection affects the circuit gain and the transition between low- and
high-impedance operation.
"""

import matplotlib.pyplot as plt
import numpy as np

R_in = 10_000.0  # fixed top resistor in ohms
V_in = 5.0       # supply voltage in volts

R_out = np.linspace(1_000.0, 100_000.0, 200)
V_out = V_in * R_out / (R_in + R_out)
gain = V_out / V_in

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(R_out / 1_000.0, V_out, color="tab:blue", linewidth=1.8, label="$V_{out}$")
ax.plot(R_out / 1_000.0, gain, color="tab:orange", linewidth=1.8, label="Gain")

ax.set_xlabel("Lower resistor $R_2$ (k$\\Omega$)")
ax.set_ylabel("Voltage / Gain")
ax.set_title("Voltage Divider Sweep: $V_{out}=V_{in}\\frac{R_2}{R_1+R_2}$")
ax.grid(True, alpha=0.3)
ax.legend(loc="lower right")
ax.set_xlim(R_out[0] / 1_000.0, R_out[-1] / 1_000.0)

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
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.set_xlabel`
#    - `matplotlib.axes.Axes.set_ylabel`
#    - `matplotlib.axes.Axes.set_title`
#    - `matplotlib.axes.Axes.legend`
#    - `matplotlib.axes.Axes.grid`
#
# .. tags::
#
#    plot-type: line
#    level: beginner