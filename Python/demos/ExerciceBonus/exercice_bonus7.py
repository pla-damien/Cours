saisie = int(input("Saisir un nombre : "))
factoriel = 1
list_nombre = []


for i in range(1,saisie+1):
    factoriel = factoriel * i
    list_nombre.append(str(i))

print(f"{saisie}! = {'x'.join(list_nombre)}")
print(f"La factoriel de {saisie} est : {factoriel}")
