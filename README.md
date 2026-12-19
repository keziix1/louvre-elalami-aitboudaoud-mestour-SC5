# Le Mystère du Louvre

Enquête policière interactive en Python, jouable dans le terminal.

## 1. Présentation générale

Le joueur incarne un détective chargé de résoudre la disparition de quatre bijoux de la Galerie d'Apollon (Louvre). À chaque partie, le type d'affaire, le coupable, l'éventuel complice et le visiteur piégé sont tirés au hasard : voleur seul, voleur avec complice, mise en scène ou faux vol.

### Contributeurs

- Aymen El Alami
- Adam AIT BOUDAOUD
- Camille MESTOUR

### Installation

```
git clone https://github.com/UTILISATEUR/louvre-nom1-nom2-groupe.git
cd louvre-nom1-nom2-groupe
```

Python 3 est nécessaire. Aucune bibliothèque externe n'est utilisée (modules `json`, `os`, `time`, `random` uniquement).

### Utilisation

Lancer depuis la racine du projet :

```
python main.py
```

Au premier lancement, le programme demande le nom du détective. Si une sauvegarde existe, il propose de la reprendre.

### Fonctionnalités principales

- génération aléatoire de l'affaire
- gestion des suspects
- interrogatoires (témoignages et micro-attitudes selon le scénario)
- découverte et analyse des indices, scores de suspicion
- quatre mini-jeux : énigme logique, mots-clés, incohérences, reconstruction d'horaires
- progression dans six chapitres
- sauvegarde automatique après chaque chapitre et reprise
- accusation finale, quatre dénouements, rapport final

### Organisation

```
projet_louvre/
├── main.py
├── jeu.py
├── enquete.py
├── personnages.py
├── indices.py
├── utils.py
├── mini_jeux.py
├── sauvegarde.py
├── data/   (fichiers JSON, journal_enquete.txt, rapport_final.txt, verite_partie.json)
└── README.md
```

## 2. Journal de bord

### Chronologie du projet

- 02/12/2026 : création du dépôt, de l'arborescence, ajout des collaborateurs et copie des fichiers JSON dans `data/`
- 05/12/2026 : `utils.py`, `personnages.py` et `main.py`
- 08/12/2026 : `sauvegarde.py`, génération de l'affaire (`_generer_partie`) et chapitre 1
- 11/12/2026 : `indices.py` (choix des indices, ciblage, scores de suspicion) et chapitre 2 avec l'énigme logique
- 14/12/2026 : `enquete.py`, chapitre 3 et mini-jeu des mots-clés
- 17/12/2026 : tests des chapitres 1 à 3, correction des doublons d'indices, reprise de sauvegarde
- 19/12/2026 : chapitres 4 à 6, mini-jeux restants, adaptation aux JSON de l'enseignant, README
- 20/12/2026 : dépôt intermédiaire

Difficultés rencontrées : gestion des saisies invalides dans le mini-jeu des incohérences (une saisie hors A, B ou C ne doit pas compter comme tentative), vérification d'une sauvegarde absente ou vide sans `try/except`, et plafonnement des scores entre 0 et 100.

### Répartition des tâches

| Membre | Modules / fonctionnalités |
|---|---|
| Aymen El Alami | `utils.py`, `personnages.py`, `main.py`, `sauvegarde.py`, `jeu.py` (génération de l'affaire, six chapitres, dénouements) |
| Adam AIT BOUDAOUD | `indices.py`, `mini_jeux.py` (quatre mini-jeux), tests des scores de suspicion |
| Camille MESTOUR | `enquete.py`, README, mise en place de Git/GitHub |

## 3. Contrôle, tests et validation

### Gestion des entrées et des erreurs

- nom du détective : saisie obligatoirement non vide
- chapitre 3 : code inconnu refusé, commandes `aide` et `suite`
- énigme logique, mots-clés, horaires : trois tentatives maximum, le joueur n'est jamais bloqué
- incohérences : une saisie autre que A, B ou C n'est pas comptée comme tentative
- accusation : codes validés (V01 à V07, E01 à E05, ou `aucun`)
- scores de suspicion toujours compris entre 0 et 100
- pas de doublon dans les suspects identifiés ni dans les indices
- sauvegarde absente ou vide : une nouvelle partie démarre

### Bugs connus

- La sauvegarde n'a lieu qu'à la fin de chaque chapitre : si le joueur quitte en plein chapitre (Ctrl+C), il reprend au début de ce chapitre.
- Répondre autre chose que « o » à la question « Reprendre ? » lance une nouvelle partie et écrase l'ancienne sauvegarde au chapitre suivant.
- Le programme doit être lancé depuis la racine du projet, sinon le dossier `data/` n'est pas trouvé.
- Un fichier JSON de `data/` absent ou mal formé fait planter le programme, car les exceptions ne sont pas gérées (`try/except` interdit).
- Les mini-jeux de saisie ne tolèrent pas les fautes de frappe (seuls les accents et la casse sont ignorés).

### Stratégies de test

| Test | Résultat attendu | Résultat obtenu |
|---|---|---|
| Nom du détective vide ou composé d'espaces | nouvelle demande de saisie | Message « Le nom ne peut pas être vide », saisie redemandée : OK |
| Interroger deux fois V01, puis E02 | +5 points par personne, une seule fois ; V01 une seule fois dans les suspects ; E02 absent des suspects | Score 10, suspects `["V01"]`, interrogés `["V01", "E02"]` : OK |
| Code inconnu et commande `aide` au chapitre 3 | message d'erreur, puis rappel de la liste | « Code inconnu », liste des visiteurs et employés affichée : OK |
| Fin du chapitre 3 (`suite`) avec mots-clés réussis | indices I03, I04 puis I05 ajoutés | `["I03", "I04", "I05"]` : OK |
| Quitter après le chapitre 3, relancer et reprendre (`o`) | même scénario, nom et état de la sauvegarde restaurés | Sauvegarde au chapitre 4, reprise avec le même type d'affaire et le nom d'origine : OK |
| Parcours complet sur 40 parties aléatoires | les quatre types d'affaire apparaissent, aucun plantage, pas de doublon d'indice | Les quatre types obtenus, aucune erreur : OK |
| Dénouement affaire résolue | +60 | Coupable et complice corrects : 60 ; faux vol sans accusation : 60 : OK |
| Dénouement coupable trouvé, complice manquant | +30 | 30 : OK |
| Dénouement erreur judiciaire | +10 | Mauvais coupable : 10 ; accusation dans un faux vol : 10 ; complice accusé à tort : 10 : OK |
| Dénouement affaire non résolue | +5 | Aucun accusé alors qu'un coupable existe : 5 : OK |

## Contributeurs

- [keziix1](https://github.com/keziix1)
- [Kami39425856](https://github.com/Kami39425856)
