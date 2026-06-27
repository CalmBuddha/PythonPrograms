# Bar Chart - A bar chart is used to represent categorical
# data with rectangular bars.

# The height of each bar corresponds to the value of that category.

# Unlike a histogram, which shows frequency distribution of continuous
# data, bar charts show comparison between categories.

import matplotlib.pyplot as plt

subjects = ["Math", "Science", "English", "History", "Art"]
scores = [85, 90, 78, 88, 76]

plt.bar(subjects, scores, color='lightgreen', edgecolor='black')

plt.title("Student Scores in Different Subjects",
          fontsize=14, fontweight='bold')
plt.xlabel("Subjects")
plt.ylabel("Scores")

plt.show()
