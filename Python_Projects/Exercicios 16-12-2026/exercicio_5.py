import csv
temperaturas = []
with open("temperaturas.csv", "r", encoding="utf-8", newline="") as ficheiro:
    leitor = csv.DictReader(ficheiro, delimiter = ";")
    for registo in leitor:
        print(registo["Dia"] , ":" , registo["Temperatura"])
        temperaturas.append(float(registo["Temperatura"]))
    print("Temperatura média:", round(sum(temperaturas) / len(temperaturas), 2))
