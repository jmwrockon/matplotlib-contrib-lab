"""
=========================
Lissajous Pattern Grid
=========================

This example shows a 3×3 array of Lissajous curves formed by pairing
sinusoids with different frequency ratios and phase offsets. These
patterns are useful for engineers because they reveal frequency and phase
relationships between two periodic signals. It uses`Axes.plot` and 
`Axes.set_aspect` to create oscillator-style parametric plots.
"""
# Create a 3×3 grid of parametric curves like the ones you see on an oscilloscope when 
# you feed two sine waves into the X and Y inputs. Use subplots, plot, set_aspect, and 
# use variables a, b, and phi. Generate data in the format t = np.linspace(0, 2*np.pi, 1000)
# for various a, b, phi: x = np.sin(a*t), y = np.sin(b*t + phi)

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2 * np.pi, 1000)
ratios = [(1, 1), (2, 1), (3, 2), (4, 1), (5, 2), (5, 3), (3, 1), (4, 3), (5, 4)]
phases = [0, np.pi / 6, np.pi / 4, np.pi / 3, np.pi / 2, np.pi / 5, np.pi / 8, np.pi / 2, np.pi / 3]

fig, axes = plt.subplots(3, 3, figsize=(8, 8), constrained_layout=True)
for ax, (a, b), phi in zip(axes.flat, ratios, phases):
    x = np.sin(a * t)
    y = np.sin(b * t + phi)
    ax.plot(x, y, color="teal", linewidth=1.0)
    ax.set_title(rf"$a={a},\;b={b},\;\phi={phi:.2f}$", fontsize=9)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])

fig.suptitle("Lissajous Patterns from Paired Sinusoids", fontsize=14)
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
#    - `matplotlib.axes.Axes.set_aspect`
#
# .. tags::
#
#    plot-type: line
#    level: beginner