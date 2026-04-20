"""
================================
Moving-Average Filter of a Noisy Signal
================================

Demonstrates how a moving-average filter smooths a noisy sine wave.
This technique is commonly used in sensor signal processing to reduce
random noise while preserving the underlying signal shape.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate a noisy sine wave and apply a moving-average filter.
# The clean signal is a sine wave; noise is added with np.random.
# The smoothed signal uses np.convolve with a uniform kernel.

rng = np.random.default_rng(seed=1910)

t = np.linspace(0, 2, 400)
y = np.sin(2 * np.pi * t) + rng.normal(0, 0.3, t.size)
smooth = np.convolve(y, np.ones(20) / 20, 'same')

fig, ax = plt.subplots(figsize=(9, 5))

ax.plot(t, y, color='steelblue', alpha=0.5, linewidth=1, label='Noisy signal')
ax.plot(t, smooth, color='red', linewidth=2, label='Moving average (window=20)')

ax.set_xlabel('Time (s)')
ax.set_ylabel('Amplitude')
ax.set_title('Moving-Average Filter of a Noisy Sine Wave')
ax.legend()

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
#    - `matplotlib.axes.Axes.set_xlabel` / `matplotlib.axes.Axes.set_ylabel`
#    - `matplotlib.axes.Axes.legend`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner