import pandas as pd
# Aufgabe 3a)
# Freq B für Buissnes days, filtert alle wochentage 
wochenTage = pd.date_range(start="2025-12-24", end="2026-01-06", freq="B")

print(wochenTage)
print("Es gibt", len(wochenTage), "Wochentage in dem Zeitraum")

# Aufgabe 3b)
alleTage = pd.date_range(start="2025-12-24", end="2027-01-06", freq="D")
sonntage = [d for d in alleTage if d.weekday() == 6 and d.day == 1]

print("\n", sonntage)
print("Es gibt", len(sonntage), "Sonntage die in dem Zeitraum der anfagn des Monats sind")