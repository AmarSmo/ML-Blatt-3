import pandas as pd

# Aufgabe 1
fname = "countries_population.csv"
countriesPopulation = pd.read_csv(fname, sep = r"\s+", thousands = ",", quotechar = "'", header = None, names = ["Country", "Population"])
countriesPopulation = countriesPopulation.set_index("Country")
print(countriesPopulation.head())