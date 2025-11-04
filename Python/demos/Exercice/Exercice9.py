from math import pi
rayon = input("Saisir un rayon")
hauteur = input("Saisir une hauteur")

volume = 1/3 * pi * (int(rayon)**2) * int(hauteur)
volume=round(volume)
print(f"Le volume du cone est d'environ : {volume}cm3")

   