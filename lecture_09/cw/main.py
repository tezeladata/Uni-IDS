import pandas as pd
from pathlib import Path
import numpy as np

csv_path1 = Path(__file__).parent / "Titanic-Dataset.csv"
df = pd.read_csv(csv_path1)

# Analyzing one column
print(df["Survived"].mean)
colsBefore = df.columns

# Adding one column
df["FamiliSize"] = df["SibSp"] + df["Parch"]
colsAfter = df.columns
# Proof that column was added
print(f'Number of columns added: {len(np.array(colsAfter)) - len(np.array(colsBefore))}')


# printing empty values
print(df.isna().sum())


# Removing column
print(len(df.columns))
df.drop("Cabin", axis=1, inplace=True)
print(len(df.columns))


# Using groupby method
print(df.groupby("Survived").count())
print(df.groupby("Survived")["PassengerId"].count())
print(df.groupby(["Sex", "Survived"])["PassengerId"].count())

# Interesting parts
print(df[df["Survived"] == 1]["Age"].mean())
print(df[(df["Survived"] == 1) & (df["Sex"] == "male")]["Age"].mean())