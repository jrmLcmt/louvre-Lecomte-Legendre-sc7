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

def shifumi(detective) :
    signes=["pierre","feuille","ciseaux"]
    print("-" * 116)
    print("| {:^112} |".format("Partie de pierre-feuille-ciseaux"))
    print("-" * 116)
    time.sleep(0.6)
    print("| Remportez 3 manches pour terminer le jeu. Vous perdez 1 point à chaque défaite et en gagnez 2 à chaque victoire.")
    print("| Allons-y")
    manche=1
    victoire=0
    while victoire!=3 :
        signe_ordi=random.choice(signes)
        signe_joueur=_normaliser(input("| Manche {} - pierre-feuille-ciseaux : ".format(manche)))
        while signe_joueur not in signes :
            signe_joueur=_normaliser(input("| Veuillez entrer un signe existant :"))
        time.sleep(0.5)
        print("| Votre signe : {} - signe de l'adversaire : {}".format(signe_joueur, signe_ordi))
        if (signe_joueur=="pierre" and signe_ordi=="ciseaux") or (signe_joueur=="feuille" and signe_ordi=="pierre") or (signe_joueur=="ciseaux" and signe_ordi=="feuille") :
            victoire+=1
            print("| Bravo ! Vous gagnez 2 points !")
            detective["score"] += 2
            print("| Manches remportées : {}/3".format(victoire))
        elif (signe_ordi=="pierre" and signe_joueur=="ciseaux") or (signe_ordi=="feuille" and signe_joueur=="pierre") or (signe_ordi=="ciseaux" and signe_joueur=="feuille") :
            print("| Perdu ! Vous perdez 1 point")
            if detective["score"] >= 1:
                detective["score"] -= 1
            else:
                detective["score"] = 0
            print("| Manches remportées : {}/3".format(victoire))
        else :
            print("| Egalité !")
            print("| Manches remportées : {}/3".format(victoire))
        manche += 1
    print("| Vous avez réussi. Je vais donc vous dire ce que je sais !")
    time.sleep(2)
    return True

def juste_prix(detective) :
    print("-" * 116)
    print("| {:^112} |".format("Partie de Juste Prix"))
    print("-" * 116)
    time.sleep(0.6)
    print("| Trouvez le nombre entre 0 et 1000 compris pour continuer. Vous perdez 1 point tous les 2 essais et en gagnez 15 après avoir trouvé.")
    print("| Tout nombre entré supérieur à 1000 sera remplacé par 1000.")
    time.sleep(0.3)
    nb_secret=random.randint(0,1000)
    essai=0
    tentative=-1
    while tentative!=nb_secret :
        tentative=input("| Trouvez le nombre entre 0 et 1000 : ")
        valide=False
        while not valide :
            valide=True
            if tentative=="" :
                valide=False
            for i in tentative :
                if i not in "0123456789" :
                    valide=False
            if not valide :
                tentative = input("| Trouvez le nombre entre 0 et 1000 : ")
        tentative=int(tentative)
        if tentative>1000 :
            tentative=1000
        if tentative<nb_secret :
            print("| C'est + !")
        elif tentative>nb_secret :
            print("| C'est - !")
        essai+=1
        if essai%2==0 and tentative!=nb_secret :
            print("| Vous perdez 1 point.")
            if detective["score"] >= 1:
                detective["score"] -= 1
            else:
                detective["score"] = 0
    print("| Bravo ! Vous gagnez 15 points !")
    detective["score"] += 15
    time.sleep(2)
    return True

def calcul_mental(detective) :
    print("-" * 116)
    print("| {:^112} |".format("Epreuve de calcul mental"))
    print("-" * 116)
    time.sleep(0.6)
    print("| Résolvez ces 3 calculs pour obtenir le témoignage :")
    time.sleep(0.4)
    print("- Niveau 1 : addition et soustraction")
    time.sleep(0.4)
    print("- Niveau 2 : multiplication et priorité")
    time.sleep(0.4)
    print("- Niveau 3 : énigme de calcul")
    time.sleep(0.4)
    _niveau1(detective)
    _niveau2(detective)
    _niveau3(detective)
    print("| Vous avez réussi les 3 niveaux ! Voici mon témoignage.")
    time.sleep(2)
    return True

def _niveau1(detective) :
    print("| 1er niveau - donnez le résultat de cette opération : ")
    resultat = input("| 24 + 12 - 5 + 3 - 24 + 6 - 7 = ")
    valide = False
    while not valide:
        valide = True
        if resultat == "":
            valide = False
        for i in resultat:
            if i not in "0123456789":
                valide = False
        if not valide:
            resultat = input("| 24 + 12 - 5 + 3 - 24 + 6 - 7 = ")
    while resultat!="9" :
        print("| Vous perdez 1 point.")
        if detective["score"] >= 1:
            detective["score"] -= 1
        else:
            detective["score"] = 0
        resultat=input("| 24 + 12 - 5 + 3 - 24 + 6 - 7 = ")
        valide = False
        while not valide:
            valide = True
            if resultat == "":
                valide = False
            for i in resultat:
                if i not in "0123456789":
                    valide = False
            if not valide:
                resultat = input("| 24 + 12 - 5 + 3 - 24 + 6 - 7 = ")
    print("| Bravo ! Vous gagnez 3 points et passez au niveau suivant !")
    detective["score"] += 3
    time.sleep(1)

