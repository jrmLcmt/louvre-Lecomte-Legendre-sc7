# louvre-Lecomte-Legendre-sc7
projet en python réalisé par Thibaud Legendre et Jérémy Lecomte
# Présentation du projet : 
'Le Mystère du Louvre' est un jeu d'enquête policière textuel développé en Python et jouable dans un terminal. 

L'enquête se déroule en six chapitres.

À chaque nouvelle partie, le scénario est tiré au sort parmi quatre possibilités : voleur unique; voleur complice; mise en scène; faux vol

# installation
Récupérer le dépôt GitHub du projet sur l'ordinateur.

Conserver les fichiers Python à la racine du projet et les fichiers JSON fournis dans le dossier data/.

Ouvrir le dossier du projet dans PyCharm.

# Comment lancer/reprendre une partie ?

Pour lancer le jeu, ouvrir le projet dans PyCharm, puis exécuter le fichier main.py.

Le joueur saisit un nom de détective, découvre le contexte de l'enquête, puis progresse dans les chapitres.

# Fonctionnalités principales : 
Génération aléatoire de quatre types d'affaires.

Sept visiteurs et cinq employés pouvant être interrogés.

Témoignages adaptés au scénario et micro-attitudes aléatoires avec 4 mini-jeux (bonus) qui se lancent aléatoirement chacun avant le témoignage d'un personnage différent à chaque partie.

Découverte et analyse d'indices, avec scores de suspicion.

Quatre mini-jeux : code logique, recherche de mots-clés, détection d'incohérences et reconstitution chronologique.

Progression en six chapitres gérée par le module jeu.py, avec un système de sauvegarde et de reprise assuré par sauvegarde.py.

Accusation finale, quatre dénouements possibles, journal d'enquête et rapport final.

# journal de bord
chronologie du projet : projet réalisé module par module avec répartition des fonctions ou des modules entre les deux contributeurs. main -> utils -> personnages -> indices -> enquête -> sauvegarde -> mini-jeux -> jeu 
Les difficultés rencontrées étaient principalement liées à Git, mais elles ont été résolues et tout s'est bien déroulé par la suite.
À l'issue des différents tests réalisés, aucun bug bloquant n'a été identifié dans la version finale du programme.

répartition des tâches : 
- module main :

titre : jeremy

main : travail à deux
- module utils 

chemin et charger_fichier : jeremy 

ecrire_json, noter_au_journal, remplacer_rapport, trier : thibaud
- module personnages :

_lire_personnages et variables : jeremy
- modules indices :

choisir_indices et analyser : jeremy

_cibles, cartes_trouvees, afficher_cartes, afficher_scores : thibaud
- module mini_jeux :

_charger_enigme, _normaliser, enigme_logique, mots_cles, incoherence, horaires : jeremy

- module enquête :

trouver_personne,interroger : thibaud

- module sauvegarde : 

verifier, charger, sauvegarder, effacer : thibaud 

- module jeu :

entrer, _chapitre2,_chapitre3,debuter_enquete : thibaud

_generer_partie, _afficher_etat, _relever_indice, _chapitre1, _chapitre4, _chapitre5, _chapitre6, _conclure : jeremy

# Contrôle, tests et validation
Le programme vérifie notamment les codes de personnages au chapitre 3, les choix proposés dans le mini-jeu d'incohérences, l'ordre des événements dans le mini-jeu chronologique et les codes d'accusation finale. Les saisies de l'utilisateur sont vérifiées et redemandées lorsqu'elles ne correspondent pas aux valeurs attendues. Certaines réponses sont également simplifiées grâce à la fonction _normaliser().

Les tests ont été réalisés pour la plupart grâce à des initialisations de variables en dur après la création d'une ou plusieurs fonctions et chapitre après chapitre.
Les tests finaux (lancement du jeu au complet) ont permis de confirmer le fonctionnement de toutes les fonctions, la fonctionnalité de sauvegarde et tous les scénarios possibles. 
Nous avons par exemple testé la sauvegarde en interrompant une partie, puis en la reprenant. Le détective conservait sa progression et les informations de l'enquête.

# Captures d'écran
introduction : 

![Introduction du jeu](captures/introduction.png)
témoignage :

![exemple de temoignage](captures/exemple_témoignage.png)
sauvegarde de partie :

![exemple de reprise de partie](captures/sauvegarde_de_partie.png)

exemple de test de l'énigme 1 :

![exemple de test d'énigme'](captures/test_enigme.png)

