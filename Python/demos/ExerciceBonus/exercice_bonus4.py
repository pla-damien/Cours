nombre = int(input("Saisir un nombre : "))
nb_depart = 0

while True:
    compteur = 0
    list_nombre = []
    for i in range(nb_depart,nombre):
        compteur += i
        list_nombre.append(i)
        if compteur > nombre:
            nb_depart +=1
            break
        elif compteur == nombre :
            print(list_nombre)
        
    break