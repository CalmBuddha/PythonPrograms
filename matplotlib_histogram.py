# A histogram is used to show the distribution of data.

# It divides the data into intervals (bins) and shows how
# many values fall into each bin.

import matplotlib.pyplot as plt

marks = [50, 55, 60, 65, 70, 72, 75, 80, 82, 85, 88, 90, 92, 95, 100]

plt.hist(marks, bins=5, color='skyblue', edgecolor='black')

plt.title("Histogram of Student Marks", fontsize=14, fontweight='bold')
plt.xlabel("Marks Range")
plt.ylabel("Number of Students")

plt.show()
