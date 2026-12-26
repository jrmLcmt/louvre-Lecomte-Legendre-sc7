from utils import *
import time
import random

def _charger_enigme(identifiant) :
    enigmes=charger_fichier("enigmes.json")
    for enigme in enigmes :
        if enigme["id"] == identifiant :
            return enigme
    return {}

def _normaliser(texte) :
    accents = "àâäáèéêëìíîïòóôöùúûüç"
    sans_accents = "aaaaeeeeiiiioooouuuuc"
    texte=texte.strip()
    texte=texte.lower()
    texte_normalise=""
    for i in texte :
        if i in accents :
            for j in range(len(accents)) :
                if i == accents[j] :
                    k=j
            texte_normalise+=sans_accents[k]
        else :
            texte_normalise+=i
    return texte_normalise

def enigme_logique(detective) :
    enigme1 = _charger_enigme("E01")
    print("-" * 116)
    print("| {:^112} |".format("ENIGME {} : {}. (3 essais) ".format(enigme1["id"], enigme1["titre"])))
    print("-" * 116)
    time.sleep(0.6)
    print("| La salle des caméras est verrouillée par un cadenas à trois chiffres ! : ??? ")
    time.sleep(0.3)
    print("| {}".format(enigme1["question"]))
    tentative=3
    essai =input("| code d'accès : ")
    tentative-=1
    while tentative>0 and essai!=enigme1["reponse"] :
        time.sleep(0.6)
        print("| Mauvaise réponse, il vous reste {} tentatives !".format(tentative))
        essai=input("| code d'accès : ")
        tentative-=1
    if essai==enigme1["reponse"] :
        time.sleep(0.6)
        print("| Bonne réponse ! Vous gagnez 10 points !")
        detective["score"]+=10
        return True
    else :
        time.sleep(0.6)
        print("| Vous n'avez pas trouvé le code ! * vous forcez la porte à l'aide d'un pied-de-biche. * ")
        print("| Vous perdez 10 points !")
        if detective["score"]>=10 :
            detective["score"]-=10
        else :
            detective["score"]=0
        return False

def mots_cles(detective) :
    enigme2 = _charger_enigme("E02")
    print("-" * 116)
    print("| {:^112} |".format("ENIGME {} : {}. (3 essais) ".format(enigme2["id"], enigme2["titre"])))
    print("-" * 116)
    time.sleep(0.6)
    print("| Vous consultez les données de la clé USB et ce registre s'affiche : ")
    time.sleep(0.3)
    print("| {}".format(enigme2["texte"]))
    time.sleep(0.3)
    print("| Vous remarquez qu'un mot revient souvent. Indiquez lequel :")
    tentative = 3
    essai = input("| mot-clé : ")
    essai=_normaliser(essai)
    tentative -= 1
    while tentative > 0 and essai != _normaliser(enigme2["reponse"]):
        if detective["score"]>=2 :
            detective["score"]-=2
        else :
            detective["score"]=0
        print("| Mauvaise réponse, vous perdez 2 points, il vous reste {} tentatives !".format(tentative))
        essai = input("| mot-clé : ")
        essai = _normaliser(essai)
        tentative -= 1
    if essai == _normaliser(enigme2["reponse"]):
        print("| Bonne réponse ! Vous gagnez 10 points !")
        detective["score"] += 10
        return True
    else:
        if detective["score"] >= 2:
            detective["score"] -= 2
        else:
            detective["score"] = 0
        print("| Perdu ! Vous perdez 2 points. Le mot-clé était : {}".format(enigme2["reponse"]))
        return False

