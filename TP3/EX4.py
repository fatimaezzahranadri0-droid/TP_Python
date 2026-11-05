x = int(input("taper le nombre : "))
d =0
for i in range(1,x+1):
    if x%i==0:
      d =d+i
if d==x:
   print("nbr parfait")
else:
   print("nbr non parfait")