"""
Diode I–V characteristic
=========================

Plot the diode current vs voltage using the Shockley equation
I(V) = I_s*(exp(V/(n*V_T)) - 1). Current magnitude is shown on a
logarithmic vertical axis so the exponential "knee" near ~0.6 V is clear.
"""
import matplotlib.pyplot as plt
import numpy as np

# --- Your plotting code here (15-30 lines) ---
# Intent: Create x-data for voltage (0 to 0.8) and y-data for current using 
# the exponential exp() function. Use standard diode constants.
# Use plt.subplots(), ax.plot(), ax.set(), etc.
# Generate data with numpy (linspace, random, exp, sin, etc.)
# Plot shows the current through a pn-junction diode vs the voltage across it. 
# The “knee” appears around 0.6 V forward bias.
# Data to generate: V = np.linspace(-0.1, 0.7, 500) I = 1e-12 * (np.exp(V/0.026) - 1)	
# Key functions: plot, axhline, annotate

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

# %%
#
# .. admonition:: References
#
#    The use of the following functions, methods, classes and modules
#    is shown in this example:
#
#    - `matplotlib.pyplot.subplots`
#    - `matplotlib.axes.Axes.plot`
#    - `matplotlib.axes.Axes.set_yscale`
#    - `matplotlib.axes.Axes.set_xlabel`, `matplotlib.axes.Axes.set_ylabel`, `matplotlib.axes.Axes.set_title`
#    - `matplotlib.axes.Axes.grid`
#    - `matplotlib.pyplot.show`
#
# .. tags::
#
#    plot-type: line
#    level: beginner


