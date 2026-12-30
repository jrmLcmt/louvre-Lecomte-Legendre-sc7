from personnages import *
from utils import *
from indices import *
from mini_jeux import *
from mini_jeux import _normaliser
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
    print("| {:^114} |".format("CHAPITRE 1 - DECOUVERTE DU VOL"))
    print("-" * 116)
    time.sleep(1)
    print("| {:<114} |".format("Après cet appel de la plus haute importance vous vous rendez au musée..."))
    time.sleep(2)
    print("| {:<114} |".format("Une fois arrivé, le directeur du Louvre, affolé, vous accompagne sur les lieux précis du vol."))
    time.sleep(2)
    print("| {:<114} |".format("Vous constatez les dégâts, inspectez les vitrines et relevez les bijoux dérobés sur votre carnet : "))
    time.sleep(1)
    objets_voles = charger_fichier("objets_voles.json")
    for i in objets_voles:
        print("| {:<114} |".format(" #{} - {} de la vitrine {}. (prix : {} €)".format(i["id"],i["nom"],i["vitrine"],i["valeur_estimee"])))
        time.sleep(0.7)
    print("| {:<114} |".format("#Total : {} €".format(verite["vol_au_depart"])))
    time.sleep(1.5)
    print("| {:<114} |".format("Vous avez débloqué : 'La Galerie d'Apollon'. Cette pièce contient :"))
    time.sleep(1)
    print("| {:<114} |".format("- 4 vitrines vides - un sas d'alarme neutralisé - un personnel sous le choc."))
    time.sleep(1.5)
    print("| {:<114} |".format("C'est ici que démarre votre enquête. À vous de jouer ! "))
    time.sleep(1.5)
    noter_au_journal("Chapitre 1 : Le détective découvre la disparition des quatre bijoux dans la Galerie d'Apollon du Louvre et débloque les différents éléments de la pièce.")
    detective["chapitre"] = 2
    entrer()

def _chapitre2(detective, contexte, verite):
    print("-" * 116)
    print("| {:^114} |".format("CHAPITRE 2 - INSPECTION DE LA SCENE"))
    print("-" * 116)
    time.sleep(1)
    print("| {:<114} |".format("Vous commencez votre inspection de la Galerie d'Apollon..."))
    time.sleep(1.5)
    print("* Vous commencez par examiner les différentes vitrines * ")
    objets = charger_fichier("objets_voles.json")
    for i in objets:
        print("| {:<114} |".format("La serrure de la vitrine {} présente des micro-rayures récentes.".format(i["vitrine"])))
        time.sleep(0.6)
    print("| {:<114} |".format("Vous examinez et constatez que le système d'alarme a été neutralisé entre 23 h 52 et 00 h 01."))
    time.sleep(2)
    _relever_indice(detective, "I01", verite)
    if "I01" in detective["indices_trouves"]:
        print("| Indice I01 : 'Alarme contournée' ajouté à votre dossier !")
    time.sleep(1)
    print("| Vous réfléchissez alors : * Seule une personne connaissant le code de maintenance a pu procéder de cette manière. *")
    time.sleep(1.5)
    print("| Le directeur vous conseille alors : 'consulter les enregistrements des caméras. Vous y trouverez sûrement une piste intéressante !'")
    time.sleep(1.5)
    print("* Vous vous dirigez vers la salle de vidéosurveillance... * ")
    time.sleep(2)
    resultat = enigme_logique(detective)
    if resultat == True:
        print("| Le voyant passe au vert et la porte s'ouvre !")
    else:
        print("| Malgré votre échec, vous parvenez à accéder à la salle des caméras.")
    time.sleep(1)
    print("* Vous récupérez les enregistrements de la nuit. *")
    time.sleep(1.5)
    print("| {:<114} |".format("Leur analyse prendra quelques heures. Les résultats seront disponibles au chapitre 4."))
    noter_au_journal("Chapitre 2 : Le détective inspecte les vitrines, découvre la neutralisation de l'alarme et récupère les enregistrements des caméras.")
    detective["chapitre"] = 3
    entrer()

