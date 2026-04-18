"""Voltage Divider Sweep

This example demonstrates how the output voltage of a two-resistor voltage divider
changes as one resistor (R2) is swept from 0 to 10 kΩ. Engineers use this to
understand load sensitivity and potentiometer adjustments.
"""

import matplotlib.pyplot as plt
import numpy as np


# Intent: Generate the sweep data for R2 and compute V_out

# R2 ranges from 0 to 10,000 ohms (200 points for a smooth curve)
R2 = np.linspace(0, 10000, 200)

# Fixed R1 = 1 kΩ, input voltage = 5.0 V
# Standard voltage divider formula: V_out = V_in * R2 / (R1 + R2)
V_out = 5.0 * R2 / (1000 + R2)


# Intent: Create the plot with proper labels, title, and annotations

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(R2, V_out, linewidth=2, color='blue', label='V_out')

# Highlight the knee region and add reference lines
ax.axhline(2.5, color='gray', linestyle='--', alpha=0.7, label='Midpoint (2.5 V)')
ax.axvline(1000, color='gray', linestyle=':', alpha=0.7, label='R2 = R1 (1 kΩ)')

# Annotate the point where R2 = R1
ax.annotate('R2 = R1 → V_out = 2.5 V',
            xy=(1000, 2.5),
            xytext=(3000, 3.5),
            arrowprops=dict(arrowstyle='->', color='red'),
            fontsize=10)


# Intent: Set labels, title, legend, and grid for clarity

ax.set_xlabel('R2 (Ω)', fontsize=12)
ax.set_ylabel('V_out (V)', fontsize=12)
ax.set_title('Voltage Divider Output vs. Swept Resistor R2', fontsize=14)
ax.legend(loc='lower right')
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()