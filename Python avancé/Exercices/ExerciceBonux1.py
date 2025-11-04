

class Chien():
    def __init__(self,nom:str,age:int,race:str):
        self.nom = nom
        self._age = age
        self.race = race
   

    def afficher(self,indice):
        print(f"{indice}.Nom : {self.nom} Age : {self._age} Race : {self.race}")
    
    def add_1y(self):
        self._age += 1

    

def menu():
    while True : 
        print("===MENU PRINCIPAL===")
        print("1.Voir les chiens")
        print("2.Ajouter")
        print("3.Retirer")
        print("Ajouter un ans au chien")
        print("0.Quitter")
        choix = input("Votre choix :")
    
        match choix :
            case "1":
                afficher_liste_chien()
            case "2" : 
                ajout_chien()
            case "3":
                 retirer_chien(afficher_liste_chien())
            case "4":
                ajoute_un_ans(afficher_liste_chien())
            case "0":
                break
            case _ : 
                print("Choix inconnu")


def ajout_chien():
    nom = input("Entrez le nom dun chien")
    age = input("Entrez l'age du chien")
    race = input("entrez la race du chien")
    liste_chien.append(Chien(nom,age,race))

def afficher_liste_chien():
    for chien in liste_chien:
        chien.afficher(liste_chien.index(chien))
    choix = int(input("choisissez votre chien : "))
    return choix 

def retirer_chien(indice:int):
    liste_chien.pop(indice)

def ajoute_un_ans(indice):
    liste_chien[indice].add_1y()


chien_1 = Chien("Julie",12,"Berger")
chien_2 = Chien("Orion",14,"Cavalier")
liste_chien = [chien_1,chien_2]  
menu()