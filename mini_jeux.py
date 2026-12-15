from utils import *
import time

def _charger_enigme(identifiant) :
    enigmes=charger_fichier("enigmes.json")
    for enigme in enigmes :
        if enigme["id"] == identifiant :
            return enigme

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
    print("| énigme E01 : trouver code de la salle des caméras. (3 essais) ")
    time.sleep(0.3)
    print("| La salle des caméras est vérouillée par un cadenas à trois chiffres !")
    time.sleep(0.3)
    print("| Le technicien a laissé une note : « Le code d'accès est le nombre de lettres de GALERIE D'APOLLON (sans espace ni apostrophe), suivi du nombre de pièces dérobées ».")
    tentative=3
    essai =int(input("| code d'accès : "))
    tentative-=1
    while tentative>0 and essai!=154 :
        print("| Mauvaise réponse, il vous reste {} tentatives !".format(tentative))
        essai=int(input("| code d'accès : "))
        tentative-=1
    if essai==154 :
        print("| Bonne réponse ! Vous gagnez 10 points !")
        detective["score"]+=10
        return True
    else :
        print("| Vous n'avez pas trouvé le code ! * vous forcez la porte à l'aide d'un pied-de-biche. * ")
        print("| Vous perdez 10 points !")
        if detective["score"]>=10 :
            detective["score"]-=10
        else :
            detective["score"]=0
        return False

def mots_cles(detective) :
    print("| énigme E02 : Mot-clé du registre de nuit. (3 essais) ")
    time.sleep(0.3)
    print("| Vous consultez le registre de la clé USB et ce registre s'affiche : ")
    time.sleep(0.3)
    print("| 23:41 porte B — passage réserves. 23:47 couloir sud — aller réserves. 23:55 retour réserves. 00:03 réserves nord — contrôle. 00:12 réserves : rien à signaler. ")
    time.sleep(0.3)
    print("| Vous remarquez qu'un mot revient souvent. Indiquez lequel :")
    tentative = 3
    essai = input("| mot-clé : ")
    essai=_normaliser(essai)
    tentative -= 1
    while tentative > 0 and essai != "reserves":
        if detective["score"]>=2 :
            detective["score"]-=2
        else :
            detective["score"]=0
        print("| Mauvaise réponse, vous perdez 2 points, il vous reste {} tentatives !".format(tentative))
        essai = input("| mot-clé : ")
        essai = _normaliser(essai)
        tentative -= 1
    if essai == "reserves":
        print("| Bonne réponse ! Vous gagnez 10 points !")
        detective["score"] += 10
        return True
    else:
        print("| Perdu ! Le mot clé était : réserves")
        return False


