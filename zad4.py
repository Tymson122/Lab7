import pandas as pd

pracownicy = pd.DataFrame({
    "ID": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Stanowisko": ["Manager", "Programista", "Konsultant", "Programista", "Manager"],
    "Wiek": [35, 28, 40, 30, 45],
    "Pensja": [8000, 4500, 6000, 5500, 7000]
})

print(pracownicy[pracownicy["Pensja"] > 5000])
print(pracownicy.sort_values("Wiek"))
print(pracownicy.groupby("Stanowisko")["Pensja"].mean())

awanse = pd.DataFrame({
    "ID": [2, 4],
    "Nowe_stanowisko": ["Konsultant", "Manager"]
})
polaczone = pd.merge(pracownicy, awanse, on="ID", how="left")
print(polaczone)

polaczone.to_csv("pracownicy.csv", index=False)
wczytane = pd.read_csv("pracownicy.csv")
print(wczytane)
print(wczytane.equals(polaczone))