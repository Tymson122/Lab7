import pandas as pd

df = pd.read_csv("demografia.csv", decimal=".", na_values=[".", "NA", "n/a", "NaN"])
df["KRAJE"] = df["KRAJE"].str.strip()

indeks = df["2022"].idxmax()
print(df.loc[indeks, "KRAJE"], df.loc[indeks, "2022"])