import numpy as np


def decider(risque, zone):
    """-1 = bénin, 0 = à vérifier, 1 = malin"""
    bas, haut = zone
    return np.where(risque < bas, -1, np.where(risque >= haut, 1, 0))
