●  """
   =============================
   Voltage Divider Sweep (R2)
   =============================

   This example sweeps the load resistor in a two-resistor voltage divider
   and plots the resulting output voltage. It shows how the divider ratio
   changes nonlinearly with resistance and marks the 50% output point.
   """

   import matplotlib.pyplot as plt
   import numpy as np

   vin = 12.0
   r1 = 10_000.0  # ohms (fixed top resistor)
   r2 = np.logspace(2, 6, 600)  # 100 ohms to 1 Mohm sweep

   vout = vin * r2 / (r1 + r2)
   half_vin = vin / 2

   fig, ax = plt.subplots(figsize=(8, 4))
   ax.plot(r2, vout, color="steelblue", linewidth=1.8,
  label=r"$V_{out}=V_{in}\frac{R_2}{R_1+R_2}$")
   ax.axhline(half_vin, color="coral", linestyle="--", linewidth=1.2,
  label="50% of Vin")
   ax.annotate("R2 = R1 gives Vout = Vin/2",
               xy=(r1, half_vin), xytext=(2.2e4, 8.5),
               arrowprops=dict(arrowstyle="->", color="0.3"), fontsize=9)

   ax.set_xscale("log")
   ax.set_xlabel("R2 (ohms)")
   ax.set_ylabel("Vout (V)")
   ax.set_title("Voltage Divider Output vs. R2 Sweep")
   ax.grid(True, which="both", alpha=0.3)
   ax.legend(loc="lower right")

   plt.tight_layout()
   plt.show()

# Generate a range of resistor values (R2) to simulate a sweep
# using NumPy so we can analyze how voltage changes continuously.

# Compute the output voltage using the voltage divider formula
# V_out = Vin * R2 / (R1 + R2) for each value of R2.

# Create a matplotlib figure and axes to display the results.

# Plot the relationship between R2 and output voltage.

# Add labels, title, grid, and legend to make the plot readable.

# Highlight an important point on the graph using annotation