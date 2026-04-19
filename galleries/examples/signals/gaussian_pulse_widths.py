"""cd
Gaussian Pulse Widths

This example visualizes a family of Gaussian pulses with different standard deviations (sigma).
It demonstrates how pulse width affects signal spread, a key concept in signal processing and optics.

References
----------
- numpy.linspace
- numpy.exp
- matplotlib.pyplot.subplots
- Axes.plot
- Axes.set_title
- Axes.set_xlabel
- Axes.set_ylabel
- Axes.legend

Tags
----
plot-type: line
level: beginner
"""

import matplotlib.pyplot as plt
import numpy as np

# --- Generate time axis ---
t = np.linspace(-5, 5, 500)

# Different pulse widths
sigmas = [0.5, 1.0, 1.5, 2.0]

# --- Create figure ---
fig, ax = plt.subplots()

# --- Plot each Gaussian pulse ---
for sigma in sigmas:
    y = np.exp(-t**2 / (2 * sigma**2))
    ax.plot(t, y, label=f"sigma = {sigma}")

# --- Styling ---
ax.set_title("Gaussian Pulses with Different Widths")
ax.set_xlabel("Time (t)")
ax.set_ylabel("Amplitude")
ax.legend()
ax.grid(True)

plt.show()

