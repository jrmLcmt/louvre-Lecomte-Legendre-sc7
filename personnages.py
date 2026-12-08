import json


def _lire_personnages(nom_fichier) :
    tuple = ()
    with open("data/{}".format(nom_fichier), 'r', encoding='utf-8') as f:
        donnees = json.load(f)
        for i in range(len(donnees)) :
            tuple_int = (donnees[i]['code'], donnees[i]['nom'], donnees[i]['role'])
            tuple += (tuple_int,)
    return tuple

VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")
print(VISITEURS)
CODES={}
for i in VISITEURS :
     CODES[i[0]]=i[1]
for j in EMPLOYES :
     CODES[j[0]]=j[1]