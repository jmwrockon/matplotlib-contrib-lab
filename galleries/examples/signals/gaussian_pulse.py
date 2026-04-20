
"""
Gaussian pulse widths.

This example shows how Gaussian pulses change shape as sigma varies.

References
----------
matplotlib.pyplot.plot
matplotlib.pyplot.legend

Tags
----
plot-type: line
level: beginner
"""


import numpy as np
import matplotlib.pyplot as plt

# Generate data
t = np.linspace(-5, 5, 500)
sigmas = [0.5, 1.0, 2.0]

# Plot pulses
for sigma in sigmas:
    y = np.exp(-t**2 / (2 * sigma**2))
    plt.plot(t, y, label=f"sigma = {sigma}")

plt.title("Gaussian Pulse Widths")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.legend()
plt.show()