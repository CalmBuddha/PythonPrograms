"""
Multiple Line Plots
  - A line plot connects data points with a line.
  - A multiple line plot means plotting two or more lines on the same graph.
  - Useful to compare trends between different datasets 
    (e.g., sales of two products over months).
"""

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y1 = [2, 3, 5, 7, 11]
y2 = [1, 4, 6, 8, 10]

plt.plot(x, y1, label='x-axis', color='red', marker='o')
plt.plot(x, y2, label='y-axis', color='blue', marker='s')

plt.legend()

plt.title('Multiple line plots', fontsize=14, fontweight='bold')
plt.xlabel('x-axis')
plt.ylabel('y-axis')

plt.show()

