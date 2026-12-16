import pandas as pd

df = pd.read_csv("demografia.csv", decimal=".", na_values=[".", "NA", "n/a", "NaN"])
df["KRAJE"] = df["KRAJE"].str.strip()
print(df.to_string())