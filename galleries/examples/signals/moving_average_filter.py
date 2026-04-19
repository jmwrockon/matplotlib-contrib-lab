"""
===========================================
Moving Average Filter for Noisy Signal
===========================================

A noisy sine wave is smoothed using a simple convolution-based
moving average filter. This example shows how the filtered result
retains the underlying signal shape while reducing high-frequency noise.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate time axis
t = np.linspace(0, 2, 400)

# Generate noisy signal
rng = np.random.default_rng(1234)
y = np.sin(2 * np.pi * t) + rng.normal(0, 0.3, t.size)

# Apply moving average filter
window = 20
smooth = np.convolve(y, np.ones(window) / window, mode="same")

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(t, y, label="Noisy signal", alpha=0.5)
ax.plot(t, smooth, label="Smoothed signal", linewidth=2)

ax.set(
    title="Moving Average Filter for Noisy Sine Wave",
    xlabel="Time (s)",
    ylabel="Amplitude"
)
ax.legend(loc="upper right")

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
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.set`
#    - `matplotlib.axes.Axes.legend`
#
# .. tags::
#
#    plot-type: line
#    level: beginner