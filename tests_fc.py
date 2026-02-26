import numpy as np

# Fonction de parcours en profondeur (DFS) sur un graphe représenté par une matrice d'adjacence
def dfs(m, start):
    n = len(m)                       # Nombre de nœuds dans le graphe
    visited = [False] * n           # Liste pour marquer les nœuds déjà visités
    result = []                     # Liste pour stocker l'ordre de visite des nœuds

    # Fonction récursive interne pour le parcours DFS
    def recursion(curr_node):
        visited[curr_node] = True   # Marquer le nœud courant comme visité
        result.append(curr_node)    # Ajouter le nœud courant au résultat
        for i in range(n):
            # Si l'arête existe et le nœud n'a pas encore été visité, continuer la récursion
            if m[curr_node][i] != np.inf and not visited[i]:
                recursion(i)

    recursion(start)                # Démarrer la récursion à partir du nœud de départ
    return result                   # Retourner la liste des nœuds visités

# Fonction pour vérifier si le graphe est fortement connexe
def fc(m):
    list1 = dfs(m, 0)                      # Parcours en profondeur sur le graphe original
    list2 = dfs(np.transpose(m), 0)       # Parcours en profondeur sur le graphe transposé
    result = np.intersect1d(list1, list2) # Intersection des deux listes de nœuds atteints
    return len(result) == len(m)          # Le graphe est fortement connexe si tous les nœuds sont atteints dans les deux sens
