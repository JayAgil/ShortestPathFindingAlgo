from ..Génération.graphe import *
from ..Génération.graphe2 import *
from ..Connexité.fc import *


# Fonction pour tester la connexité forte d'un graphe aléatoire de taille n
# La densité est maximale, c'est-à-dire toutes les arêtes possibles sont générées
def test_stat_fc(n):
    num_tests = 200  # Nombre de tests à effectuer
    scc = 0

    for i in range(num_tests):
        graph = graphe(n, 1, 10)
        if fc(graph):  # Vérifie si le graphe est fortement connexe
            scc += 1  # Incrémente le compteur si c'est le cas

    return (scc / num_tests) * 100  # Retourne le pourcentage de graphes connexes


# Fonction similaire, mais on contrôle la probabilité d'existence d'une arête (modèle probabiliste)
def test_stat_fc2(n, p):
    num_tests = 200  # Nombre de tests à effectuer
    scc = 0  # Compteur de graphes fortement connexes

    for i in range(num_tests):
        graph = graphe2(n, p, 1, 10)
        if fc(graph):  # Vérifie si le graphe est fortement connexe
            scc += 1  # Incrémente le compteur si c'est le cas

    return (scc / num_tests) * 100  # Retourne le pourcentage de graphes connexes
