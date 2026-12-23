n=int(input("taper le nombre: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        p=i*j
        print(f"{p:4d}" ,end="")
    print()