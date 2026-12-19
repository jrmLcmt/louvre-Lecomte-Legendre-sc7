def entrer():
    entre = input("Appuyez sur Entrée pour conitnuer la partie :")

from personnages import *
from utils import *
from indices import *
import time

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

def _afficher_etat(detective, verite):
    print("-" * 125)
    print("| {:<121} |".format("Bonjour détective {} ! ".format(detective["nom"])))
    time.sleep(0.2)
    print("| {:<121} |".format("État actuel de l'enquête : Chapitre {}".format(detective["chapitre"])))
    time.sleep(0.2)
    print("| {:<121} |".format("Votre score est de : {} points".format(detective["score"])))
    time.sleep(0.2)

    nb_suspects = len(detective["suspects_identifies"])
    nom_susp = []

    for i in detective["suspects_identifies"]:
        nom_susp.append(CODES[i])

    texte_suspects = "Vous avez identifié {}/7 suspects : ".format(nb_suspects)

    for j in nom_susp:
        texte_suspects += j
        if j != nom_susp[-1]:
            texte_suspects += " - "

    print("| {:<121} |".format(texte_suspects))
    time.sleep(0.2)

    nb_indices = len(detective["indices_trouves"])
    nb_total = len(choisir_indices(verite["type_affaire"]))

    texte_indices = "Vous avez trouvé {}/{} indices : ".format(nb_indices, nb_total)

    for k in detective["indices_trouves"]:
        texte_indices += k
        if k != detective["indices_trouves"][-1]:
            texte_indices += " - "

    print("| {:<121} |".format(texte_indices))
    time.sleep(0.2)
    print("-" * 125)

def _relever_indice(detective, code, verite) :
    if (code in choisir_indices(verite["type_affaire"])) and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)

def _chapitre1(detective, contexte, verite) :
    print("-" * 116)
    print("| {:<114} |".format("CHAPITRE 1 - DECOUVERTE DU VOL"))
    print("-" * 116)
    time.sleep(0.6)
    print("| {:<114} |".format("Après cet appel de la plus haute importance vous vous rendez au musée..."))
    time.sleep(2)
    print("| {:<114} |".format("Une fois arrivé, le directeur du Louvre, affolé, vous accompagne sur les lieux précis du vol."))
    time.sleep(1.5)
    print("| {:<114} |".format("Vous constatez les dégâts, inspectez les vitrines et relevez les bijoux dérobés sur votre carnet : "))
    objets_voles = charger_fichier("objets_voles.json")
    for i in objets_voles:
        print("|~ {:<112} ~|".format("#{} - {} de la vitrine {}. (prix : {} €)".format(i["id"],i["nom"],i["vitrine"],i["valeur_estimee"])))
        time.sleep(0.5)
    print("|~ {:<112} ~|".format("Total : {} €".format(verite["vol_au_depart"])))
    time.sleep(1.3)
    print("| {:<114} |".format("Vous avez débloqué : 'La Galerie d'Apollon'. Cette pièce contient :"))
    time.sleep(0.5)
    print("| {:<114} |".format("- 4 vitrines vides - un sas d'alarme neutralisé - un personnel sous le choc."))
    time.sleep(0.8)
    print("| {:<114} |".format("C'est ici que démarre votre enquête. À vous de jouer ! "))
    noter_au_journal("Chapitre 1 : Le détective découvre la disparition des quatre bijoux dans la Galerie d'Apollon du Louvre et débloque les différents éléments de la pièce.")
    detective["chapitre"] = 2
    entrer()

