annee = int(input("Saisir un année : "))

if ((annee%4==00)&(annee%100 != 0)) | (annee%400 == 0):
    print(f"{annee} est une année bissextile")



