"""Voltage Divider Sweep.

Shows how the output voltage of a two-resistor voltage divider changes
as the second resistor R2 sweeps from 0 to a large value, with R1 fixed.
The output approaches the supply voltage as R2 grows much larger than R1.
"""

import matplotlib.pyplot as plt
import numpy as np

# Data generation
R2 = np.linspace(0, 10000, 200)
V_out = 5.0 * R2 / (1000 + R2)

# Plot
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(R2, V_out, color='tab:blue', linewidth=2)
ax.axhline(5.0, color='red', linestyle='--', label='Supply voltage (5V)')
ax.set_xlabel('R2 (Ω)')
ax.set_ylabel('V_out (V)')
ax.set_title('Voltage Divider Sweep')
ax.legend()
ax.grid(True)
plt.tight_layout()
plt.show()