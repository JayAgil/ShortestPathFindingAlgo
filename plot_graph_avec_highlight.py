import graphviz
import math


# Fonction pour convertir un indice numérique en étiquette alphabétique (ex : 0 -> A, 1 -> B, ..., 26 -> AA)
def index_to_label(index):
    label = ""
    while index >= 0:
        label = chr(ord('A') + (index % 26)) + label
        index = index // 26 - 1
    return label


# Génération d'un graphe orienté pondéré à partir d'une matrice d'adjacence
def plot_graphe(matrix):
    dot = graphviz.Digraph(comment='Directed Weighted Graph')  # Création du graphe orienté
    num_nodes = len(matrix)  # Nombre de sommets dans la matrice

    # Ajout des sommets au graphe
    for i in range(num_nodes):
        label = index_to_label(i)
        dot.node(label)

    # Ajout des arêtes pondérées
    for i in range(num_nodes):
        for j in range(num_nodes):
            weight = matrix[i][j]
            if weight != 0 and weight != float('inf'):  # On ignore les zéros et les poids infinis
                dot.edge(index_to_label(i), index_to_label(j), label=str(weight))

    # Génération du fichier image et ouverture automatique
    dot.render('directed_weighted_graph', format='png', view=True)


# Génération d’un graphe avec mise en valeur de certaines arêtes (ex: un chemin particulier)
def plot_graphe_avec_highlight(matrix, highlight_edges=None, filename='beautiful_graph'):
    dot = graphviz.Digraph(comment='Beautiful Directed Graph',
                           engine='neato')  # Utilisation du moteur "neato" pour un layout plus esthétique

    # Paramètres de style pour un graphe esthétique et lisible
    dot.attr(size='5,5')  # Définir la taille du canevas (forme carrée)
    dot.attr(ratio='1')  # Conserver le ratio 1:1
    dot.attr(splines='true')  # Activer les courbes pour les arêtes
    dot.attr(overlap='false')  # Éviter le chevauchement des nœuds
    dot.attr(nodesep='0.4')  # Espacement entre les nœuds
    dot.attr(sep='+10')  # Séparation supplémentaire pour plus de clarté
    dot.attr(fontsize='12')  # Taille de police lisible
    dot.attr(pad='0.3')  # Marge autour du graphe

    num_nodes = len(matrix)
    letters = [chr(65 + i) for i in range(num_nodes)]  # Noms des nœuds : A, B, C...

    # Ajout des nœuds avec un style circulaire et une couleur de fond
    for node in letters:
        dot.node(node, shape='circle', style='filled', fillcolor='lightblue', fontname='Helvetica')

    # Ajout des arêtes avec éventuellement une mise en surbrillance
    for i in range(num_nodes):
        for j in range(num_nodes):
            weight = matrix[i][j]
            if weight != 0 and not math.isinf(weight):  # On ignore les arêtes non existantes
                style = {'label': str(weight)}  # Étiquette avec le poids
                if highlight_edges and (i, j) in highlight_edges:
                    # Mise en surbrillance : arête rouge et plus épaisse
                    style.update({'color': 'red', 'penwidth': '2'})
                dot.edge(letters[i], letters[j], **style)

    # Génération du fichier image et ouverture automatique
    dot.render(filename, format='png', view=True)
