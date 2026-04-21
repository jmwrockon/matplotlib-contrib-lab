"""
=================================
Diode I-V Curve
=================================

Plot of diode current versus applied voltage using the Shockley
diode equation. Demonstrates the exponential rise in forward bias
and the small reverse saturation current; a semilog trace highlights
orders-of-magnitude variation.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate voltages and diode equation parameters
V = np.linspace(-0.5, 0.8, 500)
Is = 1e-12               # reverse saturation current (A)
q = 1.602176634e-19      # electron charge (C)
k = 1.380649e-23        # Boltzmann constant (J/K)
T = 300.0                # temperature (K)
n = 1.7                 # ideality factor (typical)
Vt = k * T / q          # thermal voltage (~25.85 mV at 300 K)

# Shockley diode equation
I = Is * (np.exp(V / (n * Vt)) - 1)

# Prepare forward-only current for semilog plotting (ignore negative currents)
I_forward = I.copy()
I_forward[I_forward <= 0] = np.nan

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(V, I, color="#457b9d", linewidth=1.5, label="I (linear)")
ax.semilogy(V, I_forward, color="#e63946", linestyle="--", linewidth=1.2,
            label="I (semilog, forward)")
ax.axvline(0.0, color="gray", linestyle=":", linewidth=0.8)

ax.set_xlabel("Voltage (V)")
ax.set_ylabel("Current (A)")
ax.set_title("Diode I–V Characteristic (Shockley equation)")
ax.legend(loc="upper left", fontsize=9)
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
#    - `matplotlib.axes.Axes.semilogy` / `matplotlib.pyplot.semilogy`
#    - `matplotlib.axes.Axes.axvline`
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.pyplot.tight_layout`
#
# .. tags::
#
#    plot-type: line
#    level: beginner
