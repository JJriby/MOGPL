import networkx as nx
import matplotlib.pyplot as plt
from gurobipy import *
from functions import *

# Exemple pour le graphe de gauche
sommets_gauche = ['a', 'b', 'c', 'd', 'e', 'f']
arcs_gauche = [('a', 'b'), ('a', 'c'), ('b', 'c'), ('b', 'd'), ('b', 'e'), ('b', 'f'),
               ('c', 'e'), ('c', 'd'), ('e', 'f'), ('d', 'f')]
couts_s1_gauche = {('a', 'b'): 4, ('a', 'c'): 5, ('b', 'c'): 2, ('b', 'd'): 1, ('b', 'e'): 2,
                   ('b', 'f'): 7, ('c', 'e'): 2, ('c', 'd'): 5, ('e', 'f'): 5, ('d', 'f'): 3}
couts_s2_gauche = {('a', 'b'): 3, ('a', 'c'): 1, ('b', 'c'): 1, ('b', 'd'): 4, ('b', 'e'): 2,
                   ('b', 'f'): 5, ('c', 'e'): 7, ('c', 'd'): 1, ('e', 'f'): 2, ('d', 'f'): 2}

# Exemple pour le graphe de droite
sommets_droite = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
arcs_droite = [('a', 'b'), ('a', 'c'), ('a', 'd'), ('b', 'd'), ('b', 'c'), ('b', 'e'),
               ('d', 'f'), ('d', 'c'), ('c', 'e'), ('c', 'f'), ('e', 'g'), ('f', 'g')]
couts_s1_droite = {('a', 'b'): 5, ('a', 'c'): 10, ('a', 'd'): 2, ('b', 'd'): 1, ('b', 'c'): 4, ('b', 'e'): 4,
                   ('d', 'f'): 3, ('d', 'c'): 1, ('c', 'e'): 3, ('c', 'f'): 1, ('e', 'g'): 1, ('f', 'g'): 1}
couts_s2_droite = {('a', 'b'): 3, ('a', 'c'): 4, ('a', 'd'): 6, ('b', 'd'): 3, ('b', 'c'): 2, ('b', 'e'): 6,
                   ('d', 'f'): 5, ('d', 'c'): 4, ('c', 'e'): 1, ('c', 'f'): 2, ('e', 'g'): 1, ('f', 'g'): 1}

# Résolution pour le graphe de gauche
chemin_s1_gauche, cout_s1_gauche = shortest_path(sommets_gauche, arcs_gauche, couts_s1_gauche, 'a', 'f')
chemin_s2_gauche, cout_s2_gauche = shortest_path(sommets_gauche, arcs_gauche, couts_s2_gauche, 'a', 'f')

# Résolution pour le graphe de droite
chemin_s1_droite, cout_s1_droite = shortest_path(sommets_droite, arcs_droite, couts_s1_droite, 'a', 'g')
chemin_s2_droite, cout_s2_droite = shortest_path(sommets_droite, arcs_droite, couts_s2_droite, 'a', 'g')

# Afficher les résultats pour les deux graphes
print("Graphe de gauche :")
print(f"Scénario s1 : Chemin {chemin_s1_gauche}, Coût total {cout_s1_gauche}")
print(f"Scénario s2 : Chemin {chemin_s2_gauche}, Coût total {cout_s2_gauche}")

print("\nGraphe de droite :")
print(f"Scénario s1 : Chemin {chemin_s1_droite}, Coût total {cout_s1_droite}")
print(f"Scénario s2 : Chemin {chemin_s2_droite}, Coût total {cout_s2_droite}")

# Dessin du graphe de gauche
draw_graph_with_path(sommets_gauche, arcs_gauche, couts_s1_gauche, chemin_s1_gauche, "Graphe de gauche - Scénario s1")
draw_graph_with_path(sommets_gauche, arcs_gauche, couts_s2_gauche, chemin_s2_gauche, "Graphe de gauche - Scénario s2")

# Dessin du graphe de droite
draw_graph_with_path(sommets_droite, arcs_droite, couts_s1_droite, chemin_s1_droite, "Graphe de droite - Scénario s1")
draw_graph_with_path(sommets_droite, arcs_droite, couts_s2_droite, chemin_s2_droite, "Graphe de droite - Scénario s2")