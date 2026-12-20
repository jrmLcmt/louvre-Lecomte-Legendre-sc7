    import time
    from utils import *
    from jeu import debuter_enquete

    def titre():
        print(" {:^114} ".format("FLASH INFO"))
        print("-" * 116)
        print("| {:<112} |".format("Paris, mars 2026. Cette nuit, quatre bijoux majeurs ont disparu de la Galerie d'Apollon du Louvre."))
        time.sleep(0.5)
        print("| {:<112} |".format("La valeur du vol s'élèverait à 20 600 000 € !"))
        time.sleep(0.5)
        print("-" * 116)
        time.sleep(0.5)
        print("Il est 8H05, vous venez de vous réveiller. * le téléphone sonne * ")
        time.sleep(1.6)
        print("Vous décrochez...")
        time.sleep(1.6)
        print("'Détective ! Vous avez vu ce qu'il s'est passé ? Nous allons avoir besoin de vous !' vous annonce le directeur du Louvre.")
        time.sleep(2.5)
        print("-" * 116)
        time.sleep(0.8)
        print("| {:<112} |".format("Cette enquête se déroule sous forme de chapitres :"))
        time.sleep(0.8)
        print("| {:<112} |".format("Chapitre 1 : Découverte du vol"))
        time.sleep(0.8)
        print("| {:<112} |".format("Chapitre 2 : Inspection de la scène"))
        time.sleep(0.8)
        print("| {:<112} |".format("Chapitre 3 : Interrogatoires"))
        time.sleep(0.8)
        print("| {:<112} |".format("Chapitre 4 : Analyse des indices"))
        time.sleep(0.8)
        print("| {:<112} |".format("Chapitre 5 : Reconstitution chronologique"))
        time.sleep(0.8)
        print("| {:<112} |".format("Chapitre 6 : Accusation finale"))
        time.sleep(0.8)
        print("-" * 116)

    def main():
        print("| Vous vous apprêtez à lancer une nouvelle partie.")
        nom = input("| Choisissez votre nom de détective : ")
        while nom == "":
            print(" * Votre nom doit contenir au moins 1 caractère. * ")
            nom = input("| Choisissez votre nom de détective: ")
        detective = {
            "nom": nom,
            "chapitre": 1,
            "score": 0,
            "suspects_identifies": [],
            "indices_trouves": [],
        }
        titre()
        time.sleep(3)
        print("Vous êtes donc en charge de cette affaire, détective " + nom + " !")
        return detective

    if __name__ == "__main__":
        detective = main()
        debuter_enquete(detective)