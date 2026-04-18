"""
===================
Diode I-V Curve Plot
===================

A diode I-V curve shows strong nonlinearity: tiny reverse leakage current
for negative voltage and exponential current rise in forward bias. This
example uses the Shockley diode equation and marks key operating regions.
"""

import matplotlib.pyplot as plt
import numpy as np

v = np.linspace(-0.4, 0.85, 700)
i_s = 2e-9       # saturation current (A)
n = 1.9          # ideality factor
v_t = 0.02585    # thermal voltage at room temp (V)

i = i_s * (np.exp(np.clip(v, -0.4, 0.85) / (n * v_t)) - 1.0)
i[v < 0] = -i_s  # approximate reverse leakage region
i_mA = 1e3 * i

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(v, i_mA, color="tab:blue", linewidth=1.8, label="Diode I-V")
ax.axhline(0.0, color="gray", linestyle="--", linewidth=1.0)

knee_v = 0.65
knee_i_mA = 1e3 * i_s * (np.exp(knee_v / (n * v_t)) - 1.0)
ax.annotate("Forward conduction knee", xy=(knee_v, knee_i_mA), xytext=(0.45, 12),
            arrowprops=dict(arrowstyle="->", color="black"), fontsize=9)
ax.annotate("Reverse leakage", xy=(-0.2, -1e3 * i_s), xytext=(-0.35, -2.5e-3),
            arrowprops=dict(arrowstyle="->", color="black"), fontsize=9)

ax.set_xlabel("Diode voltage, V_D (V)")
ax.set_ylabel("Diode current, I_D (mA)")
ax.set_title("Diode I-V Characteristic (Shockley Model)")
ax.set_xlim(-0.4, 0.85)
ax.grid(True, alpha=0.3)
ax.legend(loc="upper left")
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
#    - `matplotlib.axes.Axes.axhline` / `matplotlib.pyplot.axhline`
#    - `matplotlib.axes.Axes.annotate` / `matplotlib.pyplot.annotate`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: line
#    level: beginner