import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Creating paths to save data
path1 = Path(__file__).parent / "tips.csv"
path2 = Path(__file__).parent / "flights.csv"

# All of the pre existing datasets
print(sns.get_dataset_names())

# Loading and saving pre existing datasets
tips = sns.load_dataset("tips")
tips.to_csv(path1)

flights = sns.load_dataset("flights")
flights.to_csv(path2)


# checking if correlation exists between total_bill and tip
sns.scatterplot(data=tips, x="tip", y="total_bill", hue="time")
plt.show()

# checking time span of flight's count of passengers, also designing plot
plt.figure(figsize=(8, 8))
plt.title("Passengers count by years")
sns.lineplot(data=flights, y="passengers", x="year", hue="month")
plt.savefig("Passengers count by years.png")
plt.show()