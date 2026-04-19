"""
================================
Central Limit Theorem
================================

The Central Limit Theorem states that the sum of independent random variables
approaches a normal distribution as the number of variables increases. This
example demonstrates this by plotting histograms of sums of uniform random
variables for different sample sizes, showing convergence to a bell curve.
"""

import matplotlib.pyplot as plt
import numpy as np

# Parameters
num_samples = 10000  # Number of samples for each histogram
n_values = [1, 2, 5, 20]  # Different numbers of uniform variables to sum

# Create subplots: 2x2 grid
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
axes = axes.flatten()  # Flatten to 1D array for easy iteration

for i, n in enumerate(n_values):
    # Generate samples: sum of n uniform(0,1) random variables
    samples = np.sum(np.random.uniform(0, 1, (num_samples, n)), axis=1)
    
    # Plot histogram
    axes[i].hist(samples, bins=50, density=True, alpha=0.7, color='skyblue', edgecolor='black')
    
    # Add normal distribution overlay for comparison (when n is large)
    if n >= 5:
        # For sum of n uniform(0,1), mean = n/2, variance = n/12
        mean = n / 2
        std = np.sqrt(n / 12)
        x = np.linspace(mean - 3*std, mean + 3*std, 100)
        axes[i].plot(x, 1/(std * np.sqrt(2*np.pi)) * np.exp(-0.5*((x-mean)/std)**2), 
                    'r-', linewidth=2, label='Normal approximation')
        axes[i].legend()
    
    axes[i].set_title(f'Sum of {n} Uniform Random Variables')
    axes[i].set_xlabel('Sum Value')
    axes[i].set_ylabel('Density')
    axes[i].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.hist` / `matplotlib.pyplot.hist`
#
# .. tags::
#
#    plot-type: histogram
#    level: beginner