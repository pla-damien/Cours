class Gateau():
    #Constructeur
    def  __init__(self,nom,temp_cuisson,liste_ingredient,etape_recette,nom_createur):
        self.nom = nom
        self.temps_cuisson = temp_cuisson
        self._liste_ingredient = liste_ingredient
        self.etape_recette = etape_recette
        self.nom_createur = nom_createur

    #Get liste_ingredient
    @property
    def liste_ingredient(self):
        return self._liste_ingredient
    #set liste_ingredient
    @liste_ingredient.setter
    def liste_ingredient(self,value):
        self._liste_ingredient = value

listeingre = ["farine","oeuf","chocolat"]
recette = ["preparer","cuir","manger"]

mon_gateau = Gateau("eclair",10,listeingre,recette,"Damien")

print(mon_gateau.liste_ingredient,mon_gateau.etape_recette)