def _niveau2(detective) :
    print("| 2e niveau - Donnez le résultat de cette opération : ")
    resultat = input("| 18 + 6 × 7 − 4 × 9 + 15 − 5 × 3 = ")
    valide = False
    while not valide:
        valide = True
        if resultat == "":
            valide = False
        for i in resultat:
            if i not in "0123456789":
                valide = False
        if not valide:
            resultat = input("| 18 + 6 × 7 − 4 × 9 + 15 − 5 × 3 = ")
    while resultat != "24":
        print("| Vous perdez 1 point.")
        if detective["score"] >= 1:
            detective["score"] -= 1
        else:
            detective["score"] = 0
        resultat = input("| 18 + 6 × 7 − 4 × 9 + 15 − 5 × 3  = ")
        valide = False
        while not valide:
            valide = True
            if resultat == "":
                valide = False
            for i in resultat:
                if i not in "0123456789":
                    valide = False
            if not valide:
                resultat = input("| 18 + 6 × 7 − 4 × 9 + 15 − 5 × 3  = ")
    print("| Bravo ! Vous gagnez 3 points et passez au niveau suivant !")
    detective["score"] += 3
    time.sleep(1)

def _niveau3(detective) :
    print("| 3e niveau - résolvez cette énigme : ")
    print("| Le gardien du musée a trois fois l'âge de son apprenti. Dans 10 ans, il aura deux fois l'âge de son apprenti. ")
    resultat = input("| Quel âge a actuellement l'apprenti ? : ")
    valide = False
    while not valide:
        valide = True
        if resultat == "":
            valide = False
        for i in resultat:
            if i not in "0123456789":
                valide = False
        if not valide:
            resultat = input("| Quel âge a actuellement l'apprenti ? : ")
    while resultat != "10":
        print("| Vous perdez 1 point.")
        if detective["score"] >= 1:
            detective["score"] -= 1
        else:
            detective["score"] = 0
        resultat = input("| Quel âge a actuellement l'apprenti ? : ")
        valide = False
        while not valide:
            valide = True
            if resultat == "":
                valide = False
            for i in resultat:
                if i not in "0123456789":
                    valide = False
            if not valide:
                resultat = input("| Quel âge a actuellement l'apprenti ? : ")
    print("| Bravo ! Vous gagnez 3 points !")
    detective["score"] += 3
    time.sleep(1)


def mastermind(detective) :
    print("-" * 116)
    print("| {:^112} |".format("Jeu du mastermind"))
    print("-" * 116)
    time.sleep(0.6)
    print("| Trouvez le code secret composé uniquement de 4 lettres différentes pour obtenir le témoignage.")
    print("| V = bien placée - ~ = mal placé - F = pas dans le code ")
    time.sleep(0.4)
    lettres="abcdefghijklmnopqrstuvwxyz"
    combin_secret=""
    for i in range(4) :
        a=random.choice(lettres)
        while a in combin_secret :
            a=random.choice(lettres)
        combin_secret += a
    tentative = _normaliser(input("| code secret (entrez 4 lettres différentes) : "))
    valide = False
    while not valide:
        valide = True
        if tentative == "":
            valide = False
        for i in tentative:
            if i not in lettres:
                valide = False
        if len(tentative) != 4:
            valide = False
        for i in range(len(tentative)) :
            for j in range(i+1,len(tentative)) :
                if tentative[i]==tentative[j] :
                    valide=False
        if not valide:
            tentative = _normaliser(input("| code secret (entrez 4 lettres différentes) : "))
    essai=1
    while tentative!=combin_secret :
        time.sleep(0.5)
        print("-"*47,end="")
        for j in range(len(tentative)) :
            if tentative[j]==combin_secret[j] :
                print("V",end="")
            if tentative[j]!=combin_secret[j] and tentative[j] in combin_secret :
                print("~",end="")
            if tentative[j] not in combin_secret :
                print("F",end="")
        if essai%3==0 :
            print("| Vous perdez 1 point.")
            if detective["score"] >= 1:
                detective["score"] -= 1
            else:
                detective["score"] = 0
        print("\n")
        essai+=1
        tentative = _normaliser(input("| code secret (entrez 4 lettres différentes) : "))
        valide = False
        while not valide:
            valide = True
            if tentative == "":
                valide = False
            for i in tentative:
                if i not in lettres:
                    valide = False
            if len(tentative) != 4:
                valide = False
            for i in range(len(tentative)):
                for j in range(i + 1, len(tentative)):
                    if tentative[i] == tentative[j]:
                        valide = False
            if not valide:
                tentative = _normaliser(input("| code secret (entrez 4 lettres différentes) : "))
    print("| Bravo ! Vous avez trouvé le code  ! Vous gagnez 10 points et accédez au témoignage.")
    detective["score"] += 10
    time.sleep(2)
    return True

def _mot_melange(detective) :
    print("-" * 116)
    print("| {:^112} |".format("Retrouvez les mots"))
    print("-" * 116)
    time.sleep(0.6)
    mots=["enquete","bijou","enigme","camera","suspect","complice"]
    print("| Dans la liste suivante, remettez les lettres dans l'ordre pour retrouver les mots : ")
    print("| quentee - ijbou - gmeine - meraca - pescuts - lpicceom")
    mots_trouves=[]
    while len(mots_trouves)!=len(mots) :
        tentative=_normaliser(input("| écrivez l'un des mots correctement : "))
        if tentative in mots and tentative not in mots_trouves :
            print("| Vous avez trouvé un mot !")
            mots_trouves.append(tentative)
        if tentative not in mots :
            print("| Ce mot ne fait pas parti de la liste, vous perdez 1 point.")
            if detective["score"] >= 1:
                detective["score"] -= 1
            else:
                detective["score"] = 0
    print("| Vous avez retrouvé tous les mots ! Vous gagnez 8 points et accédez au témoignage.")
    detective["score"] += 8
    time.sleep(2)
    return True