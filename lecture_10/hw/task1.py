import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Path returner
def return_path(file_name): return Path(__file__).parent / file_name

# Paths
customers_path = return_path("customers.csv")
products_path = return_path("products.xlsx")
titanic_path = return_path("Titanic-Dataset.csv")
orders_feb_path = return_path("orders_feb.csv")
orders_jan_path = return_path("orders_jan.csv")
orders_mar_path = return_path("orders_mar.csv")
orders_combined_path = return_path("orders_combined.csv")


# Task 1 - new dataframe with combined data
feb_df, len_feb = pd.read_csv(orders_feb_path), len(pd.read_csv(orders_feb_path))
jan_df, len_jan = pd.read_csv(orders_jan_path), len(pd.read_csv(orders_jan_path))
mar_df, len_mar = pd.read_csv(orders_mar_path), len(pd.read_csv(orders_mar_path))
print(f"Lenghts of dataframes before concatinating them: {len_feb}, {len_jan}, {len_mar}")
combined_months_df = pd.concat([feb_df, jan_df, mar_df]).sort_values(by="order_id")
combined_months_df.to_csv(orders_combined_path, index=False)
print(f"Length of concatenated dataframe: {len(combined_months_df)}")

# Task 2 - plot for products' prices
products_df = pd.read_excel(products_path)
sns.barplot(data=products_df, x="product", y="price", errorbar=None)
plt.title("Product's price")
plt.show()

# Task 3 - count members per embarked (port)
titanic_df = pd.read_csv(titanic_path)
embarked_by_count = titanic_df["Embarked"].value_counts()
max_key = embarked_by_count.idxmax()
max_value = embarked_by_count.max()
print(f"Embarked N {max_key} had most survivors at the count of {max_value}")
sns.barplot(data=embarked_by_count, errorbar=None)
plt.title("Survivor per embarked (port)")
plt.show()

# Task 4 - countplot visualization
sns.countplot(data=titanic_df, x="Pclass", hue="Survived")
plt.title("Survived per class by gender")
plt.show()

# Task 5 - barplot visualization
sns.barplot(data=titanic_df, x="Embarked", y="Survived", errorbar=None)
plt.title("Survivors per port")
plt.show()

# Task 6 - boxplot visualization
sns.boxplot(data=titanic_df, x="Survived", y="Age")
plt.title("Survivors by their age")
plt.show()