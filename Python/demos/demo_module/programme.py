import mon_module

print(mon_module.saluer("Damien"))

print("Valeur de la variable __Name__ dans programme.py",__name__)

from random import randint
print("nombre aléatoir entre 1 et 10 :",randint(1,10))

import datetime as dt 
print("La date est :",dt.datetime.now())  