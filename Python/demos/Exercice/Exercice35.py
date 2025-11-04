def operation(a:int,b:int)->list:
    somme = a + b
    differenece = a - b
    quotien = a / b
    produit = a * b
    return somme,differenece,quotien,produit


nombre1 = int(input("Saisissez votre premier nombre"))
nombre2 = int(input("Saisissez votre deuxième nombre"))

print(f"La somme des deux nombres est : {operation(nombre1 ,nombre2)[0]} \n" 
      f"La différence des deux nombres est : {operation(nombre1 ,nombre2)[1]} \n"
      f"Le quotient des deux nombres eset : {operation(nombre1 ,nombre2)[2]} \n" \
      f"Le produit des deux nombres est : {operation(nombre1 ,nombre2)[3]} \n")

#OU

somme,different,quotien,produit = operation(nombre1 ,nombre2)