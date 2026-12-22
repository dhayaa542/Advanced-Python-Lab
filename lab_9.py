import numpy as np
import matplotlib.pyplot as plt

# Load CSV
names = np.loadtxt("marks.csv", delimiter=",", skiprows=1, usecols=0, dtype=str)
marks = np.loadtxt("marks.csv", delimiter=",", skiprows=1, usecols=(1, 2, 3))  # Maths, Python, DBMS
attendance = np.loadtxt("marks.csv", delimiter=",", skiprows=1, usecols=4)
subjects = ["Maths", "Python", "DBMS"]
print("Marks array shape:", marks.shape)                     # 10 rows, 3 columns

# 1. Computation with NumPy
print("\n--- 1. Computation ---")
total = marks.sum(axis=1)                                    # total per student
percent = total / 300 * 100
print("Total marks:", total)
print("Percentage :", percent.round(1))

# 2. Aggregations
print("\n--- 2. Aggregations ---")
print("Subject averages:", marks.mean(axis=0).round(1))      # axis=0 -> column-wise
print("Highest in each subject:", marks.max(axis=0))
print("Lowest in each subject :", marks.min(axis=0))
print("Std deviation of totals:", total.std().round(2))

# 3. Computation on Arrays (broadcasting)
print("\n--- 3. Array Computation ---")
grace = marks + 5                                            # add 5 to every mark
grace = np.minimum(grace, 100)                               # cap at 100
print("Marks after +5 grace:\n", grace)
print("Marks out of 10:\n", (marks / 10).round(1))

# 4. Comparisons, Masks, Boolean Arrays
print("\n--- 4. Masks ---")
passed = marks >= 50                                         # boolean array
print("Pass/fail table:\n", passed)
print("Students who passed all subjects:", names[passed.all(axis=1)])
print("Students with attendance < 75:", names[attendance < 75])
print("Number of marks above 90:", np.sum(marks > 90))

# 5. Fancy Indexing
print("\n--- 5. Fancy Indexing ---")
idx = [0, 2, 7]                                              # pick rows by index list
print("Selected students:", names[idx])
print("Their Python marks:", marks[idx, 1])
print("Maths & DBMS of first 3:\n", marks[:3, [0, 2]])

# 6. Sorting
print("\n--- 6. Sorting ---")
print("Sorted totals:", np.sort(total))
order = np.argsort(total)[::-1]                              # high to low
print("Rank list:", names[order])
print("Top 3:", names[order[:3]])

# 7. Visualization
fig, ax = plt.subplots(2, 3, figsize=(14, 8))

ax[0, 0].bar(names, total)                                   # bar chart
ax[0, 0].set_title("Total Marks")
ax[0, 0].tick_params(axis="x", rotation=45)

for i in range(3):                                           # line chart
    ax[0, 1].plot(names, marks[:, i], marker="o", label=subjects[i])
ax[0, 1].set_title("Subject-wise Marks")
ax[0, 1].legend()
ax[0, 1].tick_params(axis="x", rotation=45)

ax[0, 2].pie(marks.mean(axis=0), labels=subjects, autopct="%1.1f%%")  # pie chart
ax[0, 2].set_title("Average Marks Share")

ax[1, 0].hist(percent, bins=5, edgecolor="black")            # histogram
ax[1, 0].set_title("Percentage Distribution")

ax[1, 1].scatter(attendance, percent)                        # scatter plot
ax[1, 1].set_title("Attendance vs Percentage")
ax[1, 1].set_xlabel("Attendance")
ax[1, 1].set_ylabel("Percentage")

ax[1, 2].boxplot(marks)                                      # box plot
ax[1, 2].set_xticklabels(subjects)
ax[1, 2].set_title("Marks Spread")

plt.tight_layout()
plt.show()
#python lab_9.py
