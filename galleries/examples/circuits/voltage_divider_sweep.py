"""
=================================
Voltage Divider Output vs. Load
=================================

A voltage divider's output depends on the load resistance connected to the
output node. This example sweeps load resistance and shows how the measured
output approaches the ideal no-load value as the load becomes larger.
"""

import matplotlib.pyplot as plt
import numpy as np

vin = 10.0
r_top = 4_700.0
r_bottom = 4_700.0
r_load = np.linspace(1_000.0, 100_000.0, 400)

r_equiv = (r_bottom * r_load) / (r_bottom + r_load)
vout = vin * r_equiv / (r_top + r_equiv)
vout_ideal = vin * r_bottom / (r_top + r_bottom)

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(r_load / 1_000, vout, color="steelblue", linewidth=1.6, label="Loaded output")
ax.axhline(vout_ideal, color="coral", linestyle="--", linewidth=1.2, label="Ideal (no load)")
ax.annotate(
    "Heavier loading lowers Vout",
    xy=(5, vout[np.searchsorted(r_load / 1_000, 5)]),
    xytext=(20, 3.7),
    arrowprops={"arrowstyle": "->", "color": "0.3"},
)
ax.set(
    xlabel="Load resistance (kΩ)",
    ylabel="Output voltage (V)",
    title="Voltage Divider Sweep with Finite Load",
    xlim=(1, 100),
)
ax.legend(loc="lower right")
ax.grid(True, alpha=0.3)

plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.axes.Axes.axhline`
#    - `matplotlib.axes.Axes.annotate`
#    - `matplotlib.axes.Axes.set`
#    - `matplotlib.axes.Axes.legend`
#    - `matplotlib.axes.Axes.grid`
#
# .. tags::
#
#    plot-type: line
#    level: beginner
