import pandas as pd
import numpy as np
df = pd.read_csv("students.csv")

df["passed"] = df["grade"] >= 10
df["mention"] = np.select([df["grade"] <10, (df["grade"] >= 10) & (df["grade"] <= 13), (df["grade"] >= 14) & (df["grade"] <= 16), df["grade"] > 16],
                          ["Fail", "Pass", "Good", "Excellent"],
                          default = "Default_value")

print(df)