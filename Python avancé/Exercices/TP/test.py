liste_grille = []
def grille(hauteur,largeur):
    list_etage = []
    for i in range(1,hauteur+1):
        list_etage.append(i)
    for y in range(1,largeur+1):
        liste_grille.append(list_etage)

# hauteur = int(input("hauteur : "))
# largeur = int(input("largeur : "))

grille(8,6)

for i in range(1,len(liste_grille)):
    for y in range(len(liste_grille[1])):
        print(f"{i}.{liste_grille[i][y]}")

x0 = 3
y0 = 5

# print(f"largeur :{len(liste_grille)}")
# print(f"hauteur : {len(liste_grille[1])}")
for i in range(x0):
    liste_grille.pop(x0)
    print(f"largeur : {len(liste_grille)}")
    print(f"hauteur : {len(liste_grille[1])}")


for i in range(1,len(liste_grille)):
    for y in range(len(liste_grille[1])-1,y0-2,-1):
        liste_grille[i].pop(y)
        print(liste_grille)
        print(f"{y0},{len(liste_grille[1])}")



   
        