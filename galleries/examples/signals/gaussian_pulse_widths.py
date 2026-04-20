"""Gaussian Pulse Widths.

Demonstrates a family of Gaussian pulses with different widths (sigma),
as used to model laser or fiber-optic signals in engineering applications.
"""

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(-5, 5, 500)
sigmas = [0.5, 1.0, 2.0]

fig, ax = plt.subplots()
for sigma in sigmas:
    y = np.exp(-t**2 / (2 * sigma**2))
    ax.plot(t, y, label=f'sigma={sigma}')
    ax.fill_between(t, y, alpha=0.1)

ax.set_title('Gaussian Pulse Widths')
ax.set_xlabel('Time')
ax.set_ylabel('Amplitude')
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
