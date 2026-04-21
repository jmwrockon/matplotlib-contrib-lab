"""Sensor Calibration with Uncertainty.

Demonstrates how to visualize sensor calibration data with a best-fit
line and a shaded uncertainty band using scatter, plot, and fill_between.
"""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=1522)

x = np.linspace(0, 10, 30)
y = 2 * x + 1 + rng.normal(0, 0.3, x.size)

coeffs = np.polyfit(x, y, 1)
slope, intercept = coeffs
y_fit = slope * x + intercept
residuals = y - y_fit
std = residuals.std()

fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(x, y, color='steelblue', label='Measured', zorder=3)
ax.plot(x, y_fit, color='coral', linewidth=2, label=f'Fit: y = {slope:.2f}x + {intercept:.2f}')
ax.fill_between(x, y_fit - std, y_fit + std, alpha=0.2, color='coral', label='±1σ uncertainty')
ax.set_xlabel('True Value')
ax.set_ylabel('Measured Value')
ax.set_title('Sensor Calibration with Uncertainty Band')
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
