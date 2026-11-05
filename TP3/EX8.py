ch=input("taper la chaine : ")
c=input("taper le caractére : ")
s=0
for i in ch:
    if c==i:
        s=s+1
print("le nbr d'occurrences de ",c,"dans la chaine est: ",s)