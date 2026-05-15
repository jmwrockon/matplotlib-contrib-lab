"""Gaussian pulse width comparison.

This example visualizes how the width parameter sigma affects the shape
of a Gaussian pulse, a common model for short-duration signals in optics
and communications. Narrow pulses have high peak amplitude and decay
quickly, while wider pulses spread energy over a longer time window.
"""

import numpy as np
import matplotlib.pyplot as plt

# Time axis for evaluating the pulses
t = np.linspace(-5, 5, 500)

# Choose several pulse widths (standard deviations)
sigmas = [0.5, 1.0, 2.0, 3.0]

fig, ax = plt.subplots(figsize=(8, 4))

for sigma in sigmas:
    y = np.exp(-t**2 / (2 * sigma**2))
    ax.plot(t, y, label=f"$\\sigma = {sigma}$")

# Axis labels and title
ax.set_xlabel("Time (s)")
ax.set_ylabel("Amplitude")
ax.set_title("Gaussian Pulses with Different Widths")

# Add legend
ax.legend()

# Grid for readability
ax.grid(True, linestyle="--", alpha=0.5)

plt.show()
