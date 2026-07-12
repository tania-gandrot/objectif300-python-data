from pathlib import Path

file_name = input("Quel est le nom du fichier ?")

file_path = Path(file_name)

if file_path.exists():
    line_count = 0

    with open(file_name) as file:
        for line in file:
            line_count += 1
            
    print(line_count)

else:
    print("Le fichier est introuvable.")
