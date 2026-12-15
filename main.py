import time

def titre():
    print("-----------------------------------------------------------------------------------------------------------------------------------------------------")
    print("|  Paris, une nuit de mars. Quatre bijoux majeurs disparaissent de la Galerie d'Apollon du Louvre :                                                 |")
    time.sleep(0.5)
    print("|   - le Collier de la Reine                                                                                                                        |")
    time.sleep(0.5)
    print("|   - le Diadème impérial                                                                                                                           |")
    time.sleep(0.5)
    print("|   - la Broche des Bourbon                                                                                                                         |")
    time.sleep(0.5)
    print("|   - le Bracelet de l'Impératrice                                                                                                                  |")
    time.sleep(0.5)
    print("|  Un appel du musée vous confie la mission de résoudre l’affaire. À vous de jouer, Détective !                                                     |")
    time.sleep(0.5)
    print("|  Cette enquête se déroule sous forme de chapitres :                                                                                               |")
    time.sleep(0.5)
    print("|   Chapitre 1 : Découverte du vol                                                                                                                  |")
    time.sleep(0.5)
    print("|   Chapitre 2 : Inspection de la scène                                                                                                             |")
    time.sleep(0.5)
    print("|   Chapitre 3 : Interrogatoires                                                                                                                    |")
    time.sleep(0.5)
    print("|   Chapitre 4 : Analyse des indices                                                                                                                |")
    time.sleep(0.5)
    print("|   Chapitre 5 : Reconstitution chronologique                                                                                                       |")
    time.sleep(0.5)
    print("|   Chapitre 6 : Accusation finale                                                                                                                  |")
    time.sleep(0.5)
    print("-----------------------------------------------------------------------------------------------------------------------------------------------------")

def main():
    nom = input("Choisissez votre nom de détective: ")
    while nom == "":
        print("Votre nom doit contenir au moins 1 caractère.")
        nom = input("Choisissez votre nom de détective: ")
    detective = {
        "nom": nom,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": [],
    }
    titre()
    time.sleep(3)
    print("Vous êtes donc en charge de cette enquête, détective " + nom + " !")
    return detective

if __name__ == "__main__":
    detective=main()