mois = int(input("Saisir le nombre d'un mois"))

match mois :
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        print("31 jours")
    case 4|6|9|11:
        print('30 jours')
    case 2 :
        print ("fevrier")
    case _:
        print("autres")
        
