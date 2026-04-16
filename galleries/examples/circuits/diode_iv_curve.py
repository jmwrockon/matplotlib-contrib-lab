"""
Diode I–V characteristic
=========================

Plot the diode current vs voltage using the Shockley equation
I(V) = I_s*(exp(V/(n*V_T)) - 1). Current magnitude is shown on a
logarithmic vertical axis so the exponential "knee" near ~0.6 V is clear.
"""

import numpy as np
import matplotlib.pyplot as plt

I_s = 1e-12
n = 1.0
V_T = 25.85e-3
V = np.linspace(-0.5, 0.8, 500)
I = I_s * (np.exp(V / (n * V_T)) - 1.0)
I_plot = np.maximum(np.abs(I), 1e-15)

fig, ax = plt.subplots()
ax.plot(V, I_plot)
ax.set_yscale('log')
ax.set_xlabel('Voltage across diode (V)')
ax.set_ylabel('Current |I| (A)')
ax.set_title('Diode I–V characteristic (Shockley equation)')
ax.grid(True)

if __name__ == '__main__':
    plt.show()
