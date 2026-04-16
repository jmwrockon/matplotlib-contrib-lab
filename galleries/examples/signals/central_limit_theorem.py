"""
====================================
Central Limit Theorem: Uniform Sums
====================================

This example shows how sums of independent uniform random variables
quickly approach a normal distribution as the number of terms increases.
Four histograms compare N = 1, 2, 5, and 20 to illustrate the bell curve.
"""

import matplotlib.pyplot as plt
import numpy as np


def generate_data(seed):
    rng = np.random.default_rng(seed)
    Ns = [1, 2, 5, 20]
    sums = [rng.uniform(size=(10000, N)).sum(axis=1) for N in Ns]
    return Ns, sums


def plot_histogram(sensor_a, sensor_b, timestamps, ax):
    ax.hist(sensor_a, bins=30, color="C0", alpha=0.7)
    ax.set_title(f"N = {timestamps}")
    ax.set_xlabel("Sum of uniform random values")
    ax.set_ylabel("Frequency")
    ax.grid(True, alpha=0.25)


Ns, sums = generate_data(seed=2026)
fig, axs = plt.subplots(nrows=2, ncols=2, figsize=(10, 6), constrained_layout=True)

for ax, N, data in zip(axs.flat, Ns, sums):
    plot_histogram(data, data, N, ax)

plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.hist`
#    - `matplotlib.axes.Axes.set_title`
#    - `matplotlib.axes.Axes.set_xlabel`
#    - `matplotlib.axes.Axes.set_ylabel`
#
# .. tags::
#
#    plot-type: histogram
#    level: beginner

