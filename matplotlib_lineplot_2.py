import matplotlib.pyplot as plt
import numpy as np

# Generate data
x = np.linspace(0, 20, 100)   # 100 points between 0 and 20 (inclusive)
y = np.cos(x)                 # cosine function

# Create plot
plt.plot(x, y, label='Cosine Wave', color='blue', linewidth=2)

# Legend with placement and style
# Shows a legend using labels provided in plt.plot(...)
plt.legend(loc='upper right', fontsize=10, shadow=True)

# Enable grid lines
plt.grid(True, linestyle='--', linewidth=0.5)

# Title and axis labels with styling
plt.title('Customized line plot', fontsize=14, fontweight='bold')
plt.xlabel('Time (seconds)', fontsize=12)
plt.ylabel('Amplitude', fontsize=12)

# Save the figure first (so the saved file matches the figure)
# plt.savefig('line_plot.png')

# Show the plot (displays window or inline image in notebooks)
plt.show()
