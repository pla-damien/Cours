def saluer(nom):
    return f"Bonjour {nom}"


def addition(a,b):
    return a+b

#permet de n'executer ce code que si le programme est lancé et non
#si il est appellé vien un import 
if __name__ == "__main__":

    print(saluer("toto"))
    print("test addition",addition(3,5))

