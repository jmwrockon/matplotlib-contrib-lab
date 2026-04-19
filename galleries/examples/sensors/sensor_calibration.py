"""Sensor Calibration Comparison.

This example demonstrates how to generate synthetic temperature sensor data
and compare calibration characteristics between two sensors. Useful for
understanding sensor accuracy and drift in measurement systems.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate synthetic sensor data
rng = np.random.default_rng(seed=42)
time = np.linspace(0, 10, 200)
sensor_a = 20 + 0.5*np.sin(2*np.pi*0.05*time) + 0.005*time + 0.2*rng.normal(size=200)
sensor_b = 50 + 1.0*np.sin(2*np.pi*0.02*time + 0.7) + 0.01*time + 0.4*rng.normal(size=200)

# Compute metrics
differences = sensor_a - sensor_b
correlation = np.corrcoef(sensor_a, sensor_b)[0, 1]

# Create 2x2 grid and plot
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))
ax1.plot(time, sensor_a, label='Sensor A', alpha=0.8)
ax1.plot(time, sensor_b, label='Sensor B', alpha=0.8)
ax1.set(xlabel='Time (seconds)', ylabel='Temperature (°C)', title='Sensor Readings')
ax1.legend()
ax1.grid(True, alpha=0.3)

ax2.scatter(time, sensor_a, color='blue', s=4, alpha=0.6, label='Sensor A')
ax2.scatter(time, sensor_b, color='orange', s=4, alpha=0.6, label='Sensor B')
ax2.set(xlabel='Time (seconds)', ylabel='Temperature (°C)', title='Comparison')
ax2.legend()
ax2.grid(True, alpha=0.3)

ax3.hist(sensor_a, bins=30, alpha=0.5, color='blue', label='Sensor A')
ax3.hist(sensor_b, bins=30, alpha=0.5, color='orange', label='Sensor B')
ax3.set(xlabel='Temperature (°C)', ylabel='Frequency', title='Distribution')
ax3.legend()

ax4.axis('off')
metrics_str = f"Mean Diff: {np.mean(differences):.3f}°C\nStd Dev: {np.std(differences):.3f}°C\nCorr: {correlation:.4f}"
ax4.text(0.5, 0.5, metrics_str, ha='center', va='center', fontsize=11, fontfamily='monospace',
         bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.7))

fig.suptitle('Sensor Calibration Analysis', fontsize=14, fontweight='bold')
fig.tight_layout()

plt.show()

