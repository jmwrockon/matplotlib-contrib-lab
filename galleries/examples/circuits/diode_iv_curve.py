"""
================================
Diode I-V Characteristic Curve
================================

Demonstrates the exponential current-voltage relationship of a
pn-junction diode, showing the forward bias "knee" near 0.6 V
and reverse bias cutoff region.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate voltage sweep from -0.1 V to 0.7 V
V = np.linspace(-0.1, 0.7, 500)

# Shockley diode equation: I = Is * (exp(V/Vt) - 1)
# Is = reverse saturation current, Vt = thermal voltage (26 mV at room temp)
Is = 1e-12
Vt = 0.026
I = Is * (np.exp(V / Vt) - 1)

# Plot the I-V curve
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(V, I * 1000, color='blue', linewidth=2, label='Diode current')
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.axvline(0, color='black', linewidth=0.8, linestyle='--')
ax.annotate('Forward bias knee\n~0.6 V', xy=(0.6, Is * (np.exp(0.6/Vt) - 1) * 1000),
            xytext=(0.4, 5), arrowprops=dict(arrowstyle='->'), fontsize=10)
ax.set_xlabel('Voltage (V)')
ax.set_ylabel('Current (mA)')
ax.set_title('Diode I-V Characteristic Curve')
ax.set_ylim(-0.5, 20)
ax.legend()
ax.grid(True)

plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.annotate`
#    - `matplotlib.axes.Axes.axhline`
#    - `matplotlib.axes.Axes.axvline`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner