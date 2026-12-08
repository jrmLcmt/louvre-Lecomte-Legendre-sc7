from utils import *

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
    print("énigme E01 : trouver code de la salle des caméras : ")
    print(" Le code d'accès est le nombre de lettres de GALERIE D'APOLLON (sans espace ni apostrophe), suivi du nombre de pièces dérobées.")
    tentative=1
    essai =int(input("code d'accès : "))
    while tentative<=3 and essai!=code :
        print("Mauvaise réponse, il vous reste {} tentatives !".format(tentative))
        essai=int(input("code d'accès : "))
        #à finir
