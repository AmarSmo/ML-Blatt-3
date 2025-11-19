import pandas as pd

# Aufgabe 2a)
#wir legen eine Variable fname an die den String specihert
fname = "bundeslaender.txt"
bundeslaender = pd.read_csv(fname, sep = r"\s+", header=0, names = ["land",  "area", "male", "female"])
#Wir legen neue Spalten an für population und density
bundeslaender["population"] = bundeslaender["male"] + bundeslaender["female"]
bundeslaender["density"] = bundeslaender["population"] / bundeslaender["area"]
print(bundeslaender.head())

# Aufagbe 2b)
# Wir speichern alle Zeilen wo mehr Frauen sind, in die variable frauen
frauen = bundeslaender[bundeslaender["female"] > bundeslaender["male"]]
print("\n", frauen)

# Aufagbe 2c)
density = bundeslaender[bundeslaender["density"] > 1]
print("\n", density)