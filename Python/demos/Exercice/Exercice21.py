population = int(input("Entrez une population : "))
taux = int(input("Saisir un taux : "))/100
population_vise = int(input("Saisir la population visé : "))
compteur = 0

while population_vise > population :
    population *= (1+taux)    
    compteur +=1

print(f"La population visé sera atteint dans {compteur} ans")

 