"""
===============================
Gaussian Signal Pulse Widths
===============================

A Gaussian pulse is a fundamental signal in signal processing and communications
engineering. This example demonstrates how the width parameter (sigma) controls
the pulse width and bandwidth of a Gaussian signal, essential for understanding
signal dispersion and shaping in practical applications.
"""

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(-5, 5, 500)
sigmas = [0.5, 1.0, 2.0]

fig, ax = plt.subplots(figsize=(8, 4))

colors = ["steelblue", "coral", "mediumseagreen"]

for sigma, color in zip(sigmas, colors):
    y = np.exp(-t**2 / (2*sigma**2))
    ax.plot(t, y, color=color, linewidth=1.5, label=f"σ = {sigma}")
    ax.fill_between(t, 0, y, alpha=0.15, color=color)

ax.set_xlabel("Time (s)")
ax.set_ylabel("Amplitude")
ax.set_title("Gaussian Pulse: $e^{-t^2 / (2\\sigma^2)}$")
ax.legend(loc="upper right")
ax.grid(True, alpha=0.3)
ax.set_xlim(-5, 5)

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
#    - `matplotlib.axes.Axes.fill_between` / `matplotlib.pyplot.fill_between`
#    - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner