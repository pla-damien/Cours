#nombre mystère
import random
nombre_mystre = random.randint(1,100)



while True:
    saisie = int(input("Saisir un nombre : "))
    if saisie < nombre_mystre:
        print("Le nombre mystère est plus grand")
    elif saisie > nombre_mystre:
        print("Le nombre mystère est plus petit")
    else:
        print("Bravo vous avez trouvé !!!")
        break
