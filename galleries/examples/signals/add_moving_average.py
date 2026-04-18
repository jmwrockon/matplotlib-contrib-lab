"""Short title describing your example.

One to three sentences describing what this example demonstrates
and why it is useful for engineers.
"""

import matplotlib.pyplot as plt
import numpy as np

# --- Your plotting code here (15-30 lines) ---
# Use plt.subplots(), ax.plot(), ax.set(), etc.
# Generate data with numpy (linspace, random, exp, sin, etc.)

plt.show()


"""
=====================================
Moving Average Smoothing of Noisy Signal
=====================================

Demonstrates smoothing a noisy periodic signal using a simple moving
average filter. Useful for basic sensor-data denoising and trend
visualization.
"""
# Generate a noisy sinusoid and apply a simple moving-average filter
t = np.linspace(0, 10, 1000)
rng = np.random.default_rng(0)
freq = 1.5
clean = np.sin(2 * np.pi * freq * t)
noise = rng.normal(scale=0.5, size=t.shape)
noisy = clean + noise

window = 25  # smoothing window (samples)
kernel = np.ones(window) / window
smoothed = np.convolve(noisy, kernel, mode='same')

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(t, noisy, color="0.7", linewidth=0.8, label="Noisy signal")
ax.plot(t, smoothed, color="steelblue", linewidth=1.8, label=f"Moving average (w={window})")
ax.plot(t, clean, "--", color="coral", linewidth=1.0, label="Clean signal")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Amplitude")
ax.set_title("Moving Average Smoothing of a Noisy Signal")
ax.legend(loc="upper right")
ax.set_xlim(0, 10)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods and modules is shown:
#
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.pyplot.tight_layout`
#    - `matplotlib.pyplot.show`
#
# .. tags::
#
#    plot-type: line
#    level: beginner
