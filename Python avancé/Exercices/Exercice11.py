class MdpInvalidNum(Exception):
    pass 

class LoginInvalid(Exception):
    pass

def input_login():
    login = input("Saisissez votre login : ")
    if not login.isalpha():
        raise LoginInvalid("Le login ne doit contenir que des lettres")
    if not login.islower():
        raise LoginInvalid("Le login ne doit contenir que lettres MINUSCULE")



def input_mdp():
    mdp = input("Saisissez votre mot de passe : ")
    if mdp.isdigit() == False:
        raise MdpInvalidNum("Mdp Invalide : ne doit contenir que les chiffres")
    
def login():
    try:
        input_login()
        input_mdp()
    except MdpInvalidNum as e:
        print(e)
        return -1
    except LoginInvalid as e:
        print(e)
        return -1
    else:
        print("Connexion réussi")
        return 0
        
       

while True :
     if login() == 0:
         break

     

   
    

