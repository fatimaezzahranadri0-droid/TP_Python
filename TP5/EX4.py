A=[36.8,37.2,37.0,36.9]
B=[37.1,38.0,37.5,37.3]
C=A+B
print(C)
M=(A[0]+A[1]+A[2]+A[4])/len(A)
print("La moyenne de mesure du patient A est : ",M)
m=(B[0]+B[1]+B[2]+B[3])/len(B)
print("La moyenne du patient B est : ",m)
print("la valeur maximale est : ",max(C))
print("LA VALEUR MINIMALE EST : ",min(C))
for i in range(len(C)):
    if C[i]>37.5:
        print(C[i])
        break
sorted(C)


