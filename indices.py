from utils import charger_fichier, trier
from personnages import VISITEURS, CODES
import time

def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        L = ["I01", "I07", "I09", "I10"]
    elif type_affaire == "mise_en_scene":
        L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07", "I08"]
    else:
        L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    return L

def _cibles(role, verite):
    implique = []
    innocente = []
    coupable = verite["coupable_principal"]
    visiteur_piege = verite["innocente"]
    complice = verite["complice"]
    type_affaire = verite["type_affaire"]
    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice != None:
            implique.append(complice)
        elif coupable != None:
            implique.append(coupable)
    elif role == "empreinte_gants" or role == "chronologie_trou":
        if coupable != None:
            implique.append(coupable)
    elif role == "extrait_camera" and type_affaire != "mise_en_scene":
        if coupable != None:
            implique.append(coupable)
    elif role == "extrait_camera" and type_affaire == "mise_en_scene":
        if visiteur_piege != None:
            implique.append(visiteur_piege)
    elif role == "mise_en_scene":
        if visiteur_piege != None:
            implique.append(visiteur_piege)
    elif role == "alibi_solide":
        for i in VISITEURS:
            if i[0] != coupable and i[0] != visiteur_piege:
                innocente.append(i[0])
    elif role == "faux_vol":
        for i in VISITEURS:
            innocente.append(i[0])
    return implique, innocente

def cartes_trouvees(detective, verite):
    cartes = charger_fichier("indices.json")
    resultat = []
    for carte in cartes:
        if carte["id"] in detective["indices_trouves"]:
            implique, innocente = _cibles(carte["role"], verite)
            carte["implique"] = implique
            carte["innocente"] = innocente
            resultat.append(carte)
    return resultat

def analyser(detective, verite):
    scores = {}
    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]
    cartes = cartes_trouvees(detective, verite)
    for carte in cartes:
        for code in carte["implique"]:
            scores[code] += 15
        for code in carte["innocente"]:
            scores[code] -= 20
    for code in scores:
        if scores[code] > 100:
            scores[code] = 100
        elif scores[code] < 0:
            scores[code] = 0
    hypotheses = []
    for code in scores:
        nom = CODES[code]
        if scores[code] >= 70:
            hypotheses.append(nom + " est très suspect. Il faut concentrer les recherches sur lui.")
        elif scores[code] >= 45:
            hypotheses.append(nom + " est suspect. Il doit être interrogé en priorité.")
        elif scores[code] <= 10:
            hypotheses.append(nom + " est quasiment innocenté.")
    detective["hypotheses"] = hypotheses
    return scores

def afficher_cartes(detective, verite):
    cartes = cartes_trouvees(detective, verite)
    if len(cartes) == 0:
        print("Aucun indice trouvé.")
    else:
        for carte in cartes:
            print("-" * 116)
            print("| Indice :", carte["id"])
            print("| Titre :", carte["titre"])
            print("| Description :", carte["texte"])
            print("-" * 116)
            time.sleep(2)

def afficher_scores(scores):
    classement = trier(scores)
    for i in classement:
        nom = CODES[i[0]]
        score = i[1]
        print("| ",i[0]," - ",nom, " : ", str(score) + "/100")
        time.sleep(1)