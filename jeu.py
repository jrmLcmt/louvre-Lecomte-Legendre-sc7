from personnages import *
from utils import *
from indices import *
from mini_jeux import *
from enquete import *
import sauvegarde
import time
import random

def entrer():
    input("Appuyez sur Entrée pour continuer la partie :")

def _generer_partie() :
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

def _chapitre2(detective, contexte, verite):
    print("-" * 116)
    print("| {:<112} |".format("CHAPITRE 2 - INSPECTION DE LA SCENE"))
    print("-" * 116)
    time.sleep(0.6)
    print("| Vous commencez votre inspection de la Galerie d'Apollon...")
    time.sleep(1.5)
    print("| Vous examinez les différentes vitrines :")
    objets = charger_fichier("objets_voles.json")
    for i in objets:
        print("| La serrure de la vitrine {} présente des micro-rayures récentes.".format(i["vitrine"]))
        time.sleep(0.5)
    print("| Vous constatez que le système d'alarme a été neutralisé entre 23h52 et 00h01.")
    time.sleep(1)
    _relever_indice(detective, "I01", verite)
    print("| Indice I01 ajouté à votre dossier !")
    time.sleep(0.5)
    print("| Seule une personne connaissant le code de maintenance a pu agir ainsi.")
    time.sleep(1)
    print("| Le directeur vous demande de consulter les enregistrements des caméras.")
    time.sleep(1)
    print("| Vous vous dirigez vers la salle de vidéosurveillance...")
    time.sleep(1.5)
    resultat = enigme_logique(detective)
    if resultat == True:
        print("| Le voyant passe au vert et la porte s'ouvre !")
    else:
        print("| Malgré votre échec, vous parvenez à accéder à la salle des caméras.")
    time.sleep(0.5)
    print("| Vous récupérez les enregistrements de la nuit.")
    time.sleep(0.5)
    print("| Leur analyse prendra quelques heures. Les résultats seront disponibles au chapitre 4.")
    noter_au_journal("Chapitre 2 : Le détective inspecte les vitrines, découvre la neutralisation de l'alarme et récupère les enregistrements des caméras.")
    detective["chapitre"] = 3
    entrer()

def _chapitre3(detective, contexte, verite):
    print("-" * 116)
    print("| {:<112} |".format("CHAPITRE 3 - INTERROGATOIRES"))
    print("-" * 116)
    time.sleep(0.6)
    print("| Vous décidez d'interroger les personnes présentes au musée durant la nuit.")
    time.sleep(1)
    print("| Sept visiteurs étaient présents :")
    for i in VISITEURS:
        print("| {} - {} ({})".format(i[0], i[1], i[2]))
        time.sleep(0.3)
    print("|")
    print("| Cinq employés étaient de service :")
    for i in EMPLOYES:
        print("| {} - {} ({})".format(i[0], i[1], i[2]))
        time.sleep(0.3)
    print("|")
    print("| Saisissez le code de la personne que vous souhaitez interroger.")
    print("| Saisissez 'aide' pour afficher les codes disponibles.")
    print("| Saisissez 'suite' pour terminer les interrogatoires.")
    choix = ""
    while choix != "SUITE":
        choix = input("| Code : ").strip().upper()
        if choix == "AIDE":
            print("| Liste des visiteurs :")
            for i in VISITEURS:
                print("| {} - {}".format(i[0], i[1]))
            print("| Liste des employés :")
            for i in EMPLOYES:
                print("| {} - {}".format(i[0], i[1]))
        elif choix == "SUITE":
            print("| Vous avez terminé les interrogatoires.")
        elif choix in CODES:
            interroger(detective, choix, verite, contexte)
        else:
            print("| Ce code n'existe pas. Veuillez réessayer.")
    time.sleep(1)
    print("| Avant de quitter le musée, un gardien vous remet une clé USB.")
    time.sleep(1)
    print("| Cette clé USB contient le registre de présence de la nuit.")
    _relever_indice(detective, "I03", verite)
    if "I03" in detective["indices_trouves"]:
        print("| Indice I03 ajouté à votre dossier !")
    time.sleep(0.5)
    resultat = mots_cles(detective)
    if resultat == True:
        _relever_indice(detective, "I04", verite)
        if "I04" in detective["indices_trouves"]:
            print("| Indice I04 ajouté à votre dossier !")
    else:
        print("| Vous n'avez pas réussi à exploiter le registre de nuit.")
    time.sleep(0.5)
    if "I05" in choisir_indices(verite["type_affaire"]):
        print("| En comparant les témoignages, vous remarquez une contradiction.")
        _relever_indice(detective, "I05", verite)
        print("| Indice I05 ajouté à votre dossier !")
    noter_au_journal("Chapitre 3 : Le détective interroge les visiteurs et les employés, puis consulte le registre de nuit.")
    detective["chapitre"] = 4
    entrer()

def debuter_enquete(detective):
    reprise = False
    if sauvegarde.verifier():
        print("| Une partie sauvegardée a été détectée.")
        choix = input("| Souhaitez-vous reprendre cette partie ? (oui/non) : ").strip().lower()
        while choix != "oui" and choix != "non":
            choix = input("| Veuillez répondre par oui ou non : ").strip().lower()
        if choix == "oui":
            detective, contexte, verite = sauvegarde.charger()
            reprise = True
            print("| Votre partie a bien été chargée !")
            _afficher_etat(detective, verite)
            entrer()
    if reprise == False:
        verite = _generer_partie()
        contexte = {"interroges": []}
        detective["chapitre"] = 1
        detective["score"] = 0
        detective["suspects_identifies"] = []
        detective["indices_trouves"] = []
        with open(chemin("journal_enquete.txt"), "w", encoding="utf-8") as f:
            f.write("")
        print("| Une nouvelle enquête débute...")
        noter_au_journal("Début de l'enquête du détective {}.".format(detective["nom"]))
        sauvegarde.sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 1:
        _chapitre1(detective, contexte, verite)
        sauvegarde.sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 2:
        _chapitre2(detective, contexte, verite)
        sauvegarde.sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 3:
        _chapitre3(detective, contexte, verite)
        sauvegarde.sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 4:
        print("| Fin de la première partie de l'enquête.")
        print("| Votre progression a été sauvegardée.")
        print("| L'enquête reprendra au chapitre 4.")