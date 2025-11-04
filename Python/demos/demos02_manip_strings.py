#Concatenation
str1 = "chaine 1"
str2 = "chaine 2"
str3 = "chaine 3"

print(str1)
print(str2)
print(str3)

#concatene str1 et str2
print(str1 +" "+ str2)

#Concatenation avec des entiers
mon_entier = 25
ma_chaine = "J'ai "
ma_chaine2 = " ans"
print(ma_chaine + str(mon_entier)+ ma_chaine2)

#Chaine formaté
#.format
prenom = "Toto"
ma_chaine_formatee = "J'ai {0} ans et je m'apelle {1} (age = {0})".format(mon_entier,prenom) #ancienne façon
print(ma_chaine_formatee)
ma_chaine_formatee2 = f"J'ai {mon_entier} ans et je m'apelle {prenom} (age = {mon_entier})" #Nouvelle façon
print(ma_chaine_formatee2)

#Caractère speciaux
#Retour a la ligne \n 
chaine = "ligne 1 \n ligne 2 \n ligne3"
print(chaine)

#tabulation \t
chaine = "ligne 1\tligne 2\tligne3"
print(chaine)

#Les guillemets
chaine = "il a dit : \"Attention\""
print(chaine)

#Découpage de chaine
chaine = "abcdefghi"

#Récupérer un seul caractère avec son indice
print(chaine[5]) #recupere la lettre "f" 


#Découper une chaine avec un début et un fin 
print(chaine[0:5]) #recupere les 5 premieres lettres
print(chaine[:5])  #recupere les 5 premieres lettres
print(chaine[2:4])  #Affiche "cd"
print(chaine[-5])  #Affiche "h"
