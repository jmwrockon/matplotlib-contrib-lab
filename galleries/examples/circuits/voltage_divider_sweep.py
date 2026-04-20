"""
=========================================
Voltage Divider Sweep
=========================================

This example shows the output voltage of a simple two-resistor voltage
divider as the lower resistor R2 is swept over several decades. It
illustrates the dependence of V_out on resistor ratio and why a log
scale is useful for wide-ranging component sweeps.
"""

import matplotlib.pyplot as plt
import numpy as np

# Fixed parameters
v_in = 5.0      # input voltage (V)
r1 = 1_000.0    # fixed resistor R1 in ohms

# Sweep R2 over several decades and compute Vout
r2 = np.logspace(1, 6, 300)  # 10 Ω to 1 MΩ
v_out = v_in * r2 / (r1 + r2)

fig, ax = plt.subplots(figsize=(8, 5))
ax.semilogx(r2, v_out, color="#2a9d8f", linewidth=1.8, label=f"R1 = {int(r1)} Ω")

# Mark the point where R2 == R1 (voltage = Vin/2)
r_equal = r1
v_equal = v_in * r_equal / (r1 + r_equal)
ax.axvline(r_equal, color="#264653", linestyle=":", linewidth=0.9)
ax.plot(r_equal, v_equal, marker="o", color="#264653", markersize=5)
ax.text(r_equal * 1.05, v_equal, "R2 = R1 (V_out = V_in/2)", fontsize=8, va="center")

ax.set_xscale("log")
ax.set_xlabel("R2 (Ω)")
ax.set_ylabel("V_out (V)")
ax.set_title("Voltage Divider Sweep: $V_{out}=V_{in}\frac{R_2}{R_1+R_2}$")
ax.set_xlim(r2[0], r2[-1])
ax.set_ylim(0, v_in * 1.05)
ax.grid(True, which="both", axis="both", alpha=0.3)
ax.legend(loc="lower right", fontsize=9)

plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.axes.Axes.semilogx` / `matplotlib.pyplot.semilogx`
#    - `matplotlib.axes.Axes.plot`
#    - `matplotlib.axes.Axes.axvline`
#    - `matplotlib.axes.Axes.text`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner
