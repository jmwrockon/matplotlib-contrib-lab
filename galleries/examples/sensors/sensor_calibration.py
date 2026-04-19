"""Sensor Calibration Comparison.

This example demonstrates how to generate synthetic temperature sensor data
and compare calibration characteristics between two sensors using visualization
and statistical metrics. Useful for understanding sensor accuracy and drift.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate synthetic sensor data
rng = np.random.default_rng(seed=42)
time = np.linspace(0, 10, 200)
sensor_a = 20 + 0.5*np.sin(2*np.pi*0.05*time) + 0.005*time + 0.2*rng.normal(size=200)
sensor_b = 50 + 1.0*np.sin(2*np.pi*0.02*time + 0.7) + 0.01*time + 0.4*rng.normal(size=200)

# Compute calibration metrics
valid_mask = ~(np.isnan(sensor_a) | np.isnan(sensor_b))
differences = sensor_a[valid_mask] - sensor_b[valid_mask]
correlation = np.corrcoef(sensor_a[valid_mask], sensor_b[valid_mask])[0, 1]

# Create 2x2 grid visualization
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))

# Line plot
ax1.plot(time, sensor_a, label='Sensor A', alpha=0.8, linewidth=1.5)
ax1.plot(time, sensor_b, label='Sensor B', alpha=0.8, linewidth=1.5)
ax1.set_xlabel('Time (seconds)')
ax1.set_ylabel('Temperature (°C)')
ax1.set_title('Sensor Readings Over Time')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Scatter plot
ax2.scatter(time, sensor_a, color='blue', s=4, alpha=0.6, label='Sensor A')
ax2.scatter(time, sensor_b, color='orange', s=4, alpha=0.6, label='Sensor B')
ax2.set_xlabel('Time (seconds)')
ax2.set_ylabel('Temperature (°C)')
ax2.set_title('Scatter Plot: Sensor Comparison')
ax2.legend()
ax2.grid(True, alpha=0.3)

# Histogram
ax3.hist(sensor_a, bins=30, alpha=0.5, color='blue', label='Sensor A')
ax3.hist(sensor_b, bins=30, alpha=0.5, color='orange', label='Sensor B')
ax3.set_xlabel('Temperature (°C)')
ax3.set_ylabel('Frequency')
ax3.set_title('Histogram: Temperature Distribution')
ax3.legend()
ax3.grid(True, alpha=0.3)

# Calibration metrics summary
ax4.axis('off')
metrics_text = (
    f"Calibration Metrics\n{'='*30}\n"
    f"Mean Diff (A-B): {np.mean(differences):.3f}°C\n"
    f"Std Dev Diff: {np.std(differences):.3f}°C\n"
    f"Max Diff: {np.max(np.abs(differences)):.3f}°C\n"
    f"Correlation: {correlation:.4f}"
)
ax4.text(0.1, 0.5, metrics_text, transform=ax4.transAxes, fontsize=11,
         fontfamily='monospace', bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.7))

fig.suptitle('Sensor Calibration Analysis', fontsize=14, fontweight='bold')
fig.tight_layout()

plt.show()
