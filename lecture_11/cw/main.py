import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

# Path of file
path1 = Path(__file__).parent / "Titanic-Dataset.csv"

# Data
df1 = pd.read_csv(path1)

# How many passengers are in each class
sns.countplot(data=df1, x="Pclass")
plt.show()

# Average fare per class
sns.barplot(data=df1, x="Pclass", y="Fare", errorbar=None)
plt.show()

# How ages are spread
sns.histplot(data=df1, x="Age")
plt.show()

# ticket price ranges per class
sns.boxplot(data=df1, y="Ticket", x="Pclass")
plt.show()

# Correlation between two variables
sns.scatterplot(data=df1, x="Age", y="Ticket")
plt.show()

# How ticket price changes while the age changes
sns.lineplot(data=df1, x="Age", y="Ticket")
plt.show()