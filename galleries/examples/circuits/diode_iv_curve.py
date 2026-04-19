"""Diode I-V Curve.

Demonstrates the exponential current-voltage relationship of an ideal
pn-junction diode. The characteristic 'knee' near 0.6 V forward bias
is a key concept in electronics and circuit design.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate voltage sweep and compute diode current using Shockley equation.
# I = I_s * (exp(V / V_T) - 1), where I_s=1e-12 A, V_T=0.026 V (room temp).
V = np.linspace(-0.1, 0.7, 500)
I = 1e-12 * (np.exp(V / 0.026) - 1)

fig, ax = plt.subplots()
ax.plot(V, I * 1000, color='steelblue', linewidth=2)

# Add a horizontal line at zero and annotate the knee voltage.
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.axvline(0.6, color='red', linewidth=1, linestyle='--', label='Knee (~0.6 V)')
ax.annotate('Knee', xy=(0.6, 5), xytext=(0.45, 8),
            arrowprops=dict(arrowstyle='->', color='red'), color='red')

ax.set_xlabel('Voltage (V)')
ax.set_ylabel('Current (mA)')
ax.set_title('Diode I-V Characteristic')
ax.legend()
ax.set_ylim(-0.5, 15)
plt.tight_layout()

plt.show()