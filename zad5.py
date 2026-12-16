import pandas as pd

studenci = pd.DataFrame({
    "Nr_albumu": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Ocena": [4.5, 3.0, 5.0, 4.0, 2.5],
    "Wiek": [22, 21, 24, 23, 25]
})

print(studenci[studenci["Ocena"] > 4])
print(studenci.sort_values("Wiek"))
print(studenci.groupby("Ocena")["Wiek"].mean())

poprawa = pd.DataFrame({
    "Nr_albumu": [2, 5],
    "Ocena_poprawa": [4.0, 3.0]
})
protokol = pd.merge(studenci, poprawa, on="Nr_albumu", how="left")
print(protokol)

protokol.to_csv("studenci.csv", index=False)
wczytane = pd.read_csv("studenci.csv")
print(wczytane)
print(wczytane.equals(protokol))

studenci.loc[len(studenci)] = [6, "Ewa", "Mazur", 5.0, 22]
print(studenci)
print(studenci["Ocena"].unique())
print((studenci["Ocena"] == 5).sum())