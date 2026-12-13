import pandas as pd
from pathlib import Path
import seaborn as sns
import matplotlib.pyplot as plt

# Paths
csv_path1 = Path(__file__).parent / "people_info.csv"
csv_path2 = Path(__file__).parent / "people_info2.csv"
csv_path3 = Path(__file__).parent / "people_info3.csv"
csv_path4 = Path(__file__).parent / "people_info4.csv"

# Merging with one column
df1 = pd.read_csv(csv_path1)
df2 = pd.read_csv(csv_path2)
combined_df = pd.merge(df1, df2, on="student_id")
print(combined_df)

# Combining dfs
df3 = pd.read_csv(csv_path3)
df4 = pd.read_csv(csv_path4)
combined_df2 = pd.concat([df3, df4], ignore_index=True)
print(combined_df2)

# Visualizing dataframe using seaborn
sns.histplot(data=combined_df2, x="id", y="grade")
plt.show()