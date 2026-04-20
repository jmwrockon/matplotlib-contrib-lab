"""
=====================================
Diode I-V Characteristic Curve
=====================================

This example plots the current-voltage (I-V) characteristic curve for a
semiconductor diode using the Shockley diode equation. The curve shows
the exponential relationship between diode current and applied voltage,
demonstrating the nonlinear behavior of diodes in electronic circuits.
"""

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

# Diode parameters
I_s = 1e-12  # Saturation current (A)
n = 1.0      # Ideality factor
V_t = 0.025  # Thermal voltage (V) at room temperature
V = np.linspace(-0.5, 0.7, 1000)  # Voltage range (V)

# Shockley diode equation
I = I_s * (np.exp(V / (n * V_t)) - 1)

# Create the plot
fig, ax = plt.subplots(figsize=(8, 6))
ax.plot(V, I * 1e3, color='darkblue', linewidth=2, label='Diode I-V curve')
ax.axhline(0, color='black', linewidth=0.8, linestyle='--', alpha=0.5)
ax.axvline(0, color='black', linewidth=0.8, linestyle='--', alpha=0.5)

ax.set_xlabel('Voltage (V)')
ax.set_ylabel('Current (mA)')
ax.set_title('Diode I-V Characteristic Curve')
ax.set_xlim(-0.5, 0.7)
ax.set_ylim(-1, 50)
ax.grid(True, alpha=0.3)
ax.legend()

plt.tight_layout()
if mpl.get_backend().lower() == "agg":
    # Avoid show() warnings in non-interactive test backends.
    plt.close(fig)
else:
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
#    - `matplotlib.axes.Axes.set_xlabel` / `matplotlib.pyplot.xlabel`
#    - `matplotlib.axes.Axes.set_ylabel` / `matplotlib.pyplot.ylabel`
#    - `matplotlib.axes.Axes.set_title` / `matplotlib.pyplot.title`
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