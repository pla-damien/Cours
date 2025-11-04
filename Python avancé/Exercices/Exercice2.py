class Compte():
    #Constructeur
    def __init__(self,numero_compte,nom,solde):
        self.numero = numero_compte
        self.nom = nom
        self.solde = solde


    #Permet de transferer de l'argent a un autre "Compte"
    def versement(self,montant:int,compte:Compte):
        self.solde -= montant
        compte.solde += montant
    #Permet de retirer de l'argent du solde
    def retrait(self,montant):
        self.solde -= montant
    #Permet d'ajouter 5% d'agios
    def agios(self,taux):
        taux = taux/100
        self.solde -= self.solde * taux
    #Permet d'afficher les informations du compte
    def Afficher(self):
        print(f"Numéro de compte : {self.numero} \n Nom : {self.nom}\nSolde : {self.solde}")
 

compte1 = Compte("1","PLA",1000)
compte2 = Compte("2","PAPLA",1000)

compte1.versement(500,compte2)
compte1.Afficher()
compte2.Afficher()