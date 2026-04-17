"""Moving-Average Filter Applied to a Noisy Sine Wave.

Demonstrates how a simple moving-average filter smooths a noisy signal,
a common preprocessing step in sensor data analysis and signal processing.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate time array and clean sine wave, then add random noise
rng = np.random.default_rng(seed=42)
t = np.linspace(0, 2, 400)
y = np.sin(2 * np.pi * t) + rng.normal(0, 0.3, t.size)

# Apply moving-average filter using convolution
smooth = np.convolve(y, np.ones(20) / 20, 'same')

# Plot noisy signal and smoothed version
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(t, y, color='tab:blue', alpha=0.5, label='Noisy signal')
ax.plot(t, smooth, color='tab:orange', linewidth=2, label='Moving average (window=20)')
ax.set_xlabel('Time (s)')
ax.set_ylabel('Amplitude')
ax.set_title('Moving-Average Filter on a Noisy Sine Wave')
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()