def _chapitre3(detective, contexte, verite):
    print("-" * 116)
    print("| {:^112} |".format("CHAPITRE 3 - INTERROGATOIRES"))
    print("-" * 116)
    time.sleep(1)
    print("* Vous consultez le recensement des entrées et du personnel *")
    print("* Vous décidez d'interroger les personnes présentes au musée durant la nuit. *")
    time.sleep(1.5)
    print("| {:<114} |".format("7 visiteurs étaient présents :"))
    print(" ")
    for i in VISITEURS:
        print("| {:<114} |".format("# {} - {} ({})".format(i[0], i[1], i[2])))
        time.sleep(0.2)
    print(" ")
    print("| {:<114} |".format("5 employés étaient de service :"))
    print(" ")
    for i in EMPLOYES:
        print("| {:<114} |".format("# {} - {} ({})".format(i[0], i[1], i[2])))
        time.sleep(0.2)
    print(" ")
    print("| {:<114} |".format("Saisissez le code de la personne que vous souhaitez interroger."))
    print("| {:<114} |".format("Saisissez 'aide' pour afficher les codes disponibles."))
    print("| {:<114} |".format("Saisissez 'suite' pour terminer les interrogatoires."))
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
            print("| {:<114} |".format("Vous avez terminé les interrogatoires."))
        elif choix in CODES:
            interroger(detective, choix, verite, contexte,mini_jeux)
        else:
            print("| {:<114} |".format("Ce code n'existe pas. Veuillez réessayer."))
    time.sleep(1.5)
    print("| {:<114} |".format("Avant de quitter le musée, un gardien vous remet une clé USB..."))
    time.sleep(1.5)
    print("| Cette clé USB contient le registre de présence de la nuit.")
    _relever_indice(detective, "I03", verite)
    if "I03" in detective["indices_trouves"]:
        print("| Indice I03 - 'Registre de présence' ajouté à votre dossier !")
    time.sleep(1)
    resultat = mots_cles(detective)
    if resultat == True:
        _relever_indice(detective, "I04", verite)
        if "I04" in detective["indices_trouves"]:
            print("| Indice I04 - 'Mot-clé du registre' ajouté à votre dossier !")
    else:
        print("| {:<114} |".format("Vous n'avez pas réussi à exploiter le registre de nuit."))
    time.sleep(0.8)
    if "I05" in choisir_indices(verite["type_affaire"]):
        print("* En comparant les témoignages, vous remarquez une contradiction. *")
        _relever_indice(detective, "I05", verite)
        print("| Indice I05 - 'Témoignage contradictoire' ajouté à votre dossier !")
    noter_au_journal("Chapitre 3 : Le détective interroge les visiteurs et les employés, puis consulte le registre de nuit.")
    detective["chapitre"] = 4
    entrer()

def _chapitre4(detective, contexte, verite) :
    print("-" * 116)
    print("| {:^112} |".format("CHAPITRE 4 - ANALYSE DES INDICES"))
    print("-" * 116)
    time.sleep(1)
    print("| Après quelques heures d'attente, vous recevez enfin les résultats du laboratoire et du service de vidéo : ")
    time.sleep(2)
    _relever_indice(detective, "I02", verite)
    _relever_indice(detective, "I06", verite)
    if "I02" in detective["indices_trouves"]:
        print("| Indice I02 - 'Empreintes de gants' ajouté à votre dossier !")
        time.sleep(0.5)
    if "I06" in detective["indices_trouves"]:
        print("| Indice I06 - 'Extrait des caméras' ajouté à votre dossier !")
        time.sleep(0.5)
    if "I08" in choisir_indices(verite["type_affaire"]):
        _relever_indice(detective, "I08", verite)
        print("| Indice I08 - 'Poussière intacte' ajouté à votre dossier !")
    print("| {:<114} |".format("Vous avez réuni un grand nombre d'indices, vous décidez de les analyser pour y voir plus clair dans cette affaire..."))
    time.sleep(2)
    afficher_cartes(detective,verite)
    print("| Après réflexion, vous remarquez que quelque chose ne va pas.")
    time.sleep(1.5)
    incoherence(detective,verite)
    time.sleep(0.8)
    print("| Vous comprenez désormais mieux la situation et vos soupçons se précisent !")
    print("| Les scores de suspicion sont les suivants : ")
    time.sleep(0.5)
    scores=analyser(detective,verite)
    afficher_scores(scores)
    noter_au_journal("Chapitre 4 : Le détective analyse les preuves et indices récoltés durant l'enquête ce qui lui permet de diriger ses soupçons vers certains suspects.")
    detective["chapitre"] = 5
    entrer()

