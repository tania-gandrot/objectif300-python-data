from pathlib import Path

nom_du_fichier = input("Quel est le nom du fichier ?")

fichier = Path(nom_du_fichier)

if fichier.exists():
    print("Le fichier existe.")
else:
    print("Le fichier est introuvable.")
