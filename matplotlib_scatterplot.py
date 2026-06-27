# Scatter Plot - A scatter plot shows data as individual points instead
# of connecting them with lines.

# It is mainly used to see the relationship or correlation
# between two variables.

# Each point represents a pair of values (x, y).

import matplotlib.pyplot as plt

x = [5, 7, 8, 7, 6, 9, 5, 6]
y = [99, 86, 87, 88, 100, 86, 103, 87]

plt.scatter(x, y, color='red', marker='o')

plt.title("Basic Scatter Plot", fontsize=14, fontweight='bold')
plt.xlabel("X-axis values")
plt.ylabel("Y-axis values")

plt.show()
