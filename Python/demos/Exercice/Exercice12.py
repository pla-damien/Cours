nombre1 = int(input("Saisir le premier nombre"))
nombre2 = int(input("Saisir le deuxième nombre"))
nombre3 = int(input("Saisir le troisième nombre"))

if (nombre1 - nombre2 > 0) and (nombre1 - nombre3 > 0):
    print(f"La valeur maximal est  {nombre1}")
elif (nombre2 - nombre1 > 0) and (nombre2 - nombre3 > 0):
   print(f"La valeur maximal est  {nombre2}")
else:
    print(f"La valeur maximal est {nombre3}")

#Autre solution
print(f"La valeur maximale est : {max(nombre1,nombre2,nombre3)}")
