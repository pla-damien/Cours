#---------------------Variables-----------------------------------
#Liste des notes récupéré
notes = []

#---------------------Zone Fonction -------------------------------
def saisie_note(nbnotes:int)->list:
    #Liste temporaire de notes
    liste_notes = []
    #si la personne ne sait pas combien de note elle va saisir
    if nbnotes == 0 :
        while True:
            note = int(input("Veuillez entrer une note entre 0 et 20 compris (une note négative stoppera la saisie) :"))
            if note > 0 :
                liste_notes.append(note)
            else:
                break
    #si la personne sait combien de note elle va saisir
    else:
        for i in range(nbnotes):
            note = int(input("Entrez une note(2) :"))   
            liste_notes.append(note)
    
    return liste_notes
            
            
#Fonction affichant le menu et récupère le choix de l'utilisateur
def choix_menu():
    choix =input("Choisissez une option : \n" \
        "Tapez '1' pour avoir la note maximum. \n" \
        "Tapez '2' pour avoir la note minimum. \n" \
        "Tapez '3' pour avoir la moyen.\n" 
        "Tapez '0' pour terminer. \n")
    return choix

#------------------------------------------------------------------

#--------------------------Debut programme-------------------------
reponse = input("Savez vous combien de note vous allez saisir ? O/N ")
if reponse == "O":
    nombre_note = int(input("Entrez le nombre de note prévue: "))
elif reponse == "O":
    nombre_note = 0
else :
    nombre_note = 0

#Appelle la fonction de saisie de note et les affectent a "notes"
notes = saisie_note(nombre_note)

#Affiche un menu a choix multiple
while True :
    choix =choix_menu()
    match choix:
        case "1": 
            print(f"La note maximale est de {max(notes)}/20") 
        case "2":
            print(f"La note minimale est {min(notes)}/20")
        case "3":
            print(f"La moyen est de {sum(notes)/len(notes)}/20")
        case "0":
            print("Vous êtes sorti du programme")
            break
        case _:
            print("caractère inconnu, recomencez ")












