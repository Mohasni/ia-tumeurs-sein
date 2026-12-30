# Résultats

## Version 4, sur BreaKHis

7 909 images, 70 cas : 16 bénins et 54 malins. Chaque cas compte autant, quel que soit son nombre d'images. Entre crochets : intervalle à 95 %.

## Avec un seul seuil

| | AUC | Cancers détectés | Cas bénins reconnus |
|---|---|---|---|
| 1 image, toutes | 0,934 | 94 % [89 à 98] | 75 % [64 à 86] |
| 1 image, grossissement 40 | 0,915 | 95 % [92 à 98] | 72 % [58 à 86] |
| 1 image, grossissement 100 | 0,952 | 94 % [88 à 98] | 79 % [67 à 90] |
| 1 image, grossissement 200 | 0,951 | 93 % [87 à 98] | 80 % [68 à 90] |
| 1 image, grossissement 400 | 0,905 | 93 % [87 à 98] | 68 % [52 à 83] |
| **5 images** | **0,971** | **94 % [87 à 98]** | **86 % [71 à 99]** |

## Avec la réponse « à vérifier »

| | Cancers dits bénins | Bénins dits malins | Cancers à vérifier | Bénins à vérifier |
|---|---|---|---|---|
| 1 image | 3 % [1 à 7] | 6 % [1 à 11] | 24 % [18 à 31] | 38 % [27 à 49] |
| **5 images** | **5 % [0 à 11]** | **8 % [0 à 21]** | **9 % [4 à 16]** | **16 % [3 à 33]** |

L'objectif était de 2 % et 5 %. Il n'est pas atteint sur des cas jamais vus.

## Les cancers manqués

Avec 5 images, trois cas concentrent presque toutes les erreurs graves : deux carcinomes papillaires et un mucineux. Leurs images ressemblent, pour l'IA, à celles de tumeurs bénignes. Changer la façon de réunir les 5 images (médiane, maximum, moyenne des plus élevées) n'a pas réglé le problème.

## Ce que l'IA ne sait pas faire

Elle ne reconnaît pas de façon fiable les 8 types de tumeurs. Certains n'ont que 2 à 7 cas. Seule la distinction entre bénin et malin est présentée ici.

## Examen externe de la version 4, sur BACH

400 images, 100 par catégorie, jamais vues et sans réentraînement. Seuils de la version 4, à la finesse du grossissement 40.

| | Résultat | Objectif |
|---|---|---|
| AUC | 0,817 | |
| Cancers détectés | 98 % [96 à 100] | 95 % |
| Images sans cancer reconnues | 33 % [26 à 40] | 80 %, **non atteint** |

| Catégorie | L'IA dit « cancer » |
|---|---|
| Tissu normal | 73 % |
| Lésion bénigne | 61 % |
| Cancer in situ | 99 % |
| Cancer invasif | 97 % |

Changer le seuil n'aurait pas suffi : même réglé sur BACH, il ne reconnaîtrait qu'environ 40 % des images sans cancer.

## Version 5, formée avec BreaKHis et BACH

Validation croisée imbriquée, une image à la fois. Chaque image est jugée par une IA qui n'a pas vu son groupe, mais qui connaît son jeu de données.

| | AUC | Cancers détectés | Images sans cancer reconnues |
|---|---|---|---|
| BACH | 0,976 | 96 % [88 à 99] | 86 % [79 à 96] |
| BreaKHis, grossissement 40 | 0,944 | 97 % [95 à 99] | 70 % [53 à 86] |

Contrôle : formée sur BACH seul et testée sur BreaKHis, l'IA obtient une AUC de 0,54, presque le hasard. Apprendre dans un hôpital ne suffit pas à réussir dans un autre.

## La suite

- Tester la version 5 dans un hôpital inconnu, avec un troisième jeu de données.
- Faire une application de démonstration seulement si ce test est réussi.
