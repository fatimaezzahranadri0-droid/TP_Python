ch = input("le mots est: ")
vd=""
for c in ch:
    vd=c+vd
if vd==ch:
    print("le mots" ,ch, "est un palindrome")
else:
    print("le mots" ,ch, "n'est pas palindrome")