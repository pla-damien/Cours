capital = 10000
taux = 0.04
capital_final = capital * 2
compteur = 0 

while capital <= capital_final:
    capital = capital * (1+taux)
    compteur += 1
    print(f"{capital}")
    
print(f"Il faudra {compteur} année pour doubler le capital ")    