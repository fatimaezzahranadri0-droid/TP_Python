equipements = {
    "ECG001": "Fonctionnel",
    "IRM001": "En maintenance",
    "SCN001": "Fonctionnel",
    "ECH001": "Hors service"
}

print(equipements)

print(equipements["IRM001"])

equipements["DEF001"] = "Fonctionnel"

equipements["ECH001"] = "En maintenance"

del equipements["SCN001"]

for cle, valeur in equipements.items():
    if valeur == "Fonctionnel":
        print(cle, valeur)

print(len(equipements))

compteur = 0

for valeur in equipements.values():
    if valeur == "Fonctionnel":
        compteur += 1

print(compteur)