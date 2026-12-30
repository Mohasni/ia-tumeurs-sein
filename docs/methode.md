# Méthode

## 1. Transformer chaque image en nombres

Chaque image est redimensionnée puis découpée en 6 morceaux de 224 pixels. H-optimus-0, un modèle déjà entraîné sur des images de pathologie, donne 1536 nombres par morceau. La moyenne des 6 forme l'empreinte de l'image.

Ce modèle n'est jamais modifié. C'est ce qui permet de travailler avec peu de données.

## 2. Apprendre la dernière étape

Jusqu'à la version 4, une régression logistique apprend à reconnaître 8 types de tumeurs à partir des empreintes. Le risque de cancer est la somme des probabilités des 4 types malins. Un modèle simple est plus facile à comprendre et risque moins d'apprendre par cœur.

## 3. Regrouper les images par cas

Un même cas compte des dizaines d'images qui se ressemblent. S'il se trouve à la fois dans l'entraînement et dans le test, le résultat paraît meilleur qu'il ne l'est. Toutes les images d'un cas restent donc du même côté.

Certains identifiants diffèrent seulement par leurs dernières lettres. Ils désignent sans doute plusieurs lames d'un même cas : ils sont réunis, ce qui donne 70 cas. Ce regroupement est déduit des noms de fichiers.

## 4. Choisir les seuils sans tricher

Le seuil décide à partir de quel risque on dit « malin ». Le choisir sur les cas de test donnerait des chiffres trop beaux. La validation croisée est donc imbriquée :

```mermaid
flowchart TD
    A["Tous les cas"] --> B["Cas de test<br/>mis de côté"]
    A --> C["Autres cas"]
    C --> D["Seconde validation croisée"] --> E["Choix des seuils"]
    E --> F["Mesure"]
    B --> F
```

L'opération est répétée avec 3 découpages différents. L'objectif fixé au départ est de détecter 95 % des cancers, car en rater un est plus grave qu'une fausse alerte.

## 5. Autoriser le doute

Avec deux seuils au lieu d'un, l'IA répond « bénin », « malin » ou « à vérifier ». Les seuils visent au plus 2 % de cancers dits bénins et 5 % de bénins dits malins. Cet objectif a été fixé avant de voir les résultats, et il n'est pas atteint sur les cas de test : voir les [résultats](resultats.md).

## 6. Apprendre avec un second jeu de données

La version 5 ajoute BACH, qui contient du tissu normal. Elle répond seulement « cancer » ou « pas cancer », car BACH ne donne pas les 8 types. Chaque jeu de données et chaque réponse pèsent autant, pour éviter que l'IA devine la réponse d'après le style des images. Les images de BACH qui se ressemblent beaucoup restent ensemble, car les patientes ne sont pas toutes indiquées.

## 7. Garder le modèle et ses seuils ensemble

Dans une ancienne version, le modèle et les seuils étaient dans deux fichiers, et ils ont fini par ne plus correspondre. Ils sont maintenant enregistrés dans un seul fichier.
