#Condition simple if
age = 17
if age >= 18 : #Si la condition est vrai
    print("Vous etes majeur")

#Conditions avec IF et ELSE
age = 16 
if age >= 18 :
    print("Vous etes majeur")
else:
    print("Vous etes mineur")

#Condition IF , ELIF et ELSE 
age = 16
if age >= 21 :
    print("Vous etes majeur")
elif age >= 18 :
    print("Vous etes majeur aux US")
else:
    print("Vous etes mineur")

#Ternaire , a utilisé que pour affecté une valeur a une variable sous unee condition
age = 20
test = "majeur" if age >= 18  else "mineur" 

#Instruction Pass
nom_utilisateur = ""
if nom_utilisateur:
    print(f"Bienvenue {nom_utilisateur}")
else:
    pass

#IN
voyelles = "aeiou"
lettre = "e" 
print (lettre in voyelles)
if lettre in voyelles:
    print(f"{lettre} est une voyelles")

valeur = 42
if isinstance(valeur,int):
    print("L valeur est un int")

#Match case
valeur = 42
match valeur:
    case int():
        print("nombre entier")
    case str():
        print("chaine")
    case float() | "dimanche" :
        print("nombre décimal")
    case _:
        print("inconnu") 