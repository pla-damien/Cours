# Exercice :
# Écrire une fonction qui prend en paramètre :
# - prénom
# - nom
# Elle retournera une chaîne avec le prénom et le nom séparé d'un espace,
# exemple : "John Doe".
# Vous afficherez le résultat de cette fonction à l'aide de la fonction print().

var_nom = "PLA"
var_prenom = "Damien"

svar = lambda x,y : x + " " + y
def espace(nom,prenom):
     return prenom+" " + nom

print(svar(var_nom,var_prenom)) 
print(espace(var_nom,var_prenom))
