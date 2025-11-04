#Exercice 30

def verification_adn(sequence:str)->bool:
    for lettre in sequence:
        if lettre not in ["a","t","c","g"]:
            return False 
    return True

def saisie_adn():
    saisie = input("Saisir une séquence ADN: ")
    while verification_adn(saisie) == False:
        saisie = input("Séquence incorrect recomencez:")
    
    return saisie

def proportion(soussequence:str,sequence3:str):
    nombre_sous_sequence = sequence3.count(soussequence)
    return nombre_sous_sequence


Sequence_adn = saisie_adn()
chaine_adn = input("saisir une chaine a rechercher: ")

print(f"La chaine est présente {proportion(chaine_adn,Sequence_adn)} fois")

