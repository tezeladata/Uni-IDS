import math
import numpy as np
import pandas as pd

# I
print(round(math.sqrt(2), 2))

# II
arr1 = np.array([i*10 for i in range(1, 5)])
print(arr1.mean())
print(np.array([int(i)//10 for i in list(arr1)]))

# III
df = pd.DataFrame({
    "name": ["Nino", "Giorgi", "Ana", "Luka", "Dato"],
    "age": [19, 20, 19, 21, 20],
    "city": ["Tbilisi", "Batumi", "Tbilisi", "Kutaisi", "Tbilisi"],
    "score": [88, 74, 95, 61, 81]
})
print(df[df["age"] >= 20])

# IV
cities = list(df["city"])
print(f"Most students live in {sorted([[i, cities.count(i)] for i in set(cities)], key=lambda x: x[1], reverse=True)[0][0]}")

# V
print(df.sort_values("age", ascending=True)[["name", "age"]])