"""
=====================================
Central Limit Theorem from Uniform Sums
=====================================

The Central Limit Theorem states that standardized sums of independent random
variables approach a Gaussian distribution. This example uses uniform random
samples and compares histograms as the number of summed terms increases.
"""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(7)
sample_count = 8000
n_values = [1, 4, 16]

fig, axes = plt.subplots(1, 3, figsize=(10, 3.6), sharey=True)
for ax, n in zip(axes, n_values):
    draws = rng.uniform(-0.5, 0.5, size=(sample_count, n))
    standardized_sum = draws.sum(axis=1) / np.sqrt(n / 12.0)
    ax.hist(standardized_sum, bins=40, density=True, color="steelblue", alpha=0.8)
    ax.set_title(f"N = {n}")
    ax.set_xlabel("Standardized sum")
    ax.grid(alpha=0.25)

axes[0].set_ylabel("Density")
fig.suptitle("Uniform samples become approximately normal as N grows")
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
#    - `matplotlib.figure.Figure.suptitle`
#    - `matplotlib.figure.Figure.tight_layout`
#
# .. tags::
#
#    plot-type: histogram
#    level: beginner
