import graphviz
import math

# Fonction pour convertir un indice numérique en une étiquette alphabétique (ex : 0 → A, 1 → B, ..., 26 → AA)
def index_to_label(index):
    label = ""
    while index >= 0:
        label = chr(ord('A') + (index % 26)) + label
        index = index // 26 - 1
    return label

# Génération d’un graphe à partir d’une matrice d’adjacence, avec mise en évidence d’un chemin choisi
def plot_graphe_avec_highlight(matrix, highlight_edges=None, filename='beautiful_graph'):
    dot = graphviz.Digraph(comment='Beautiful Directed Graph', engine='neato')  # Création du graphe avec le moteur "neato"

    # Paramètres de mise en page pour obtenir un graphe carré, compact et esthétique
    dot.attr(size='5,5')         # Définir une taille de canevas carrée
    dot.attr(ratio='1')          # Conserver le ratio 1:1
    dot.attr(splines='true')     # Autoriser les courbes pour les arêtes
    dot.attr(overlap='false')    # Empêcher le chevauchement des nœuds
    dot.attr(nodesep='0.4')      # Espacement entre les nœuds
    dot.attr(sep='+10')          # Séparation supplémentaire pour la lisibilité
    dot.attr(fontsize='12')      # Taille de police lisible
    dot.attr(pad='0.3')          # Marge autour du graphe

    num_nodes = len(matrix)
    letters = [chr(65 + i) for i in range(num_nodes)]  # Création des noms des nœuds : A, B, C...

    # Ajout des nœuds avec un style circulaire et une couleur de fond
    for node in letters:
        dot.node(node, shape='circle', style='filled', fillcolor='lightblue', fontname='Helvetica')

    # Ajout des arêtes avec éventuellement une mise en surbrillance
    for i in range(num_nodes):
        for j in range(num_nodes):
            weight = matrix[i][j]
            if weight != 0 and not math.isinf(weight):  # On ignore les poids nuls ou infinis
                style = {'label': str(weight)}  # Affichage du poids sur l’arête
                if highlight_edges and (i, j) in highlight_edges:
                    # Si l’arête fait partie du chemin surligné, on change sa couleur et son épaisseur
                    style.update({'color': 'red', 'penwidth': '2'})
                dot.edge(letters[i], letters[j], **style)

    # Génération et affichage du graphe au format PNG
    dot.render(filename, format='png', view=True)
