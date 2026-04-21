"""
=======================================
Diode I-V Curve from Shockley Equation
=======================================

The diode current-voltage relationship is nonlinear and grows rapidly
in forward bias. This example plots a practical I-V curve using the
Shockley equation, which is useful when analyzing rectifier behavior.
"""

import matplotlib.pyplot as plt
import numpy as np

voltage = np.linspace(-0.2, 0.8, 700)

is_ = 1e-12          # Reverse saturation current (A)
n = 1.8              # Ideality factor
vt = 0.02585         # Thermal voltage at room temperature (V)

exponent = np.clip(voltage / (n * vt), -100, 100)
current = is_ * (np.exp(exponent) - 1)
current_ma = 1e3 * current

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(voltage, current_ma, color="teal", linewidth=1.8, label="Shockley model")
ax.axhline(0, color="0.35", linewidth=0.8)
ax.axvline(0, color="0.35", linewidth=0.8)

ax.set_xlabel("Diode voltage $V_D$ (V)")
ax.set_ylabel("Diode current $I_D$ (mA)")
ax.set_title("Diode I-V Characteristic")
ax.set_xlim(-0.2, 0.8)
ax.set_ylim(-0.002, 20)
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
#    - `matplotlib.axes.Axes.axvline` / `matplotlib.pyplot.axvline`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner