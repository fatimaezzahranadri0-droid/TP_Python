P=("P001","Ahmed",25,1.75,70.5)
print(P)
print("L'identifiant du patient est ",P[0])
print("le nom du patient est ",P[1])
print("age du patient est ",P[2])
print("Sa taille et son poids ",P[3] ,P[4])
print("Le nombre d'elements du tuple est ",len(P))
if "Ahmed" in P:
    print("Le nom Ahmed existe dans le tuple")
else:
    print("le nom Ahmed n'est existe pas")
    