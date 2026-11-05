N = int(input("taper le nombre : "))
S = 0
for i in range(1,N+1):
    S = S + 1/i
print("la somme est :" ,S)
if N>0:
    print("le nbr est positif")
else:
    print("le nbr n'est positif")