caractere = input("Sasir un caractère")

match caractere:
    case caractere.isdigit():
        print(f"{caractere} est un nombre entier")
    case caractere.isalpha():
        print(f"{caractere} est une lettre de l'alphabet")
    case _:
        print("Caractère inconnu")

    
    
