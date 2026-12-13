import pandas as pd
from pathlib import Path

csv_path1 = Path(__file__).parent / "students.csv"
main_df = pd.read_csv(csv_path1)

# I
print(f"Count of columns: {len(main_df.columns)}, count of rows: {len(main_df)}")

# II
print(f"Average age of students: {main_df["age"].mean()}")

# III
print(f"Students above the age of 19:\n{main_df[main_df["age"] >= 20]}")

# IV
all_cities = list(main_df["city"])
def count_cities(cities_list):
    res = []
    for i in cities_list:
        found = False

        for x in res:
            if i == x[0]: 
                x[1] += 1
                found = True
                break
        if not found: res.append([i, 1])
    return res
print(f"Most student live in: {count_cities(all_cities)[0][0]}")

# V
print(main_df.sort_values("age", ascending=True)[["name", "age"]])

# VI
out_path1 = Path(__file__).parent / "studentsInfo.xlsx"
main_df[main_df["city"] == "Tbilisi"].to_excel(out_path1, index=False)