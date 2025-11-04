jour = int(input("Saisir le nombre d'un jour : "))

match jour:
    case 1 :
        print("Lundi")
    case 2 :
        print("Mardi")
    case 3 :
        print("Mercredi")
    case 4 :
        print("Jeudi")
    case 5 :
        print("Vendredi")
    case 6 :
        print("Samedi")
    case 7 :
        print("Dimanche")
    case _:
        print("Jour inconnu")
       