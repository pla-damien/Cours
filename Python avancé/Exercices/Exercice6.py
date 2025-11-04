from abc import ABC,abstractmethod

class Vehicule(ABC):
    def __init__(self,nom,marque):
        self.nom = nom
        self.marque = marque

    def __str__(self):
        return f"Le véhicule {self.nom} de marque {self.marque}"
    

class Motorise(ABC):
    @abstractmethod
    def  demarrer():
        pass

class Electrique(ABC):      
    @abstractmethod
    def recharger():
        pass

class Volant(ABC):
    @abstractmethod
    def decoller():
        pass
    @abstractmethod
    def atterrir():
        pass

class Flottant(ABC):
    @abstractmethod
    def naviguer(self):
        pass

class Voiture(Vehicule,Motorise):
    def __init__(self,nom,marque):
        super().__init__(nom,marque)

    def  demarrer(self):
        print(f"Je démarre ma {self.marque}")


class VoitureHybride(Vehicule,Motorise,Electrique):
    def __init__(self,nom,marque):
        super().__init__(nom,marque)
    def recharger(self):
        print(f"Je recharge ma {self.marque}... .")
    def demarrer(self):
        print(f"Je demarre ma {self.marque}")

class Hydravion(Vehicule,Flottant,Volant):
    def __init__(self,nom,marque):
        super().__init__(nom,marque)
    def naviguer(self):
        print(f"Je navique sur mon {self.marque}")
    def decoller(self):
        print(f"Je decolle sur mon  {self.marque}")
    def atterrir(self):
        print(f"J'atterie avec mon {self.marque}")
    
 
voiture1 = Voiture("Astra","OPEL")
hybride1 = VoitureHybride("M2","TESLA")
hydr1 = Hydravion("Joel","HYDRA")

print(voiture1.__str__())
voiture1.demarrer()
print("="*20)
print(hybride1.__str__())
hybride1.demarrer()
hybride1.recharger()
print("="*20)
print(hydr1.__str__())
hydr1.decoller()
hydr1.atterrir()
hydr1.naviguer()