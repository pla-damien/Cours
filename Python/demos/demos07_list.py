#Déclaration d'un list
fruit = ["Pomme","Banane","Orange","Mangue","Ananas"]

print(fruit) #Tous
print(fruit[0]) #Premier élément
print(fruit[-1]) #Dernier élément, par de la fin

#Modification d'un élément
fruit[1] = "Fraise"
print(fruit)

#Ajout d'un élément
fruit.append("Cerise") #Ajoute a la fin 
fruit.insert(2,"Kiwi") #Ajoute a un index donnée
print(fruit)

#Supprimer
fruit.remove("Mangue")#Supprime la première occurence
print("Aprés suppression : ",fruit)

dernier_fruit = fruit.pop() #supprime et retourne le dernier element

#Extend
autre_fruit = ["Framboise","Myrtille"]
fruit.extend(autre_fruit)
print("Après extension : ",fruit)

#Count
fruit.append("Pomme") #ajoute un doublon
nombre_de_pommes = fruit.count("Pomme")
print("Nombre de pomme : ",nombre_de_pommes)

#Extraction d'une "sous listte" avec le slicing 
print(fruit[1:4]) #Affiche 'linterval
print(fruit[:3]) #Affiche de 0 a 3 
print(fruit[::2]) #Affiche avec un pas de 2

#Sort
fruit.sort() #Tri la list par ordre Alph ou croissant 
print(fruit)

#Parcourir une list
for frui in fruit:
     print(frui)
   

