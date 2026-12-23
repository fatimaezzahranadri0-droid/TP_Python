resultat = ("ECG001", "Patient A", 78, "Normal")

id, patient, frequence, resultat_ecg = resultat

print(id)
print(patient)
print(frequence)
print(resultat_ecg)

frequence, patient = patient, frequence

nouveau = (id, 78, resultat_ecg)

date = ("18/12/2026",)

final = nouveau + date

print(final)