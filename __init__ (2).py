import matplotlib.pyplot as plt
import numpy as np
from ..Connexité.seuil import *  # Importation de la fonction seuil depuis un module parent

# ==== Graphe linéaire classique ====
x = np.array(range(10, 40))                # Plage de tailles de matrices testées
y = [seuil(i) for i in x]                  # Calcul du seuil pour chaque taille

# Régression linéaire (ajustement des données par une droite)
slope, intercept = np.polyfit(x, y, 1)     # Calcul de la pente et de l'ordonnée à l'origine
y_fit = slope * x + intercept              # Valeurs ajustées

# Affichage du graphique
plt.scatter(x, y, label='Points')         # Nuage de points
plt.plot(x, y_fit, color='red')           # Droite de régression
plt.title("Régression linéaire")          # Titre du graphique
plt.xlabel("La taille de matrice")        # Légende axe X
plt.ylabel("Seuil de probabilité pour avoir un matrice fortement connexe 99 pourcent de fois ou plus")  # Légende axe Y
plt.legend()
plt.grid(True)
plt.show()


# ==== Graphe en échelle logarithmique (log-log) ====
x = np.array(range(10, 40))
y = [round(seuil(i), 4) for i in x]        # Arrondir les valeurs pour éviter les erreurs de log

# Prendre uniquement les valeurs positives pour appliquer le logarithme
x_log = np.log([xi for xi, yi in zip(x, y) if yi > 0])
y_log = np.log([yi for yi in y if yi > 0])

# Régression linéaire sur les valeurs log-log
slope, intercept = np.polyfit(x_log, y_log, 1)
y_fit = slope * x_log + intercept

# Affichage de la fonction exponentielle correspondante
print(f"Le fonction c*a^n est: y = {np.exp(intercept)} * {np.exp(slope)}^n")

# Affichage du graphique log-log
plt.scatter(x_log, y_log, label='log-log Points')
plt.plot(x_log, y_fit, color='red', label=f'y = {slope:.2f}x + {intercept:.2f}')
plt.title("Régression linéaire en échelle log-log")
plt.xlabel("Log de la taille de matrice")
plt.ylabel("Log de seuil de probabilité pour avoir un matrice fortement connexe 99 pourcent de fois ou plus")
plt.legend()
plt.grid(True)
plt.show()


# ==== Graphique de la courbe réelle (sans approximation) ====
x = np.array(range(10, 40))
y = [seuil(i) for i in x]

# Tracé des points et de la courbe reliant les points
plt.scatter(x, y, label='Points')
plt.plot(x, y, color='red', label='Courbe')

plt.title("Courbe de seuil")
plt.xlabel("La taille de matrice")
plt.ylabel("Seuil de probabilité pour avoir un matrice fortement connexe 99 pourcent de fois ou plus")
plt.legend()
plt.grid(True)
plt.show()
