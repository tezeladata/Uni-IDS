import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Get data
path1 = Path(__file__).parent / "Titanic-Dataset.csv"
df = pd.read_csv(path1)

# New column - child
df["Child"] = df["Age"] < 18
is_child = list(df["Child"])
print("Children survived more than adults") if is_child.count(True) > len(is_child)//2 else print("Adults survived more than children")

# New column - familySize
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
alone_survivors = list((df["FamilySize"] == 1) & (df["Survived"] == 1)).count(True)
survivors_with_family = list((df["FamilySize"] > 1) & (df["Survived"] == 1)).count(True)
print("Alone survivors were more than people travelling with family") if alone_survivors > survivors_with_family else print("People travelling with family survived more than alone survivors")

# Surviving ratio and survivors count per class
print(df.groupby("Pclass")["Survived"].agg(survival_rate="mean", passenger_count="count"))

# Visualizing survivers by their sex
sns.barplot(data=df, x="Sex", y="Survived", errorbar=None)
plt.title("Surviving people's ratio by their gender")
plt.show()