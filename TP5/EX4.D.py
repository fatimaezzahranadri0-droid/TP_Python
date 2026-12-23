patients = {
    "P001": {
        "nom": "Ahmed",
        "age": 25,
        "temperature": 37.1
    },
    "P002": {
        "nom": "Sara",
        "age": 30,
        "temperature": 36.8
    },
    "P003": {
        "nom": "Youssef",
        "age": 40,
        "temperature": 37.5
    }
}

for id, infos in patients.items():
    print(id, infos)

print(patients["P002"]["nom"])

print(patients["P003"]["temperature"])

patients["P004"] = {
    "nom": "Salma",
    "age": 22,
    "temperature": 36.9
}

patients["P001"]["age"] = 26

somme = 0

for infos in patients.values():
    somme += infos["temperature"]

moyenne = somme / len(patients)

print(moyenne)

for id, infos in patients.items():
    if infos["temperature"] > 37.0:
        print(id, infos["nom"])

print(len(patients))