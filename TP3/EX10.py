N = input("taper le nombre: ")
s=0
f=1
for c in N :
    f=1
    for i in range(1,int(c)+1):
     f=f*i
    s=s+f
if s==int(N):
   print("le nombre est fort")
else :
   print("le nombre n'est pas fort")