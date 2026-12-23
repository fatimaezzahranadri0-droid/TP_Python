phrase = input("Saisir une phrase : ")

print(phrase.upper())

print(phrase.lower())

print(len(phrase))

mots = phrase.split()

print(len(mots))

voyelles = "aeiouyàâäéèêëîïôöùûüÿ"

compteur = 0

for lettre in phrase.lower():
    if lettre in voyelles:
        compteur += 1

print(compteur)

for mot in mots:
    print(mot)

if len(mots) > 0:
    plus_long = max(mots, key=len)
    print(plus_long)