taille_base = 0.1
taille_attendu = 400000
compteur = 0

while taille_base <= taille_attendu:
    taille_base= taille_base * 2
    print(taille_base)
    compteur +=1

print(f"il faudrat plier la feuille : {compteur} fois")

taille_base = 400000
taille_attendu = 0.1 
compteur = 0

while taille_base >= taille_attendu:
    taille_base= taille_base / 2
    print(taille_base)
    compteur +=1

print(f"il faudrat deplier la feuille : {compteur} fois")