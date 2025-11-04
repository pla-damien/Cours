#Fonction sans paramètre ni valeur de retour
def saluer():
    print("Bonjour tous le monde")

saluer() # affiche "Bonjour tous le monde"

#Fonction avec Paramètre
def saluer_personne(nom):
    print(f"Bonjour {nom} !")
saluer_personne("Toto") #Affiche "Bonjour Toto !"

#Fontion avec retour de valeur
def addition(a,b):
    return a+b
resultat =addition(5,2)
print(resultat)

#Paramètre avec valeur par défaut
def bienvenue(nom="Invité"):
    print(f"Bienvenue {nom}")
bienvenue("bob") #Bienvenue bob
bienvenue() #Bienvenue Invité

#Fonction en precisant les type des argument en retour 
def somme_nom(nom:str,nbr1:int,nbr2:int=42):
   print(f"Bonjour {nom}, je fais la somme de {nbr1} et {nbr2} et vous renvoie le retour")
   return nbr2 + nbr1
result = somme_nom("Damien",52,47)

def greet(nom:str)->str:
    """
    Cette fonction prend un nom en entré et affiche un message de
    bienvenue 
    :param name:str ,le nom de la personne
    :return str ,  renvoie le message de bienvenue
    """
    return f"Bonjour {nom}"

print(greet.__doc__) #Affiche dans le console la doc contenue entre  """ """


 #Synthaxe d'une fonction lambda
 # lambda paramètre: expression

 #Exemple classique d'une fonction normale pour addtionner deux nombre :
def addition_normal(x,y):
   return x+y
  
#Equivalent en lambda
addition_lambda = lambda x,y : x+y


