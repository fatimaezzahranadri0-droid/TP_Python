quantite = int(input("Donner la quantité : "))
prix_unitaire = float(input("Donner le prix unitaire : "))

prix_total = quantite * prix_unitaire
reduction = prix_total * 0.15
prix_final = prix_total - reduction

print("Prix total avant réduction =", prix_total)
print("Montant de la réduction =", reduction)
print("Prix final à payer =", prix_final)
