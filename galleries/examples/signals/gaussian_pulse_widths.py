"""
=====================
Gaussian Pulse Widths
=====================

Gaussian pulses are widely used as simple signal models in optics and
communications. This example compares several pulse widths to show how
changing sigma affects bandwidth, dispersion sensitivity, and overall 
signal quality in laser and fiber-optic systems.
"""

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(-4.0, 4.0, 1200)
sigmas = [0.25, 0.5, 1.0]
colors = ["tab:blue", "tab:orange", "tab:green"]

fig, ax = plt.subplots(figsize=(8, 4.5))

for sigma, color in zip(sigmas, colors):
	pulse = np.exp(-(t ** 2) / (2 * sigma ** 2))
	ax.plot(t, pulse, color=color, linewidth=1.5, label=fr"$\sigma={sigma}$")

reference_sigma = 0.5
reference_pulse = np.exp(-(t ** 2) / (2 * reference_sigma ** 2))
ax.fill_between(t, 0, reference_pulse, color="tab:orange", alpha=0.12)

ax.set_xlabel("Time (a.u.)")
ax.set_ylabel("Amplitude")
ax.set_title("Gaussian Pulses with Different Width Parameters")
ax.set_xlim(-4, 4)
ax.set_ylim(0, 1.05)
ax.grid(True, alpha=0.3)
ax.legend(loc="upper right")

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