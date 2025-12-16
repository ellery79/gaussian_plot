import numpy as np
import matplotlib.pyplot as plt

# Constants derived from the problem
V0 = 100
x0 = V0 ** (1 / 3)  # Initial side length (approx 4.64 dm)
percentage_remaining = 0.9
t_check = 3

# Calculate the constant rate for side length change
# x(3) = x0 * (0.9)^(1/3)
# x(t) = 2kt + C  => x(t) = slope * t + x0
x_at_3 = x0 * (0.9) ** (1 / 3)
slope = (x_at_3 - x0) / t_check  # This is 2k

# Calculate total time to melt (x = 0)
total_time = -x0 / slope

# Generate time points
t = np.linspace(0, total_time, 100)

# Calculate x(t) and V(t)
x_t = slope * t + x0
V_t = x_t**3

# Plotting
fig, ax1 = plt.subplots(figsize=(10, 6))

# Plot Side Length (Left Axis)
color = "tab:blue"
ax1.set_xlabel("Time (hours)")
ax1.set_ylabel("Side Length $x(t)$", color=color, fontsize=12)
ax1.plot(t, x_t, color=color, linewidth=2, linestyle="--", label="Side Length (Linear)")
ax1.tick_params(axis="y", labelcolor=color)
ax1.grid(True, alpha=0.3)

# Create a second y-axis for Volume
ax2 = ax1.twinx()
color = "tab:orange"
ax2.set_ylabel("Volume $V(t)$ (Liters)", color=color, fontsize=12)
ax2.plot(t, V_t, color=color, linewidth=3, label="Volume (Cubic)")
ax2.tick_params(axis="y", labelcolor=color)

# Title and Layout
plt.title("Comparison: Linear Side Length vs. Cubic Volume Melting", fontsize=14)
fig.tight_layout()

# Save the plot
plt.savefig("melting_ice_comparison.png")
