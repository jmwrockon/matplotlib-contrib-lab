"""Moving-average filter applied to a noisy sinusoidal signal.

Demonstrates how a simple moving-average filter smooths a sine wave
corrupted by Gaussian noise, a common pre-processing step in sensor
data pipelines and digital signal processing.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate a noisy sine wave and its smoothed version.
# t: 400 evenly spaced time points from 0 to 2 seconds.
# y: clean sine wave plus Gaussian noise (std=0.3).
# smooth: moving average over a 20-sample window using convolution.

rng = np.random.default_rng(seed=42)
t = np.linspace(0, 2, 400)
y = np.sin(2 * np.pi * t) + rng.normal(0, 0.3, t.size)
smooth = np.convolve(y, np.ones(20) / 20, mode="same")

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(t, y, color="steelblue", alpha=0.5, linewidth=0.8, label="Noisy signal")
ax.plot(t, smooth, color="tomato", linewidth=2, label="Moving average (window=20)")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Amplitude")
ax.set_title("Moving-Average Filter on a Noisy Sine Wave")
ax.legend()
plt.tight_layout()
plt.show()
