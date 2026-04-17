"""
================================
Gaussian Pulse Widths
================================

Gaussian pulses are fundamental in signal processing and optics, characterized
by their smooth, bell-shaped profile. This example plots Gaussian pulses with
different standard deviations (σ) and marks their full-width at half-maximum
(FWHM) to illustrate how σ controls the pulse width.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate time array
t = np.linspace(-5, 5, 1000)

# Standard deviations for different pulse widths
sigma1 = 1.0  # Wider pulse
sigma2 = 0.5  # Narrower pulse

# Gaussian pulse formula: exp(-t^2 / (2 * sigma^2))
pulse1 = np.exp(-t**2 / (2 * sigma1**2))
pulse2 = np.exp(-t**2 / (2 * sigma2**2))

# Calculate FWHM for each pulse: 2 * sqrt(2 * ln(2)) * sigma
fwhm1 = 2 * np.sqrt(2 * np.log(2)) * sigma1
fwhm2 = 2 * np.sqrt(2 * np.log(2)) * sigma2

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(t, pulse1, color="steelblue", linewidth=1.2, label=f"σ = {sigma1}, FWHM = {fwhm1:.2f}")
ax.plot(t, pulse2, color="coral", linewidth=1.2, label=f"σ = {sigma2}, FWHM = {fwhm2:.2f}")

# Mark FWHM boundaries for the first pulse
ax.axvline(-fwhm1/2, color="steelblue", linestyle="--", alpha=0.7)
ax.axvline(fwhm1/2, color="steelblue", linestyle="--", alpha=0.7)

# Mark FWHM boundaries for the second pulse
ax.axvline(-fwhm2/2, color="coral", linestyle="--", alpha=0.7)
ax.axvline(fwhm2/2, color="coral", linestyle="--", alpha=0.7)

ax.set_xlabel("Time (s)")
ax.set_ylabel("Amplitude")
ax.set_title("Gaussian Pulses: $e^{-t^2 / (2\\sigma^2)}$")
ax.legend(loc="upper right")
ax.set_xlim(-5, 5)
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
#    - `matplotlib.axes.Axes.axvline` / `matplotlib.pyplot.axvline`
#    - `matplotlib.axes.Axes.set_xlabel` / `matplotlib.pyplot.xlabel`
#    - `matplotlib.axes.Axes.set_ylabel` / `matplotlib.pyplot.ylabel`
#    - `matplotlib.axes.Axes.set_title` / `matplotlib.pyplot.title`
#    - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
#    - `matplotlib.axes.Axes.grid` / `matplotlib.pyplot.grid`
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.pyplot.tight_layout`
#
# .. tags::
#
#    plot-type: line
#    level: beginner