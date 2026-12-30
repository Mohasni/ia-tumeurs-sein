# IA et tumeurs du sein

> Une IA qui regarde des images de microscope, estime le risque de cancer et dit « à vérifier » quand elle doute. Projet d'étude personnel, décembre 2026.

**Projet d'étude, pas un outil médical.** Il ne doit servir ni à poser un diagnostic, ni à prendre une décision de santé.

![Réponses de l'IA avec 5 images par cas](images/reponses.png)

*Version 4, sur BreaKHis uniquement. Dans d'autres hôpitaux, elle donne beaucoup plus de fausses alertes : voir [l'examen externe](#lexamen-dans-dautres-hôpitaux).*

**English summary.** Breast tumour classification on the public BreaKHis dataset. A frozen pathology foundation model (H-optimus-0) turns each image into a feature vector, then a logistic regression estimates a benign/malignant risk. Decision thresholds are chosen with nested cross-validation, split by case, and the model can abstain. On an external dataset (BACH), version 4 kept 98% sensitivity but only 33% specificity. Version 5 also learns from BACH; its performance in an unseen hospital is still unproven. This repository is a showcase: the full code and the trained model are private. Study project, not a medical device.

> **Dépôt vitrine.** Le code complet et le modèle entraîné sont privés. On trouve ici la méthode, les résultats, les limites et deux extraits de code.

| À lire | Contenu |
|---|---|
| [**Méthode**](docs/methode.md) | Les étapes, les choix et la façon de tester honnêtement |
| [**Résultats**](docs/resultats.md) | Les chiffres détaillés, les erreurs et les limites |
| [**Extraits de code**](extraits/README.md) | Deux extraits commentés, en Python |

---

## En bref

| | |
|---|---|
| **Question** | Une IA simple peut-elle distinguer une tumeur bénigne d'un cancer, et savoir quand elle ne sait pas ? |
| **Données** | [BreaKHis](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) : 7 909 images publiques, regroupées en 70 cas. [BACH](https://zenodo.org/records/3632035) : 400 images d'hôpitaux portugais |
| **Approche** | Un modèle de pathologie déjà entraîné, puis une petite couche apprise par-dessus |
| **Résultat** | Bon sur les données d'origine, insuffisant dans d'autres hôpitaux : 98 % des cancers détectés, mais 33 % seulement des images sans cancer reconnues |
| **Statut** | Version 5 entraînée, à tester dans un hôpital inconnu. Pas d'application tant que l'IA n'est pas fiable |

## Comment ça marche

```mermaid
flowchart LR
    A["Image de microscope"] --> B["6 morceaux<br/>de 224 pixels"]
    B --> C["H-optimus-0<br/>modèle déjà entraîné"]
    C --> D["Empreinte<br/>1536 nombres"]
    D --> E["Régression logistique"]
    E --> F{"Risque"}
    F -->|faible| G["Bénin"]
    F -->|entre les deux| H["À vérifier"]
    F -->|élevé| I["Malin"]
```

Entraîner un grand modèle d'images demande énormément de données. Ici, le grand modèle n'est pas modifié : seule la dernière étape est apprise. Comme un pathologiste qui regarde plusieurs zones avant de conclure, l'IA peut réunir 5 images d'un même cas.

## Résultats sur BreaKHis (version 4)

| | AUC | Cancers détectés | Cas bénins reconnus |
|---|---|---|---|
| **1 image** | 0,93 | 94 % (89 à 98) | 75 % (64 à 86) |
| **5 images** | 0,97 | 94 % (87 à 98) | 86 % (71 à 99) |

Entre parenthèses : intervalle à 95 %. AUC : 1 est parfait, 0,5 revient à tirer au hasard. Ce tableau donne la réponse sans abstention ; le graphique du haut, celle avec « à vérifier ».

## L'examen dans d'autres hôpitaux

La version 4 a été testée sur BACH sans réentraînement, avec des règles fixées avant de voir le résultat. L'objectif de 80 % d'images sans cancer reconnues n'est pas atteint. Une cause probable : BreaKHis ne contient pas de tissu normal, et l'IA n'avait donc jamais appris à le reconnaître.

La version 5 apprend aussi avec BACH. Sur une image de BACH :

| | Cancers détectés | Images sans cancer reconnues |
|---|---|---|
| **Version 4**, qui découvre ces hôpitaux | 98 % (96 à 100) | 33 % (26 à 40) |
| **Version 5**, qui a appris avec d'autres images de BACH | 96 % (88 à 99) | 86 % (79 à 96) |

**La comparaison avantage la version 5**, qui connaît déjà ces hôpitaux. Et une IA formée sur BACH seul échoue sur BreaKHis (AUC 0,54, presque le hasard). La fiabilité dans un hôpital inconnu reste donc à prouver.

## Ce que j'ai appris

1. **Un bon score peut être trompeur.** Ma version 2 choisissait et mesurait son seuil sur les mêmes images. En corrigeant, les chiffres ont un peu changé, et surtout ils sont devenus plus fiables.
2. **Il faut séparer par cas, pas par image.** Sinon, l'IA reconnaît un cas déjà vu au lieu de reconnaître la maladie.
3. **Savoir dire « je ne sais pas » est utile.** Mais cela ne règle pas tout : environ 5 % des cancers restent classés bénins.
4. **Un bon score dans un hôpital ne garantit rien dans un autre.** Seul un test sur des images venues d'ailleurs l'a montré.

## Limites

- Le jeu de données est petit, avec seulement 16 cas bénins.
- L'IA manque encore des cancers, surtout trois cas de types papillaire et mucineux.
- La version 5 n'a pas été testée dans un hôpital inconnu.
- BACH n'indique pas quelle image vient de quelle patiente : elles sont regroupées par ressemblance, ce qui peut rendre les chiffres un peu optimistes.

## Stack technique

| Rôle | Technologies |
|---|---|
| **Images** | PyTorch, timm, H-optimus-0 |
| **Apprentissage et tests** | scikit-learn, NumPy |
| **Outils** | Python, Git, Claude Code (aide au développement) |

## Sources

- **Images** : BreaKHis. F. A. Spanhol, L. S. Oliveira, C. Petitjean, L. Heutte, *A Dataset for Breast Cancer Histopathological Image Classification*, IEEE Transactions on Biomedical Engineering, 2016. Licence CC BY 4.0, usage de recherche non commercial demandé par les auteurs. Aucune image n'est reproduite ici.
- **Images** : BACH. G. Aresta et al., *BACH: Grand Challenge on Breast Cancer Histology Images*, Medical Image Analysis, 2019. Licence CC BY-NC-ND 4.0. Aucune image n'est reproduite ici.
- **Modèle** : [H-optimus-0](https://huggingface.co/bioptimus/H-optimus-0), Bioptimus, licence Apache 2.0.

## Auteur

**Mohamed Hasni** · Concepteur Développeur d'Applications (titre RNCP niveau 6) · [Mon profil](https://github.com/Mohasni)

Textes, graphique et extraits © 2026 Mohamed Hasni, publiés pour la lecture : voir [LICENSE](LICENSE).
