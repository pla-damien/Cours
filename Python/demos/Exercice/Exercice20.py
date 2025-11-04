max_valeur = int(input("Saisir un nombre : "))
for i in range(6):
    saisie = int(input("Saisir un nombre : "))
    if saisie < max_valeur:
        continue
    else:
        max_valeur = saisie

print(f"Le nombre le plus grand était {max_valeur}")
max_valeur = 12
max_valeur = max(max_valeur,10)
print(max_valeur)

#Autre solution
max_nombre = max(float(input("Saisir un nombre")) for _ in range(6))