nombre_chapitre = int(input("Saisir un nombre de chapitre : "))
nombre_souschapitre = int(input("saisir un nombre de sous chapitre : "))

for i in range(nombre_chapitre):
    print(f"Chapitre {i+1}")
    for y in range(nombre_souschapitre):
        print(f"    Sous.partie {i+1}.{y+1}")
