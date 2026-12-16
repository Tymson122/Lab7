import pandas as pd

df = pd.read_csv("demografia.csv", decimal=".", na_values=[".", "NA", "n/a", "NaN"])
df["KRAJE"] = df["KRAJE"].str.strip()

maksima = df.drop(columns="KRAJE").max()
rok = maksima.idxmax()
indeks = df[rok].idxmax()
print(df.loc[indeks, "KRAJE"], rok, maksima.max())