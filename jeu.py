def entrer():
    entre = input("Appuyez sur Entrée pour démarrer la partie :")

from personnages import *
from utils import *

def _generer_partie() :
    import random

    verite={"coupable_principal": None,
            "complice" : None,
            "type_affaire":None,
            "innocente":None,
            "vol_au_depart":None,
            "scores_de_base": {} }

    affaires=["voleur_unique","voleur_complice","mise_en_scene","faux_vol"]

    verite["type_affaire"]=random.choice(affaires)

    if verite["type_affaire"] != "faux_vol":
        verite["coupable_principal"]=(random.choice(VISITEURS))[0]
    if verite["type_affaire"] == "voleur_complice":
        verite["complice"]=(random.choice(EMPLOYES))[0]
    if verite["type_affaire"] == "mise_en_scene":
        verite["innocente"]=(random.choice(VISITEURS))[0]
        while verite["innocente"] == verite["coupable_principal"]:
            verite["innocente"] = random.choice(VISITEURS)[0]

    for personnages in VISITEURS :
        verite["scores_de_base"][personnages[0]] = random.randint(5, 30)
    for personnages in EMPLOYES :
        verite["scores_de_base"][personnages[0]] = random.randint(5, 30)

    objets=charger_fichier("objets_voles.json")
    prix_vol=0
    for i in objets :
        prix_vol+=i["valeur_estimee"]
    verite["vol_au_depart"]=prix_vol
    ecrire_json(verite, "verite_partie.json")
    return verite

print(_generer_partie())