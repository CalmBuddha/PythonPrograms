# A pie chart is a circular chart divided into slices.

# Each slice represents a proportion (percentage) of the whole.

# Useful when showing how a whole is divided into parts
# (like budget, survey results, population).

import matplotlib.pyplot as plt

activities = ["Sleep", "Work", "Exercise", "Leisure", "Others"]
hours = [8, 9, 2, 3, 2]

# autopct - Shows percentage of each slice (1 decimal place)
plt.pie(hours, labels=activities, autopct='%1.1f%%')

# plt.pie(hours, labels=activities, autopct='%1.1f%%', colors=[
#         'gold', 'yellowgreen', 'lightcoral', 'lightskyblue', 'red'])

plt.title("Daily Activities Breakdown", fontsize=14, fontweight='bold')

plt.show()
