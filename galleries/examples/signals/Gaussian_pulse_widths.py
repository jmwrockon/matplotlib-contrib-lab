"""
===========================================
Gaussian Pulse Widths in the Time Domain
===========================================

Gaussian pulses are often used to model optical and RF signals.
This example compares two pulses with different width parameters to
show how the time-domain spread changes while the peak shape remains Gaussian.
"""

import matplotlib.pyplot as plt
import numpy as np

# Generate two Gaussian pulses with different width parameters
t = np.linspace(-4, 4, 1000)
widths = [0.5, 1.0]
pulses = [np.exp(-0.5 * (t / w) ** 2) for w in widths]

fig, ax = plt.subplots(figsize=(8, 4))
for pulse, w, color in zip(pulses, widths, ["steelblue", "darkorange"]):
    ax.plot(t, pulse, label=f"σ = {w}", color=color, linewidth=1.8)

ax.set_xlabel("Time")
ax.set_ylabel("Amplitude")
ax.set_title("Gaussian Pulse Widths")
ax.legend(title="Pulse width")
ax.grid(alpha=0.3)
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
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.set_xlabel`
#    - `matplotlib.axes.Axes.set_ylabel`
#    - `matplotlib.axes.Axes.set_title`
#    - `matplotlib.axes.Axes.legend`
#    - `matplotlib.axes.Axes.grid`
#    - `matplotlib.pyplot.tight_layout`
#    - `matplotlib.pyplot.show`
#
# .. tags::
#
#    plot-type: line
#    level: beginner