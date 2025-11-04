import datetime
# Exercice :
# Écrire une fonction quelle_heure.
# Cette fonction aura un paramètre heure de type str.
# Ce paramètre aura "12h00" comme valeur par défaut.
# La fonction ne retournera aucun résultat mais affichera l'heure
# avec la fonction print().
# Exemple : quelle_heure() # résultat : "il est 12h00"
# Exemple : quelle_heure("14h00") # résultat : "il est 14h00"

#Solution 1
def quelle_heure(heure:str="12:00"):
    print(f"Il est: {heure}")

#Solution2
heure2 = lambda x="12:00" : print(f"Il est: {x}")

heure2()
quelle_heure()
quelle_heure("14:00")


