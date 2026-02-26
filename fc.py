# -*- coding: utf-8 -*-
"""
Created on Mon Apr 28 14:43:54 2025

@author: mcou8
"""

from math import *
import numpy as np
import matplotlib.pyplot as plt
import time
import random
from ..Génération.graphe import *
from ..Génération.graphe2 import *
from ..Bellman_Ford import *
from ..Dijkstra import *


# Algorithme de temps avec p fixe
def TempsDij(n):
    # Création de la matrice aléatoire
    M = graphe(n, 1, 100)
    print(n)
    # Départ du timer
    start = time.perf_counter()
    # Execution de l'algorithme
    Dijkstra(M, 0)
    # Fin du timer
    stop = time.perf_counter()
    # Affichage de la Matrice
    # print("matrice générée pour Dijkstra :")
    # print(M)
    # Renvoi la diiférence entre l'arrivée et le départ, cad la durée
    return stop - start


def TempsBF(n):
    # Création de la matrice aléatoire
    M = graphe(n, 1, 100)
    print(n)
    # Départ du timer
    start = time.perf_counter()
    # Execution de l'algorithme
    Bellman_Ford_largeur(M, 0)
    # Fin du timer
    stop = time.perf_counter()
    # print(M)
    # Renvoi la différence entre le départ et l'arrivée, cad la durée
    return stop - start


# Algorithmes de temps avec p diminuant
def TempsDij2(n):
    # Création de la matrice aléatoire
    M = graphe2(n, 4 / n, 1, 100)
    # Départ du timer
    start = time.perf_counter()
    # Execution de l'algorithme
    Dijkstra(M, 0)
    # Fin du timer
    stop = time.perf_counter()
    # Renvoi la diiférence entre l'arrivée et le départ, cad la durée
    return stop - start


def TempsBF2(n):
    # Création de la matrice aléatoire
    M = graphe2(n, 4 / n, 1, 100)
    # Départ du timer
    start = time.perf_counter()
    # Execution de l'algorithme
    Bellman_Ford_largeur(M, 0)
    # Fin du timer
    stop = time.perf_counter()
    # Renvoi la diiférence entre le départ et l'arrivée, cad la durée
    return stop - start


# Comparaison des temps pour un graphe de taille 5
print("Temps pour Dijkstra :", TempsDij(5))
print("Temps pour Bellman Ford", TempsBF(5))

# Définition des x et des y pour tracer les courbes
x = np.array(range(2, 200, 10))
y1 = [TempsDij(a) for a in x]
y2 = [TempsBF(a) for a in x]
# Affichage des courbes dans un seul graphe, avec p de flèches fixes
plt.plot(x, y1, label="Dijkstra")
plt.plot(x, y2, label="Bellman-Ford")
plt.legend()
plt.show()
# Affichafge des courbes dans le repère logarithmique
plt.loglog(x, y1, label="Dijkstra")
plt.loglog(x, y2, label="Bellman-Ford")
plt.legend()
plt.show()
# Test avec les 2 p
xtest = np.array(range(10, 100, 10))
y1fixe = [TempsDij(a) for a in xtest]
y2fixe = [TempsBF(a) for a in xtest]
y1dim = [TempsDij2(a) for a in xtest]
y2dim = [TempsBF2(a) for a in xtest]
plt.plot(xtest, y1fixe, label="Dijkstra avec p fixe")
plt.plot(xtest, y2fixe, label="Bellman-Ford avec p fixe")
plt.legend()
plt.show()
plt.plot(xtest, y1dim, label="Dijkstra avec p diminuant")
plt.plot(xtest, y2dim, label="Bellman-Ford avec p diminuant")
plt.legend()
plt.show()
