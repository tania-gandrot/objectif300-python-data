from pathlib import Path

file_name = input("Quel est le nom du fichier ?")

file_path = Path(file_name)

if file_path.exists():
    with open(file_name) as file:
        for line in file:
            print(line)
else:
    print("Le fichier est introuvable.")
