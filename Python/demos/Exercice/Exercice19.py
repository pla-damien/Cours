age = int(input("Saisir un age : "))
salaire = int(input("Saisir un salaire : "))
anneXP = int(input("Saisir le nombre d'année d'expérience"))

verif_age = True if age <= 30 else False
verif_salaire = True if salaire > 40000 else False
verif_annee = True if anneXP < 5 else False

if verif_age:
    print("Vous êtes trop jeune")

if verif_salaire:
    print("Vous etes trop chère")

if verif_annee:
    print("Vous manquez d'expèrience")