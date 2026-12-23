L=[36,8,37.1,37.5,38.2,37.9,37.4]
print(L)
print(L[0])
print(len(L)-1)
print(L[2])
L.append(37.2)
print("La liste des temperature est : ",L)
L[1]=37.0
print("la liste modifier est : ",L)
for i in range (len(L)):
    if L[i]== 38.2:
     L.pop(i)
     break
print("La liste apres la suprimmation est : ",L)
print("Le nombre de temperature enregistrees est: ",len(L))
S=0
for i in range(len(L)):
    S=S+L[i]
M=S/len(L)
print("la tempurature moyenne est : ",M)
print("La temperature maximale est : ",max(L))
print("La temperature minimale est : ",min(L))
for i in range(len(L)):
    if L[i]>37.5:
        print("Les valeurs superieurs a 37.5 sont: ",L[i])
    