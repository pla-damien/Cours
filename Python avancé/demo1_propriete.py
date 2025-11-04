class Chien():
    #constructeur
     def __init__(self,nom,age, race):
          self.nom = nom #attribut public
          self._age = age #atttribut protected (class et sous class)
          self.__race = race #attribut private
    
     def aboyer(self,texte):
          print(f"{self.nom} aboie sur {texte}")

     @property
     def age(self):
          return self._age
     
     @age.setter
     def age(self,value):
          if value > 0 and value < 20 : #Permet de verifier que l'age est logique
              self._age = value 

     def get_race(self):
          return self.__race
     

chien_1 = Chien("Rex",12,"Berger")
print(chien_1.age)
chien_1.age = 10 
print(chien_1.age)
print(chien_1.get_race)
     