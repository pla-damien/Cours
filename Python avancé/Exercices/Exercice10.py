class Address():
    def __init__(self,street,city):
        self.street = street
        self.city = city
    def show(self):
        print(self.street)
        print(self.city)

class Personne():
    def __init__(self,name,email):
        self.name = name
        self.email = email

    def show(self):
        print(self.name + ' - ' + self.email)


class Contact(Address,Personne):
    def __init__(self,name,email,street,city):
        self.name = name
        self.email = email
        self.street = street
        self.city = city

    def show(self):
        Personne.show(self)
        Address.show(self)

class Notebook():
    list_contact = {}
    def __init__(self):
        pass

    def add(self,name,email,street,city):
        contac1 = Contact(name,email,street,city)
        Notebook.list_contact[name]= contac1
    
    def show(self):
        for key, value in Notebook.list_contact.items():
            print(f"=== {key} ===")
            print(value.show())

    def search(self,name):
        for key, value in Notebook.list_contact.items():
            if key == name :
                print(f"=== {key} ===")
                print(value.show())


  
notes = Notebook()
notes.add("Alice","alice@example.com","Lv24","Sthlm")
notes.add("Freddy","Freddy@example.com","44","Rue des postes")
notes.show()
notes.add("Tanguy","Tanguy@example.com","50","Rue de wazemme")
notes.search("Tanguy")