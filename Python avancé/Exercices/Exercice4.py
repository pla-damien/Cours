class Rectangle:
    def __init__(self,longueur,largeur):
        self.longueur = longueur
        self.largeur = largeur 
    
    def perimetre(self):
        return (2*self.largeur) + (2*self.longueur)
    
    def surface(self):
        return (self.longueur*self.largeur)
    

class Pave(Rectangle):
    def __init__(self,longueur,largeur,hauteur):
        super().__init__(longueur,largeur)
        self.hauteur = hauteur

    def perimetre(self):
        permietre = (self.largeur + self.longueur+self.hauteur) * 4
        return permietre
    
    def surface(self):
        surface = (self.longueur * self.largeur * 2) + (self.largeur * self.hauteur * 2 ) + (self.longueur * self.hauteur * 2)
        return surface
    
    def volume(self):
        return self.longueur*self.largeur*self.hauteur
    
 

pave1 = Pave(5,10,15)
print(pave1.perimetre())
print(pave1.surface())
print(pave1.volume())
