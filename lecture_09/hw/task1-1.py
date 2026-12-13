import pandas as pd
from pathlib import Path

# Get data
path1 = Path(__file__).parent / "Titanic-Dataset.csv"
df = pd.read_csv(path1)

# Passengers missing their ages
print(f"In dataframe, {list(df["Age"].isna()).count(True)} people are missing their ages")

# Fill out missing values of embarked
print(f"Count of missing values in Embarked column before filling out: {list(df["Embarked"].isna()).count(True)}")
df["Embarked"] = df["Embarked"].fillna("S")
print(f"Count of missing values in Embarked column after filling out: {list(df["Embarked"].isna()).count(True)}")

# Oldest passengers by their mean age per class
age_by_class = df.groupby("Pclass")["Age"].mean()
max_key = age_by_class.idxmax()
max_value = age_by_class.max()
print(f"Oldest passengers by their mean age were in the class {max_key}, at the mean age of {max_value}")

# Highest ticket mean prices per port
ticket_by_class = df.groupby("Embarked")["Ticket"].mean()
max_key2 = ticket_by_class.idxmax()
max_value2 = ticket_by_class.max()
print(f"Highest ticket mean prices per class were in the class {max_key2}, at the mean price of {max_value2}")