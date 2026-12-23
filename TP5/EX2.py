F=[72,75,80,78,85,90,76,82]
print(F)
A=float(input("taper la valeur : "))
F.append(A)
print(sorted(F))
print(sorted(F,reverse=True))
S=0
for i in range(len(F)):
    if i==80:
      S==S+1
print("Le nombre de mesure egale a 80 est: ",s)
for i in range(len(F)):
    if i==90:
        print("La fr 90 existe dans la liste")
    else:
        print("la fe 90 n'est existe pas dans la liste")
T=[]
for i in range(len(F)):
    if F[i]>80:
        T.append(F[i])
        print(T)
M=(F[0]+F[1]+F[2]+F[3]+F[4]+F[5]+F[6]+F[7])/len(F)
print(M)