def incoherence(detective, verite) :
    enigme3 = _charger_enigme("E03")
    dico_enigme={}
    for version in enigme3["versions"]:
        if version["type"] == verite["type_affaire"] :
            dico_enigme = version
    if dico_enigme ==  {} :
        return False
    print("-" * 116)
    print("| {:^112} |".format("ENIGME {} : {}. (3 essais) ".format(enigme3["id"], enigme3["titre"])))
    print("-" * 116)
    time.sleep(0.3)
    print("| {}".format(dico_enigme["question"]))
    print("| identifiez l'incohérence parmi les éléments proposés :")
    time.sleep(0.3)
    for i in dico_enigme["choix"] :
        print("| {} : {}".format(i, dico_enigme["choix"][i]))
        time.sleep(0.2)
    tentative = 3
    essai = input("| L'incohérence est dans la phrase : ")
    while essai not in dico_enigme["choix"].keys() :
        essai = input("| Votre réponse ne correspond à aucune proposition, veillez à écrire la lettre correspondante en majuscule. L'incohérence est dans la phrase : ")
    tentative -= 1
    while tentative > 0 and essai != dico_enigme["bonne_reponse"] :
        if detective["score"]>=3 :
            detective["score"]-=3
        else :
            detective["score"]=0
        print("| Mauvaise réponse, vous perdez 3 points, il vous reste {} tentatives !".format(tentative))
        essai = input("| L'incohérence est dans la phrase : ")
        while essai not in dico_enigme["choix"].keys():
            essai = input("| Votre réponse ne correspond à aucune proposition, veillez à écrire la lettre correspondante en majuscule. L'incohérence est dans la phrase : ")
        tentative -= 1
    if essai == dico_enigme["bonne_reponse"]:
        print("| Bonne réponse ! Vous gagnez 10 points !")
        detective["score"] += 10
        return True
    else:
        if detective["score"] >= 3:
            detective["score"] -= 3
        else:
            detective["score"] = 0
        print("| Perdu ! Vous perdez 3 points. La bonne réponse était la proposition : {}".format(dico_enigme["bonne_reponse"]))
        return False

def horaires(detective) :
    enigme4 = _charger_enigme("E04")
    n=1
    evenements={}
    for i in enigme4["evenements"] :
        evenements[n]=i["evenement"]
        n+=1
    print("-" * 116)
    print("| {:^112} |".format("ENIGME {} : {}. (3 essais) ".format(enigme4["id"], enigme4["titre"])))
    print("-" * 116)
    time.sleep(0.6)
    print("| La logique et la déduction sont des qualités importantes pour un bon détective.")
    print("| Retrouvez l'ordre de déroulement des événements suivants : ")
    time.sleep(0.8)
    affiches={}
    for j in range(len(evenements)):
        time.sleep(0.5)
        proposition = random.randint(1, len(evenements))
        while proposition in affiches.values():
            proposition = random.randint(1, len(evenements))
        print("| {} : {}".format(j + 1, evenements[proposition]))
        affiches[j+1]=proposition
    time.sleep(0.8)
    tentative = 3
    while tentative > 0 :
        essai=input("| Indiquez l'ordre que vous pensez être le bon (écrivez simplement les numéros à la suite) : ")
        valide = False
        while not valide:
            valide = True
            if len(essai) != len(evenements):
                valide = False
            for i in essai:
                if i not in "123456":
                    valide = False
            for i in range(len(essai)):
                for j in range(i + 1, len(essai)):
                    if essai[i] == essai[j]:
                        valide = False
            if not valide:
                essai = input("| Veuillez entrer 6 numéros différents allant de 1 à 6 (sans autres caractères) : ")
        n=0
        for i in essai :
            if affiches[int(i)] == n+1 :
                n+=1
        if n==len(affiches) :
            print("| Bonne réponse, vous avez retrouvé la bonne chronologie ! Vous gagnez 10 points !")
            detective["score"] += 10
            return True
        else :
            tentative -= 1
            if tentative != 0:
                print("| Mauvaise réponse, vous perdez 3 points, il vous reste {} tentatives !".format(tentative))
            if detective["score"] >= 3:
                detective["score"] -= 3
            else:
                detective["score"] = 0
    print("| Perdu ! Vous perdez 3 points. Le bon ordre était : ")
    for i in evenements :
        print("- {}".format(evenements[i]))
    return False


