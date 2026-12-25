# IA et tumeurs du sein

> Une IA qui regarde des images de microscope, estime le risque de cancer et dit « à vérifier » quand elle doute. Projet d'étude personnel, décembre 2026.

**Projet d'étude, pas un outil médical.** Il ne doit servir ni à poser un diagnostic, ni à prendre une décision de santé.

![Réponses de l'IA avec 5 images par cas](images/reponses.png)

**English summary.** Breast tumour classification on the public BreaKHis dataset. A frozen pathology foundation model (H-optimus-0) turns each image into a feature vector, then a logistic regression estimates a benign/malignant risk. Decision thresholds are chosen with nested cross-validation, split by case, and the model can abstain. This repository is a showcase: the full code and the trained model are private. Study project, not a medical device.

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
| **Données** | [BreaKHis](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) : 7 909 images publiques, regroupées en 70 cas |
| **Approche** | Un modèle de pathologie déjà entraîné, puis une petite couche apprise par-dessus |
| **Résultat** | 94 % des cancers détectés et 86 % des cas bénins reconnus, avec 5 images par cas |
| **Statut** | Entraînement et évaluation faits. Application de démonstration à venir |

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

## Résultats

| | AUC | Cancers détectés | Cas bénins reconnus |
|---|---|---|---|
| **1 image** | 0,93 | 94 % (89 à 98) | 75 % (64 à 86) |
| **5 images** | 0,97 | 94 % (87 à 98) | 86 % (71 à 99) |

Entre parenthèses : intervalle à 95 %. AUC : 1 est parfait, 0,5 revient à tirer au hasard. Ce tableau donne la réponse sans abstention ; le graphique du haut, celle avec « à vérifier ».

## Ce que j'ai appris

1. **Un bon score peut être trompeur.** Ma version 2 choisissait et mesurait son seuil sur les mêmes images. En corrigeant, les chiffres ont un peu changé, et surtout ils sont devenus plus fiables.
2. **Il faut séparer par cas, pas par image.** Sinon, l'IA reconnaît un cas déjà vu au lieu de reconnaître la maladie.
3. **Savoir dire « je ne sais pas » est utile.** Mais cela ne règle pas tout : environ 5 % des cancers restent classés bénins.

## Limites

- Le jeu de données est petit, avec seulement 16 cas bénins.
- L'IA manque encore des cancers, surtout trois cas de types papillaire et mucineux.
- Rien n'a été testé sur des images d'un autre laboratoire.

## Stack technique

| Rôle | Technologies |
|---|---|
| **Images** | PyTorch, timm, H-optimus-0 |
| **Apprentissage et tests** | scikit-learn, NumPy |
| **Outils** | Python, Git, Claude Code (aide au développement) |

## Sources

- **Images** : BreaKHis. F. A. Spanhol, L. S. Oliveira, C. Petitjean, L. Heutte, *A Dataset for Breast Cancer Histopathological Image Classification*, IEEE Transactions on Biomedical Engineering, 2016. Licence CC BY 4.0, usage de recherche non commercial demandé par les auteurs. Aucune image n'est reproduite ici.
- **Modèle** : [H-optimus-0](https://huggingface.co/bioptimus/H-optimus-0), Bioptimus, licence Apache 2.0.

## Auteur

**Mohamed Hasni** · Concepteur Développeur d'Applications (titre RNCP niveau 6) · [Mon profil](https://github.com/Mohasni)

Textes, graphique et extraits © 2026 Mohamed Hasni, publiés pour la lecture : voir [LICENSE](LICENSE).
