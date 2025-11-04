class Mixeur():
    def allumer(self):
        print("J'allume mon mixeur")
    def mixer(self):
        print("Je mix avec mixeur")
    def broyer():
        pass

class Broyeur():
    def allumer(self):
       print("J'allume mon broyeur")
    def broyer():
        pass

class Cookeo(Mixeur):
    def allumer(self):
        print("J'allume mon Cookeo")
    def mixer(self):
        print("Je mix avec Cookeo")
    def cuire(self):
        print("Je cuit avec Cookeo")
    def rechauffer(self):
        pass

class Four():
    def allumer(self):
        print("J'allume mon four")
    def cuire(self):
        print("Je cuit avec mon four")
    def rechauffer():
        pass


list_element = [Mixeur(),Broyeur(),Cookeo(),Four()]

for element in list_element:
    element.allumer()
    if "cuire" in dir(element.__class__):
        element.cuir()
    if "mixer" in dir(element.__class__):
        element.mixer()
