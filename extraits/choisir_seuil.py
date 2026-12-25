import numpy as np

OBJECTIF = 0.95      # part des cancers que l'on veut détecter


def poids_par_cas(cas):
    """Un cas très photographié ne doit pas compter plus qu'un autre."""
    _, inv, n = np.unique(cas, return_inverse=True, return_counts=True)
    return 1 / n[inv]


def choisir_seuil(score, malin, poids):
    """Plus haut seuil qui détecte OBJECTIF des cancers (chaque cas pèse `poids`)."""
    s, w = score[malin == 1], poids[malin == 1]
    ordre = np.argsort(-s)
    cumul = np.cumsum(w[ordre]) / w.sum()
    return float(s[ordre][np.argmax(cumul >= OBJECTIF - 1e-9)])
