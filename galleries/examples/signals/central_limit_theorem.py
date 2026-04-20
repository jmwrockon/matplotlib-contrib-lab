"""
==================================
Central Limit Theorem Example from Uniform
==================================

The central limit theorem states that sums of independent random variables
tend toward a normal distribution. This example draws repeated sums of
uniform samples and shows how the histogram becomes bell-shaped as N grows.
"""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(105)
n_trials = 4000
sample_sizes = [1, 2, 5, 20]

fig, axes = plt.subplots(2, 2, figsize=(9, 6), sharex=True, sharey=True)

for ax, n in zip(axes.flat, sample_sizes):
    sums = rng.uniform(0.0, 1.0, size=(n_trials, n)).sum(axis=1)
    ax.hist(
        sums,
        bins=35,
        density=True,
        color="steelblue",
        alpha=0.8,
        edgecolor="white",
    )
    ax.set_title(f"N = {n}")
    ax.set_xlabel("Sum")
    ax.set_ylabel("Density")

fig.suptitle("CLT: Sums of Uniform(0,1) Samples")
fig.tight_layout()

plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.axes.Axes.hist` / `matplotlib.pyplot.hist`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: histogram
#    level: beginner
