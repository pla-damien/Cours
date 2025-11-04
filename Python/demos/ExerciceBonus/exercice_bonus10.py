import string

def alphabet(param:str):
    if param =="lower":
        return string.ascii_lowercase
    elif param == "upper":
        return string.ascii_uppercase
    
def menu():
    choix = input("Taper 'upper' pour avoir l'alphabet en majuscule \n Taper 'lower' pour avoir l'alphabet en minuscule\n")
    return choix

print(alphabet(menu()))
