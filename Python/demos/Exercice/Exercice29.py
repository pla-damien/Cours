# Exercice :
# Écrire une fonction compter_lettre_a.
# Cette fonction prendra en paramètre une chaîne.
# Créer une boucle qui parcourt les lettres de la chaîne et compte le
# nombre de lettres égales à "a".
# La fonction renverra un entier.
# Exemple : compter_lettre_a("abba") # résultat : 2
# Exemple : compter_lettre_a("mixer") # résultat : 0
#
# Écrire une autre fonction sans boucle qui utilisera count à la place.

def compter_lettre_a(phrase:str)->int:
    compteur =0
    for lettre in phrase :
        if lettre == "a":
            compteur += 1
    return compteur

def compter_lettre_a2(phrase):
    return phrase.count("a")

print(compter_lettre_a("ction renverra un entier."))