def _chapitre5(detective, contexte, verite) :
    print("-" * 116)
    print("| {:^112} |".format("CHAPITRE 5 - Reconstitution chronologique"))
    print("-" * 116)
    time.sleep(1)
    print("| Vous pouvez désormais vous concentrer sur les journaux techniques de la nuit qui vous ont été mis à disposition. ")
    time.sleep(0.5)
    resultat=horaires(detective)
    if resultat == True :
        _relever_indice(detective, "I07", verite)
        if "I07" in detective["indices_trouves"]:
            print("| Indice I07 - 'Trou dans la chronologie' ajouté à votre dossier !")
        time.sleep(0.5)
        if verite["type_affaire"]=="faux_vol" :
            _relever_indice(detective, "I09", verite)
            if "I09" in detective["indices_trouves"]:
                print("| Indice I09 - 'Alibi solide' ajouté à votre dossier !")
    time.sleep(1)
    print("| {:<114} |".format("Après votre analyse, vous refaites un point sur les indices collectés : "))
    time.sleep(1.5)
    afficher_cartes(detective, verite)
    noter_au_journal("Chapitre 5 : Le détective reconstitue la chronologie des événements.")
    detective["chapitre"] = 6
    entrer()

def _chapitre6(detective, contexte, verite) :
    print("-" * 116)
    print("| {:^112} |".format("CHAPITRE 6 - Accusation finale"))
    print("-" * 116)
    time.sleep(1)
    if "I10" in choisir_indices(verite["type_affaire"]):
        _relever_indice(detective, "I10", verite)
        print("| Indice I10 - 'Inventaire des réserves' ajouté à votre dossier !")
    scores = analyser(detective, verite)
    afficher_scores(scores)
    print("| {:^112} |".format("Vous êtes arrivé au bout de l'enquête détective {}, il va être temps de désigner un coupable !".format(detective["nom"])))
    code_visit = ["V01", "V02", "V03", "V04", "V05", "V06", "V07","aucun"]
    print("| Qui pensez-vous être le coupable ? (V01 à V07) ")
    code_accuse = input ("| Entrez le code du suspect ou 'aucun' si vous pensez qu'il n'y en a pas : ")
    while code_accuse not in code_visit:
        code_accuse = input("| Ce code n'existe pas. Entrez le code du suspect ou 'aucun' si vous pensez qu'il n'y en a pas : ")
    if code_accuse == "aucun":
        code_accuse = None
    if code_accuse != None :
        code_empl=["E01","E02","E03","E04","E05","aucun"]
        print("| Qui pensez-vous être le complice ? (E01 à E05) ")
        code_complice=input("| Entrez le code du complice ou 'aucun' si vous pensez qu'il n'y en a pas : ")
        while code_complice not in code_empl:
            code_complice = input("| Ce code n'existe pas. Entrez le code du complice ou 'aucun' si vous pensez qu'il n'y en a pas : ")
        if code_complice == "aucun" :
            code_complice=None
    else :
        code_complice = None
    _conclure(detective,contexte,verite,code_accuse,code_complice)

