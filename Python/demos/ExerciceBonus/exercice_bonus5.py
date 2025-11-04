# Nombre entier

nombre_saisie = int(input("Saisir un nombre"))
booll = True

for i in range(2,nombre_saisie):
    if nombre_saisie % i == 0:
        booll = False


if booll == True:
    print(f"le nombre {nombre_saisie} est un nombre premier ")
else:
    print(f"le nombre {nombre_saisie} n'est pas un nombre premier ")

