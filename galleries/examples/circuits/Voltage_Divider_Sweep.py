"""
======================
Voltage Divider Sweep
======================

This example shows how the output voltage of a resistor divider changes
as the lower resistor is swept over a practical range. Multiple fixed
values of the upper resistor are compared on the same axes.
"""

import matplotlib.pyplot as plt
import numpy as np

vin = 5.0
r2 = np.linspace(100, 10000, 400)  # Ohms
r1_values = np.array([1000, 4700, 10000])  # Ohms

fig, ax = plt.subplots(figsize=(8, 4.5))
for r1 in r1_values:
    vout = vin * (r2 / (r1 + r2))
    ax.plot(r2 / 1000, vout, linewidth=1.4, label=fr"$R_1={r1/1000:.1f}\,\mathrm{{k\Omega}}$")

ax.set_xlabel(r"$R_2$ (k$\Omega$)")
ax.set_ylabel(r"$V_\mathrm{out}$ (V)")
ax.set_title(r"Voltage Divider: $V_\mathrm{out}=V_\mathrm{in}\frac{R_2}{R_1+R_2}$")
ax.set_ylim(0, 5.25)
ax.grid(True, alpha=0.3)
ax.legend(title="Fixed upper resistor")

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
#    - `matplotlib.axes.Axes.set_xlabel` / `matplotlib.pyplot.xlabel`
#    - `matplotlib.axes.Axes.set_ylabel` / `matplotlib.pyplot.ylabel`
#    - `matplotlib.axes.Axes.set_title` / `matplotlib.pyplot.title`
#    - `matplotlib.axes.Axes.set_ylim` / `matplotlib.pyplot.ylim`
#    - `matplotlib.axes.Axes.grid` / `matplotlib.pyplot.grid`
#    - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.pyplot.tight_layout`
#    - `matplotlib.pyplot.show`
#
# .. tags::
#
#    plot-type: line
#    level: beginner


