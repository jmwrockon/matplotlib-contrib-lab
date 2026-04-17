"""
====================================
Central Limit Theorem Demonstration
====================================

This example shows how the distribution of sample means approaches a normal
distribution as the sample size grows, even when the underlying data are
exponentially distributed.
"""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=12345)
trials = 20000
sample_size = 20

samples = rng.exponential(scale=1.0, size=(trials, sample_size))
means = samples.mean(axis=1)

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(means, bins=50, density=True, alpha=0.75, color="skyblue", label="Sample means")

mu = means.mean()
sigma = means.std(ddof=0)
x = np.linspace(means.min(), means.max(), 250)
pdf = 1 / (np.sqrt(2 * np.pi) * sigma) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
ax.plot(x, pdf, color="darkblue", linewidth=1.5, label="Normal approximation")

ax.set_xlabel("Sample mean")
ax.set_ylabel("Density")
ax.set_title("Central Limit Theorem: distribution of sample means")
ax.legend()
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.axes.Axes.hist` / `matplotlib.pyplot.hist`
#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
#    - `matplotlib.pyplot.subplots`
#
# .. tags::
#
#    plot-type: histogram
#    level: intermediate
