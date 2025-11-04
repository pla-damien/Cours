class Personne():
    def __init__(self,nom,prenom,tel,email):
        self.nom = nom 
        self.prenom = prenom
        self.tel = tel
        self.email = email

    def __str__(self):
        return f"Nom : {self.nom}--Prenom : {self.prenom}--Tel : {self.tel}--Email : {self.email}"

class Travailleur(Personne):
    def __init__(self,nom,prenom,tel,email,nom_entreprise,adresse_entreprise,tel_entreprise):
        super().__init__(nom,prenom,tel,email)
        self.nom_entreprise = nom_entreprise
        self.adresse_entreprise = adresse_entreprise
        self.tel_entreprise = tel_entreprise
        
    def __str__(self):
        
        return f"{super().__str__() } Entreprise : {self.nom_entreprise}--Adresse : {self.adresse_entreprise}--Tel : {self.tel_entreprise}"

class Scientifique(Travailleur):
    def __init__(self,nom:str,prenom,tel,email,nom_entreprise,adresse_entreprise,tel_entreprise,discipline:list,type:list):
        super().__init__(nom,prenom,tel,email,nom_entreprise,adresse_entreprise,tel_entreprise)
        self.discipline = discipline
        self.type = type

    def __str__(self):
        return  f"{super().__str__() } -- Discipline :{self.discipline} -- Type:  {self.type}"

discipline = ["Physique","Chimie"]
type = ["experimentale"]
scientifique1 = Scientifique("Sci","Jean","0320076195","test@mail.fr","LMH","adress1","0320505050",",".join(discipline),",".join(type))

print(scientifique1)

