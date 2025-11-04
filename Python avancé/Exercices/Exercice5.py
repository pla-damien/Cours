from abc import ABC,abstractmethod
import math

class Forme(ABC):
    def __init__(self,nom):
        self.nom=nom


    @abstractmethod
    def calculer_aire(self):
        pass

    @abstractmethod
    def calculer_perimetre(self):
        pass

    def info(self) :
        print(self.nom)
                

class Rectangle(Forme):
    def __init__(self,longueur,largeur,nom):
        self.longueur = longueur
        self.largeur = largeur 
        super().__init__(nom)

    def calculer_aire(self):
        return self.longueur*self.largeur
    
    def calculer_perimetre(self):
         permietre = (self.largeur + self.longueur) * 4
         return permietre

class Cercle(Forme):
    def __init__(self,rayon,nom):
        self.rayon = rayon 
        super().__init__(nom)
    
    def calculer_aire(self):
        return math.pi * self.rayon * self.rayon
    
    def calculer_perimetre(self):
        return 2 * math.pi * self.rayon
 
rectangle1= Rectangle(5,10,"rectangle")
print(f"L'air du {rectangle1.nom} est : {rectangle1.calculer_aire()}")
print(f"Le périmètre du {rectangle1.nom} est : {rectangle1.calculer_perimetre()}")
rectangle1.info()

cercle1= Cercle(15,"Cercle")
print(f"L'air de mon cercle est : {cercle1.calculer_aire()}")
print(f"Le perimètre de mon cercle est : {cercle1.calculer_perimetre()}")