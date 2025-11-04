# Le commentaires
# CTRL+: permet de mettre en commentaire  
# ''' -> permet de faire de la documentation(DocString)

#Print
print("Hello World !!!")
#Pour lancer mon scrypt, j'ouvre un terminal : Python demo01_variables.py

#print saut de ligne
print("""Hello
      World
      !!!""")

#Enchaine les print / print multiple avec esapce
print(1,"test",1.9)

#Variables
ma_variable = 8
print(ma_variable)

#Variables numérique
var = 23 #int
var2 = 23.12
#type() permet de récupérer le type de ma variables
print(type(var),type(var2))

#Variables String
var = "23.0" #str
print(var)
print(type(var))

#Variables booleen
var = True #Attention au "T" majuscules 
print(type(var))

#Les comparaisons renvoie un type bolléen
print(4 < 5) #Renvoie True
print(5 == 5) #Attention == est utilisé pour les comparaisons
print(5 != 5) # Différent de

# input 
print("Saisir un entier : ")
ma_variable = input() #Renvoie une chaine de caractère
print("ma_variable = ",ma_variable)

#Le cast permet de changer le type de la variable
var_int = int(ma_variable) #Transforme un str en int

#input sur une ligne 
variable =    input("Saisir un nombre : ")