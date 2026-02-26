import random

def aléatoire(n):
    """Parcours arbitraire basé sur l'aléatoire."""
    unvisited = [x for x in range(n)] # Liste une liste de tout les sommets
    result = [] # Liste qui contiendra les résultats
    while unvisited: # Tant que la liste n'est pas vide
        # Génère un nombre entre 0 et la longueur de la liste des sommets non en
        random_element = random.choice(unvisited)
        unvisited.remove(random_element)
        result.append(random_element)
    return result