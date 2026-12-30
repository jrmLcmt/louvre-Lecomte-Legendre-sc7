import random
from personnages import VISITEURS, EMPLOYES
from utils import charger_fichier
from mini_jeux import *
from mini_jeux import _mot_melange

def trouver_personne(code):
    for personne in VISITEURS :
        if personne[0] == code :
            return ("visiteur",personne[1],personne[2])
    for personnage in EMPLOYES :
        if personnage[0] == code :
            return ("employe",personnage[1],personnage[2])
    return (None, None, None)

mini_jeux = ["shifumi", "juste_prix", "calcul_mental", "mastermind","_mot_melange","aucun","aucun","aucun","aucun","aucun","aucun","aucun","aucun"]
def interroger(detective,code,verite,contexte,mini_jeux):
    (categorie, nom, role) = trouver_personne(code)
    if categorie == None :
        print("Ce personnage n'existe pas.")
        return None
    epreuve = random.randint(0, len(mini_jeux) - 1)
    if mini_jeux[epreuve] != "aucun":
        print("'Je ne vous parlerai pas tant que vous n'aurez pas réussi mon épreuve  !' dit le personnage.")
        time.sleep(1)
        if mini_jeux[epreuve] == "shifumi":
            shifumi(detective)
        elif mini_jeux[epreuve] == "juste_prix":
            juste_prix(detective)
        elif mini_jeux[epreuve] == "calcul_mental":
            calcul_mental(detective)
        elif mini_jeux[epreuve] == "mastermind":
            mastermind(detective)
        elif mini_jeux[epreuve] == "_mot_melange":
            _mot_melange(detective)
    del mini_jeux[epreuve]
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
            print("| Vous interrogez un {} : {} - {} ".format(categorie,nom,role))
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