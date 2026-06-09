    import pandas as pd
    df = pd.read_csv("students.csv")
    print(f"first 3 rows {df.head(3)}")
    print(f"Shape {df.shape}")
    print(f"columns : {df.columns}")
    df.info()
    print(df.describe())