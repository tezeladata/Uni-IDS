import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

# Get data
path1 = Path(__file__).parent / "Titanic-Dataset.csv"
df = pd.read_csv(path1)

# Rows which don't have age
print(f"There are {list(df["Age"].isna()).count(True)} people in dataset, who don't have their age saved")

# Class difference by their mean age
ages_by_class = df.groupby("Pclass")["Age"].mean()
max_key = ages_by_class.idxmax()
max_value = ages_by_class.max()
print(f"Highest mean age for class was for class {max_key} as {max_value}")

# Highest mean for tickets in embarked
tickets_by_class = df.groupby("Embarked")["Ticket"].mean()
max_key2 = tickets_by_class.idxmax()
max_value2 = tickets_by_class.max()
print(f"Highest mean ticket price for class was for class {max_key2} as {max_value2}")

# Adding new column
df["Child"] = df["Age"] < 18
is_child = list(df["Child"])
print("More children survived than adults") if is_child.count(True) > is_child.count(False) else print("More adults survived than children")

# Visualization of survived by their sex
sns.barplot(data=df, x="Sex", y="Survived", errorbar=None)
plt.title("Survival rate by gender")
plt.show()