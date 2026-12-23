ch = input("Donner la chaine principale : ")
mot = input("Donner le motif : ")

trouve = False

for i in range(len(ch) - len(mot) + 1):
    nb = 0

    for j in range(len(mot)):
        if ch[i + j] == mot[j]:
            nb = nb + 1
        else:
            break

    if nb == len(mot):
        print("Motif trouve a la position", i + 1)
        trouve = True

if trouve == False:
    print("Motif non trouve")
