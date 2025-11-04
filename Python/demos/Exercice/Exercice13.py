Caractere = input("Saisir un caractère : ").lower()
voyelle = "aeiou"


if Caractere in voyelle:
    print("C'est une voyelle") 
else:
    print("C'est une consonne")

#autre solution
print("Le caractère saisie est une voyelle" if input("Saisir un caractère : ").lower() in "aeiou" else"C'est une consonne")