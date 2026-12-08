import json

def chemin(nom):
    return 'data/{}'.format(nom)

def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as f:
        donnees = json.load(f)
    return donnees

def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)

def noter_au_journal(message):
    with open(chemin("journal_enquete.txt"), 'a', encoding="utf-8") as f:
        f.write(message + "\n")

def remplacer_rapport(contenu):
    with open(chemin("rapport_final.txt"), 'w', encoding="utf-8") as f:
        f.write(contenu)

def trier(scores):
    L = []
    for code in scores:
        L.append((code, scores[code]))
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if L[j][1] > L[i][1]:
                L[i], L[j] = L[j], L[i]
    return L