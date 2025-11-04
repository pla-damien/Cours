liste_participant = ["Anakin","Seboullba","Jabba"]

#Fonction qui déplace le premier en dernier
def panne_moteur(liste_participant):
    premier = liste_participant[0] 
    liste_participant.pop(0)
    liste_participant.append(premier)
    return liste_participant

#Fonction qui échange les place du premier et du deuxième
def passe_en_tête(liste_participant:list):
    liste_participant[0],liste_participant[1] =liste_participant[1],liste_participant[0]
    return liste_participant

#Fonction qui inverse la place du dernier et de l'avant dernier
def sauve_honneur(liste_participant:list):
    taille_liste = len(liste_participant)
    liste_participant[taille_liste -1],liste_participant[taille_liste -2] =liste_participant[taille_liste - 2],liste_participant[taille_liste- 1]
    return liste_participant

#Fonctiontion qui supprime le premier elément de la liste
def tir_blaster(liste_participant:list):
    liste_participant.pop(0)
    return liste_participant

#Fontion qui ajoute un module a la fin de la liste 
def retour_inattendu(liste_participant:list,participant:str):
    liste_participant.append(participant)
    return liste_participant

print(liste_participant)
panne_moteur(liste_participant)
print()
print(liste_participant)
sauve_honneur(liste_participant)
print(liste_participant)
print()
tir_blaster(liste_participant)
print(liste_participant)
print()
retour_inattendu(liste_participant,"JarJar")
print(liste_participant)


