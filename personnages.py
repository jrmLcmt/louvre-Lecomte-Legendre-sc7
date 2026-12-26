import json


def _lire_personnages(nom_fichier) :
    persos = ()
    with open("data/{}".format(nom_fichier), 'r', encoding='utf-8') as f:
        donnees = json.load(f)
        for i in range(len(donnees)) :
            tuple_int = (donnees[i]['code'], donnees[i]['nom'], donnees[i]['role'])
            persos += (tuple_int,)
    return persos

VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")

CODES={}
for i in VISITEURS :
     CODES[i[0]]=i[1]
for j in EMPLOYES :
     CODES[j[0]]=j[1]
CODES[None]="aucun"