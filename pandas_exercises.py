import pandas as pd
df = pd.read_csv("students.csv")

print(df[["name","grade"]])
print(df.iloc[0:3])
print(df[df["grade"] > 13])
print(df[df["city"] == "Toulouse"])