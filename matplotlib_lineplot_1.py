# Basic Line Plot - It shows the relationship between x (independent variable)
# and y (dependent variable) by connecting data points with a line.
# It’s useful for showing trends or changes over time or sequence.

# matplotlib - https://drive.google.com/file/d/1YJLDxok0Q3XxIgTLS6Myzi96Lz13sNmJ/view?usp=sharing
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 3, 5, 7, 11]

plt.plot(x, y)

plt.title('Simple line plot', fontsize=14, fontweight='bold')
plt.xlabel('x-axis', fontsize=12)
plt.ylabel('y-axis', fontsize=12)

plt.show()
