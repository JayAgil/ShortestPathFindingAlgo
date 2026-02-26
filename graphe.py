from ..Connexité.tests_fc import *  # Importe les fonctions nécessaires pour tester la connexité


# Fonction pour estimer le seuil de probabilité à partir duquel un graphe de taille n
# est fortement connexe dans 99% des cas (ou plus)
def seuil(n):
    delta = 0.025  # Pas de décrément pour la probabilité
    probability = 0.5  # Probabilité initiale de présence d'arêtes
    threshold = 0  # Variable pour stocker le seuil estimé
    requirement = 99  # Pourcentage minimal de connexité (99%)

    # Boucle de recherche décroissante du seuil
    for i in range(int(probability / delta)):
        result = test_stat_fc2(n, probability)  # Teste si le graphe est fortement connexe pour une probabilité donnée
        probability -= delta  # Réduit la probabilité

        if result >= requirement:
            threshold = probability  # Mise à jour du seuil si condition respectée
        else:
            threshold = probability  # Même si c'est insuffisant, on garde la dernière valeur testée
            return threshold + delta

    return threshold + delta  # Retourne le seuil final si toutes les probabilités testées donnent un graphe connexe
