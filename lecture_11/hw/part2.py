import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Loading pre existing df
tips = sns.load_dataset("tips")
flights = sns.load_dataset("flights")

# Task 9
sns.histplot(data=tips, x="total_bill", hue="time")
plt.xlabel("Total bill amount")
plt.ylabel("Count of following bill")
plt.title("Counts of total bills")
plt.show()

# Task 10
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="smoker")
plt.show()

# Task 11
sns.countplot(data=tips, x="size")
plt.show()

# Task 12
sns.lineplot(data=flights[flights["month"] == "Jul"], x="year", y="passengers")
plt.savefig("july.png")
plt.show()