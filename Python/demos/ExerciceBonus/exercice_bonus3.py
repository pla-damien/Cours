taux = 0.89
population = 96809
population_vise = 120000

def nb_annee(nb_habitant:int,taux:float,nb_vise:int):
    compteur = 0
    while nb_habitant < nb_vise :
        nb_habitant = nb_habitant * taux
        compteur += 1
        print(f"{nb_habitant} {compteur} {nb_vise}")
    return compteur

nb_annee2 = nb_annee(population,taux,120000)
print(f"Il faudra {nb_annee2} pour atteindre cette populationn")
