import pandas as pd
from pathlib import Path
import seaborn as sns
import matplotlib.pyplot as plt

# Path
csv_path1 = Path(__file__).parent / "Titanic-Dataset.csv"

# Dataframe
df1 = pd.read_csv(csv_path1)

# Visualization 1
sns.barplot(data=df1, x="Sex", y="Survived", errorbar=None)
plt.title("Survival rate by gender")
plt.show()