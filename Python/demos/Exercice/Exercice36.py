list_adress = []
list_habitant = []

#Permet de saisir et d'ajouter dans la liste une adresse
def ajoute_adresse(list_adress):
    while True :
        numero = input("Sasissez le numéro de la voie : ")
        complement = input("Saisissez le complément : ")
        intitule = input("Saisissez le nom de la voie : ")
        commune = input("Saisissez la commune : ")
        cp = input("Saisissez le code postal : ")
        new_adress = {"numero" : numero, "complement" : complement,"intitul":intitule,"commune" : commune,"code_postal" : cp}
        list_adress.append(new_adress)
        choix = input("Voulez vous saisir une autre adresse ?O/N")
        if choix == "N":
            break

#Permet de modifier un element du dictionnaire
def edit_adress(indice:int,element:str):
    new_valeur = input(f"Entré la nouvelle valeur pour {element}")
    list_adress[int(indice)][element] = new_valeur


def delete_adress(list_adress,indice:int):
    list_adress.pop(int(indice))
    return list_adress


def afficher_adress(list_adress,indice:int):

    return f"Numéro :{list_adress[indice]["numero"]}, complement : {list_adress[indice]["complement"]},intitule : {list_adress[indice]["intitul"]}"
    



def menu_choix():
    print("Choisir : option : \n 1.Ajouter\n2.Éditer\n3.Supprimer\n4.Visualiser\n5.Quitter")
    choix = input("Votre choix :")
    return choix


def menu_editer():
    print("Saisissez l'indice de l'adresse que vous voulez editer :\n")
    for i in range(len(list_adress)):
        print(f"Sasir {i} pour : {afficher_adress(list_adress,i)}")
    choix = input("Votre choix : ")
    menu_element_editer(choix)

def menu_element_editer(indice):
    print("Quelle élément souhait vous modifier ?")
    print("numero\ncomplement\nintitule\ncommune\.code_postal")
    choix = input("Votre choix :")
    edit_adress(indice,choix)


def menu_supprimer():
    print("Saisissez l'indice de l'adresse que vous voulez supprimer :\n")
    for i in range(len(list_adress)):
        print(f"Saisir {i} pour : {afficher_adress(list_adress,i)}")
    choix = input("Votre choix : ")
    delete_adress(list_adress,choix)

def habitant(list_habitant):
    nom = input("Saisir le nom : ")
    prenom = input("Saisir le prenom : ")
    date_naissance = input("Saisir la date de naissance")
    for i in range(len(list_adress)):
                print(f"Saisir {i} pour : {afficher_adress(list_adress,i)}")
    adress = input("Votre choix : ")
    new_habitant = {"nom" : nom,"prenom":prenom,"date":date_naissance}
    list_habitant.append = new_habitant



while True:
    choix_user = menu_choix()
    match choix_user:
        case "1":
            ajoute_adresse(list_adress)
        case "2":
            menu_editer()
        case "3":
            menu_supprimer()
        case "4":
             for i in range(len(list_adress)):
                print(f"{afficher_adress(list_adress,)}")
        case "5":
            break
