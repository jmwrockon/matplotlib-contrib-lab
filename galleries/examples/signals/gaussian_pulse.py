"""
Gaussian pulse widths.

This example shows how Gaussian pulses change shape as the width parameter
sigma changes. Narrower pulses are taller and more concentrated, while
wider pulses spread out over time.
"""

import numpy as np
import matplotlib.pyplot as plt


t = np.linspace(-5, 5, 500)
sigmas = [0.5, 1.0, 1.5, 2.0]

fig, ax = plt.subplots(figsize=(8, 5))

for sigma in sigmas:
    y = np.exp(-(t*2) / (2 * sigma*2))
    ax.plot(t, y, label=f"σ = {sigma}")

ax.set_title("Gaussian Pulse Widths")
ax.set_xlabel("Time")
ax.set_ylabel("Amplitude")
ax.legend()

plt.show()