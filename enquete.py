import random
from personnages import VISITEURS, EMPLOYES
from utils import charger_fichier

def trouver_personne(code):
    for personne in VISITEURS :
        if personne[0] == code :
            return ("visiteur",personne[1],personne[2])
    for personnage in EMPLOYES :
        if personnage[0] == code :
            return ("employe",personnage[1],personnage[2])
    return (None, None, None)

def interroger(detective,code,verite,contexte):
    (categorie, nom, role) = trouver_personne(code)
    if categorie == None :
        print("Ce personnage n'existe pas.")
        return None
    temoignages = charger_fichier("temoignages.json")
    for temoignage in temoignages :
        if temoignage["code"] == code :
            if code == verite["coupable_principal"] or code == verite["complice"] :
                L = temoignage["coupable"]
                attitude = "nerveux"
            else:
                L = temoignage["innocent"]
                attitude = "calme"
            temoignage = L[random.randint(0, len(L) - 1)]
            if random.randint(1, 10) <= 3:
                if attitude == "nerveux":
                    attitude = "calme"
                else:
                    attitude = "nerveux"
            print("----------------------------------------")
            print("Nom :", nom)
            print("Catégorie :", categorie)
            print("Rôle :", role)
            print("Témoignage :", temoignage)
            print("Micro-attitude :", attitude)
            print("----------------------------------------")
            if code not in contexte["interroges"]:
                contexte["interroges"].append(code)
                detective["score"] += 5
            if categorie == "visiteur":
                if code not in detective["suspects_identifies"]:
                    detective["suspects_identifies"].append(code)
            return None