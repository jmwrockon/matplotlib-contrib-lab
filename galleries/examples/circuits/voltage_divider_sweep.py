"""
=================================
Voltage Divider Sweep
=================================

This example shows how the divider output voltage changes as R2 is swept
from 0 ohms to a large value while Vin and R1 are fixed. Engineers can use
this curve to choose resistor values that meet a target output range.
"""

import matplotlib.pyplot as plt
import numpy as np

# --- Your plotting code here (15-30 lines) ---
# Use plt.subplots(), ax.plot(), ax.set(), etc.
# Generate data with numpy (linspace, random, exp, sin, etc.)
vin = 5.0
r1 = 10_000.0
r2 = np.linspace(0.0, 1_000_000.0, 800)
vout = vin * r2 / (r1 + r2)

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(r2, vout, color="steelblue", linewidth=2.0, label="Vout")
ax.axhline(vin, color="gray", linestyle=":", linewidth=1.0, label="Vin")
ax.set(
    title="Voltage Divider Output vs Swept R2",
    xlabel="R2 (ohms)",
    ylabel="Output Voltage (V)",
    xlim=(0, 1_000_000),
    ylim=(0, vin * 1.05),
)
ax.grid(True, alpha=0.3)
ax.legend(loc="lower right")
fig.tight_layout()

plt.show()
