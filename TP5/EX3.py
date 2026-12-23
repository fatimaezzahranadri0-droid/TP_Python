E=["ECG","IRM","Scanner","Echographe","moniteur multiparametrique"]
print(E)
E.append("Defibrillateur")
E.pop(2)
if "ECG" in E:
    print("Le mots ECG existe dans la liste")
else:
    print("le mots ECG n'est existe pas dans la liste")
for c in E:
    if len(c)>8:
        print(c)
print("le nombre totale d'equipement est: ",len(E))
T=E.copy()
print(E)
print(T)