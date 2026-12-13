import numpy as np
import pandas as pd
from pathlib import Path

arr1 = np.array([i for i in range(100)])
print(arr1)
print(arr1 + 5)

# np methods
print(arr1.max(), arr1.min(), arr1.mean(), arr1.std())

# np filter
print(arr1[arr1 > arr1.mean()])
print(np.array(list(filter(lambda x: x>arr1.mean(), arr1)))) # Variant 2, using filter function


# Simple dict for pandas
people_info = {
    "person1": {
        "name": "David",
        "surname": "Tezelashvili",
        "university": "Freeuni",
        "age": 18
    },
    "person2": {
        "name": "Sandro",
        "surname": "Antidze",
        "university": "Freeuni",
        "age": 17
    }
}
df1 = pd.DataFrame(people_info)
print(f'{df1}\n{type(df1)}')

# Reviewing pandas dataframe
print(df1.head(2)) # top 2 rows of dataframe
print(df1.tail(2)) # bottom 2 rows of dataframe
print(df1.info()) # describing data types of all columns
print(df1.describe()) # describing characteristics of all columns

# Filtering dataframe
print(df1[df1["name"] == "David"])

# Csv file reading
csv_path1 = Path(__file__).parent / "StudentsPerformance.csv"
print(pd.read_csv(csv_path1))

# Csv file saving
out_path1 = Path(__file__).parent / "PeopleInfo.csv"
df1.to_csv(out_path1, index=False)

# Excel file reading
excel_path1 = Path(__file__).parent / "amazon.xlsx"
print(pd.read_excel(excel_path1))

# Excel file saving
out_path2 = Path(__file__).parent / "PeopleInfo.xlsx"
df1.to_excel(out_path2, index=False)