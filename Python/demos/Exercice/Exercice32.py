# Exercice :
# Écrire un algorithme permettant de saisir 15 notes et de les afficher.
# Vous pouvez utiliser une boucle pour demander à l'utilisateur de saisir les notes,
# puis les afficher une fois toutes saisies.

notes = []

for note in range(15):
     notes.append(input(f"Saisir la note {note+1}: "))

print(f"Voici les notes que vous avez saisie: {notes}")
#Affichier les notes
for i,note in enumerate(notes, start=1):
     print(f"Note {i} : {note}")
