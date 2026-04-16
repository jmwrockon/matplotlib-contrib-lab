"""
Demonstrate a simple moving-average filter on a noisy signal.

This example creates a noisy sine wave, applies a moving-average
filter, and plots both the original and smoothed signals.
"""

import numpy as np
import matplotlib.pyplot as plt


# Generate a noisy signal
x = np.linspace(0, 4 * np.pi, 300)
signal = np.sin(x)
rng = np.random.default_rng(1050)
noisy_signal = signal + rng.normal(0, 0.3, size=x.size)

# Apply moving-average filter
window_size = 15
kernel = np.ones(window_size) / window_size
smoothed_signal = np.convolve(noisy_signal, kernel, mode="same")

# Plot the results
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, noisy_signal, label="Noisy signal", alpha=0.6)
ax.plot(x, smoothed_signal, label="Moving-average filtered", linewidth=2)

ax.set_title("Moving-Average Filter on a Noisy Signal")
ax.set_xlabel("x")
ax.set_ylabel("Signal amplitude")
ax.legend()

plt.show()