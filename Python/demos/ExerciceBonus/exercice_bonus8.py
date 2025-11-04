#pyramide

nb_ligne = int(input("Saisir un nombre de ligne : "))
sapin = ""
espace = " "
etoile = "*"
nb_espace = 15
nb_etoile=1

for i in range(1,nb_ligne+1):
    sapin =sapin + espace * nb_espace + etoile * nb_etoile +"\n"
    nb_espace -=1
    nb_etoile += 2
    
print(sapin)