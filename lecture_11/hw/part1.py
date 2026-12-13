import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading dataset
tips = sns.load_dataset("tips")

# Task 1
print(f"There are {list(tips.shape)[0]} rows and {list(tips.shape)[1]} columns in dataset, while {tips.isna().sum().sum()} values are missing\n")

# Task 2
tips["tip_pct"] = tips["tip"] / tips["total_bill"]
print(f"On average, tip was {round(tips["tip_pct"].sum() / list(tips.shape)[0] * 100, 2)}%\n")

# Task 3
days_list = ["Mon", "Tue", "Wed", "Thur", "Fri", "Sat", "Sun"]
visit_per_day = [f"Weekday: {i}, visits: {int((tips["day"] == i).sum())}" for i in days_list]
for i in visit_per_day: print(i)

# Task 4
high_bill_occasions = len(tips[tips["total_bill"] > 30])
lunch_high_bill = len(tips[(tips["total_bill"] > 30) & (tips["time"] == "Lunch")])
dinner_high_bill = len(tips[(tips["total_bill"] > 30) & (tips["time"] == "Dinner")])
print(f"\nThere were total of {high_bill_occasions} occasions when bill was higher than 30$. {lunch_high_bill} of them happened during a lunch, while {dinner_high_bill} happened during a dinner\n")

# Task 5
daily_tip_sum = list(tips.groupby("day")["tip"].sum())
tip_days = sorted(list(set(tips["day"])), key=days_list.index)
for i in range(len(tip_days)):
    print(f"Weekday: {tip_days[i]}, daily tip average: {daily_tip_sum[i] / (tips["day"] == tip_days[i]).sum()}")

# Task 6
print(f"\n{tips.groupby("time")["total_bill"].agg(["mean", "count"])}\n")

# Task 7
print(tips.sort_values("total_bill", ascending=False).head(3)[["day", "total_bill"]])

# Task 8
smokers_tip, non_smokers_tip = list(tips[tips["smoker"] == "Yes"][["tip_pct"]].sum())[0], list(tips[tips["smoker"] == "No"][["tip_pct"]].sum())[0]

print("\nSmokers left more tip than non smokers\n") if smokers_tip > non_smokers_tip else print("\nNon smokers left more tip than smokers\n")