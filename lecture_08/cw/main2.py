import pandas as pd
from pathlib import Path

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

df1 = pd.DataFrame(people_info).T # Transposing
print(df1)

# Saving as CSV
out_path1 = Path(__file__).parent / "PeopleInfo3.csv"
df1.to_csv(out_path1, index=False)