def _conclure(detective, contexte, verite, code_accuse, code_complice) :
    if verite["type_affaire"]=="faux_vol":
        if code_accuse==None :
            detective["score"] += 60
            denouement="affaire_resolue"
        elif code_accuse!=None :
            detective["score"] += 10
            denouement="erreur_judiciaire"
    if verite["type_affaire"]!="faux_vol":
        if code_accuse==verite["coupable_principal"]  and code_complice==verite["complice"] :
            detective["score"] += 60
            denouement = "affaire_resolue"
        elif code_accuse==verite["coupable_principal"]  and code_complice!=verite["complice"] and verite["complice"]!=None :
            detective["score"] += 30
            denouement="coupable_trouve_complice_manquant"
        elif code_accuse!=verite["coupable_principal"] and code_accuse!=None :
            detective["score"] += 10
            denouement="erreur_judiciaire"
        elif code_accuse == verite["coupable_principal"] and code_complice!= verite["complice"] and verite["complice"] == None:
            detective["score"] += 10
            denouement="erreur_judiciaire"
        elif code_accuse==None and verite["coupable_principal"] != None :
            detective["score"] += 5
            denouement="affaire_non_resolue"
    print("-" * 116)
    print("| {:^112} |".format("VERDICT"))
    print("-" * 116)
    time.sleep(1)
    if denouement == "affaire_resolue" :
        if verite["type_affaire"]!="faux_vol":
            print("| {:^116} |".format("Vous faites part de votre accusation devant les responsables de la justice."))
            time.sleep(0.8)
            print("| {:^116} |".format("Ils vous remercient d'avoir démasqué le coupable et {} est envoyé en prison.".format(CODES[code_accuse])))
            time.sleep(0.8)
            print("| {:^112} |".format("Vous avez résolu l'affaire et les bijoux ont pu être retrouvés grâce à vous. Nous vous félicitons, détective {}".format(detective["nom"])))
            time.sleep(0.8)
        else :
            print("| {:^112} |".format("Vous faites part de votre verdict en ne désignant aucun coupable devant les responsables de la justice."))
            time.sleep(0.8)
            print("| {:^112} |".format("Ils vous remercient d'avoir résolu cette affaire et après une fouille approfondie, les bijoux sont retrouvés dans la réserve."))
            time.sleep(0.8)
            print("| {:^112} |".format("Nous vous félicitons, détective {} !".format(detective["nom"])))
    elif denouement == "coupable_trouve_complice_manquant" :
        print("| {:^112} |".format("Vous faites part de votre accusation devant les responsables de la justice."))
        time.sleep(0.8)
        print("| {:^112} |".format("Ils vous remercient d'avoir démasqué le coupable et {} est envoyé en prison.".format(CODES[code_accuse])))
        time.sleep(0.8)
        print("| {:^112} |".format("Cependant, son complice court toujours et pourrait commettre d'autres méfaits. Soyez plus attentif la prochaine fois !"))
        time.sleep(0.8)
    elif denouement == "erreur_judiciaire" :
        print("| {:^112} |".format("Vous faites part de votre accusation devant les responsables de la justice."))
        time.sleep(0.8)
        if code_accuse!=verite["coupable_principal"] :
            print("| {:^112} |".format("Votre accusation entraîne malheureusement la condamnation tragique d'une personne innocente !"))
            time.sleep(0.8)
        else :
            print("| {:^112} |".format("Ils vous remercient d'avoir démasqué le coupable et {} est envoyé en prison.".format(CODES[code_accuse])))
            time.sleep(0.8)
            print("| {:^112} |".format("Cependant, le coupable a agi seul et {}, qui est innocent, est désigné comme complice par erreur.".format(CODES[code_complice])))
        print("| {:^112} |".format("En espérant que vous ferez mieux la prochaine fois, détective  {}.".format(detective["nom"])))
        time.sleep(0.8)
    elif denouement == "affaire_non_resolue" :
        print("| {:^112} |".format("Vous n'avez désigné aucun coupable aux responsables de la justice."))
        time.sleep(0.8)
        print("| {:^112} |".format("L'affaire n'est donc pas résolue et {} ainsi que les bijoux ne seront jamais retrouvés.".format(CODES[verite["coupable_principal"]])))
        time.sleep(0.8)
    print("| Vous avez fait face à une affaire de type : ",verite["type_affaire"])
    time.sleep(0.8)
    if verite["coupable_principal"] !=None :
        print("| Le coupable était : ",CODES[verite["coupable_principal"]])
        time.sleep(0.8)
    else :
        print("| Il n'y avait aucun coupable.")
        time.sleep(0.8)
    if verite["complice"]!=None :
        print("| Son complice était : ",CODES[verite["complice"]])
        time.sleep(0.8)
    print("| Votre score final est de : ",detective["score"])
    time.sleep(0.8)
    personnes_interrogees = contexte["interroges"]
    contenu="Détective : {} \n \n Type d'affaire : {} \n \n Véritable coupable : {} \n Complice : {} \n \n Personnes interrogées : {} \n \n Accusations du détective : \n Coupable accusé : {} \n Complice accusé : {} \n \n Dénouement : {} \n \n Score final : {} points ".format(detective["nom"],verite["type_affaire"],CODES[verite["coupable_principal"]],CODES[verite["complice"]],personnes_interrogees,CODES[code_accuse],CODES[code_complice],denouement,detective["score"])
    remplacer_rapport(contenu)
    print("| Rapport final enregistré dans data/rapport_final.txt")
    time.sleep(0.8)
    noter_au_journal("Chapitre 6 : Le détective porte une accusation et termine l'enquête avec le dénouement et le score suivants : {} - {} points. ".format(denouement,detective["score"]))
    print("| Journal de bord enregistré dans data/journal_enquete.txt")
    time.sleep(0.8)
    print("| Merci d'avoir participé à cette enquête, détective {} !".format(detective["nom"]))
    time.sleep(0.8)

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
            time.sleep(1)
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
        time.sleep(1.5)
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
        _chapitre4(detective, contexte, verite)
        sauvegarde.sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 5:
        _chapitre5(detective, contexte, verite)
        sauvegarde.sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 6:
        _chapitre6(detective, contexte, verite)
        sauvegarde.effacer()