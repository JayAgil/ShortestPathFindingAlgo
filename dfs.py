import numpy as np
import random


# Génération d'une matrice d'adjacence aléatoire pour un graphe orienté pondéré
def graphe2(n, p, a, b):
    m = np.zeros((int(n), int(n)))  # Création d'une matrice n x n remplie de zéros (pas d'arêtes pour l’instant)

    nbOne = int(round(n * n * p))  # Nombre total d’arêtes à insérer, basé sur le pourcentage p
    Ones = []  # Liste pour enregistrer les positions déjà remplies (éviter les doublons)

    while nbOne != 0:
        i = random.randint(0, n - 1)  # Sommet source aléatoire
        j = random.randint(0, n - 1)  # Sommet destination aléatoire
        if (i, j) not in Ones:
            m[i][j] = random.randint(a, b)  # Attribue un poids aléatoire entre a et b à l’arête (i, j)
            nbOne -= 1
            Ones.append((i, j))  # Enregistre cette arête pour éviter les doublons

    # Remplace les zéros restants (pas d’arêtes) par l’infini pour indiquer l’absence de fleche
    for i in range(n):
        for j in range(n):
            if m[i][j] == 0:
                m[i][j] = np.inf

    return m  # Retourne la matrice d’adjacence générée
