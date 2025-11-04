class WaterTank():
    poid_total = 0
    volume_eau_tot = 0 

    def __init__(self,poids:int,capacite_max:int,niveau_remplissage:int):
        self.poids = poids
        self.capacite = capacite_max
        self.niveau_remplissage = niveau_remplissage
        WaterTank.poid_total += poids
        WaterTank.volume_eau_tot += niveau_remplissage


    
    def ajout_eau(self,value):
         niveau = self.niveau_remplissage
         self.niveau_remplissage += value
         if self.niveau_remplissage > self.capacite :
             self.niveau_remplissage = self.capacite
             WaterTank.volume_eau_tot += (self.capacite - niveau)
         else:
             WaterTank.volume_eau_tot += value 
            

    def retirer_eau(self,value):
        self.niveau_remplissage -= value
        if self.niveau_remplissage < 0 :
            self.niveau_remplissage = 0
            WaterTank.volume_eau_tot -= value
        else :
            WaterTank.volume_eau_tot -= value

    def affiche_tank(self):
        print(self.poids,self.capacite,self.niveau_remplissage)

    @classmethod
    def affiche_poid_total(cls):
        print(cls.poid_total)   
   
# list_tank = []  
# def creation_tank():
#     poid = int(input("Saisir le poids : "))
#     capacite = int(input("Saisir la capacité : "))
#     volume = int(input("Saisir le volume actuel"))
#     list_tank.append(WaterTank(poid,capacite,volume))

tank1 = WaterTank(50,100,30)
tank2 = WaterTank(30,80,50)
tank3 = WaterTank(90,120,20)

print(tank1.affiche_tank(),tank2.affiche_tank(),tank3.affiche_tank())
print(f"Poids total :{WaterTank.poid_total}",f"Volume total : {WaterTank.volume_eau_tot}")

tank2.retirer_eau(40)
print(tank1.affiche_tank(),tank2.affiche_tank(),tank3.affiche_tank())
print(f"Poids total :{WaterTank.poid_total}",f"Volume total : {WaterTank.volume_eau_tot}")

tank3.ajout_eau(80)
print(tank1.affiche_tank(),tank2.affiche_tank(),tank3.affiche_tank())
print(f"Poids total :{WaterTank.poid_total}",f"Volume total : {WaterTank.volume_eau_tot}")
