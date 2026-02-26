import numpy as np
import random


# Fonction pour générer une matrice d'adjacence représentant un graphe orienté pondéré
def graphe(n, a, b):
    matrice = np.full((n, n), np.inf)  # Initialise une matrice n x n remplie de valeurs infinies (pas d'arêtes)

    nbValues = int(round(n * n * 0.5))  # Nombre d'arêtes à insérer aléatoirement (ici 50% de la matrice)

    while nbValues != 0:
        i = random.randint(0, n - 1)  # Choisit un sommet source aléatoire
        j = random.randint(0, n - 1)  # Choisit un sommet destination aléatoire

        if matrice[i][j] == np.inf:  # Si aucune arête n'existe encore entre i et j
            matrice[i][j] = random.randint(a, b)  # Ajoute une arête avec un poids aléatoire entre a et b
            nbValues -= 1  # Décrémente le nombre d'arêtes à insérer

    return matrice  # Retourne la matrice d'adjacence générée
