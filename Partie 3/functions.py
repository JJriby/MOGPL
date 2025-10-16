import networkx as nx
import matplotlib.pyplot as plt
from gurobipy import *
import time

def maxmin_path(sommets, arcs, couts, scenarios, source, cible):
    """
    Résout le problème maxmin pour trouver un chemin robuste dans un graphe.
    """

    debut_temps = time.time()
    modele = Model("maxmin_path")
    modele.Params.OutputFlag = 0  # Désactiver la sortie du solveur

    # Variables
    x = modele.addVars(arcs, vtype=GRB.BINARY, name="x")  # Variables pour les arcs
    g = modele.addVar(vtype=GRB.CONTINUOUS, name="zg")  # Variable auxiliaire pour maxmin

    # Fonction objectif : Maximiser g (la pire évaluation)
    modele.setObjective(g, GRB.MAXIMIZE)

    # Contraintes de conservation du flot
    for k in sommets:
        if k == source:
            modele.addConstr(sum(x[source, j] for j in sommets if (source, j) in arcs) -
                             sum(x[i, source] for i in sommets if (i, source) in arcs) == 1)
        elif k == cible:
            modele.addConstr(sum(x[i, cible] for i in sommets if (i, cible) in arcs) -
                             sum(x[cible, j] for j in sommets if (cible, j) in arcs) == 1)
        else:
            modele.addConstr(sum(x[k, j] for j in sommets if (k, j) in arcs) -
                             sum(x[i, k] for i in sommets if (i, k) in arcs) == 0)

    # Contraintes : g doit être inférieur ou égal à l'évaluation dans chaque scénario
    for s in range(scenarios):
        modele.addConstr(g <= -sum(couts[s][(u, v)] * x[u, v] for (u, v) in arcs))

    # Résolution
    modele.optimize()
    fin_temps = time.time()

    # Récupération du chemin
    if modele.status == GRB.OPTIMAL:
        chemin = [(u, v) for (u, v) in arcs if x[u, v].X > 0.5]
        return chemin, modele.objVal, fin_temps - debut_temps
    else:
        return None, None, fin_temps - debut_temps
    

def minmax_regret_path(sommets, arcs, couts, scenarios, source, cible):
    """
    Résout le problème minmax_regret pour trouver un chemin robuste dans un graphe.
    """

    debut_temps = time.time()
    z_etoiles = calculate_z_star(sommets, arcs, couts, source, cible)

    # Étape 2 : Résolution du problème Minmax Regret
    modele = Model("Minmax_Regret_Path")
    modele.setParam('OutputFlag', 0)  # Désactiver les logs

    # Variables pour les arcs
    x = modele.addVars(arcs, vtype=GRB.BINARY, name="x")

    # Variables auxiliaires
    g = modele.addVar(vtype=GRB.CONTINUOUS, name="g")  # Regret maximal
    r = modele.addVars(scenarios, vtype=GRB.CONTINUOUS, name="r")  # Regrets pour chaque scénario

    # Fonction objectif : Minimiser g
    modele.setObjective(g, GRB.MINIMIZE)

    # Contraintes de conservation du flot
    for k in sommets:
        if k == source:
            modele.addConstr(sum(x[source, j] for j in sommets if (source, j) in arcs) -
                             sum(x[i, source] for i in sommets if (i, source) in arcs) == 1)
        elif k == cible:
            modele.addConstr(sum(x[i, cible] for i in sommets if (i, cible) in arcs) -
                             sum(x[cible, j] for j in sommets if (cible, j) in arcs) == 1)
        else:
            modele.addConstr(sum(x[k, j] for j in sommets if (k, j) in arcs) -
                             sum(x[i, k] for i in sommets if (i, k) in arcs) == 0)

    # Contraintes pour les regrets
    for s in range(scenarios):
        modele.addConstr(r[s] >= sum(couts[s][(u, v)] * x[u, v] for (u, v) in arcs) - z_etoiles[s], name=f"regret_{s}")
        modele.addConstr(g >= r[s], name=f"max_regret_{s}")

    # Résolution
    modele.optimize()
    fin_temps = time.time()

    # Extraction des résultats
    if modele.status == GRB.OPTIMAL:
        chemin = [(u, v) for (u, v) in arcs if x[u, v].X > 0.5]
        cout_total = modele.objVal
        return chemin, cout_total, fin_temps - debut_temps
    else:
        return None, None, fin_temps - debut_temps


def maxOWA_path(sommets, arcs, couts, scenarios, source, cible, poids):
    """
    Résout le problème maxOWA pour trouver un chemin robuste dans un graphe.
    """

    debut_temps = time.time()
    modele = Model("maxOWA_path")
    modele.Params.OutputFlag = 0  # Désactiver la sortie du solveur

    # Calcul des poids w'
    w_prime = [poids[i] - poids[i + 1] if i < scenarios - 1 else poids[i] for i in range(scenarios)]

    # Variables
    x = modele.addVars(arcs, vtype=GRB.BINARY, name="x")
    r = modele.addVars(scenarios, vtype=GRB.CONTINUOUS, name="r")
    b = modele.addVars(scenarios, scenarios, vtype=GRB.CONTINUOUS, lb=0, name="b")

    # Fonction objectif
    modele.setObjective(
        sum(w_prime[k] * ((k + 1) * r[k] - sum(b[i, k] for i in range(scenarios))) for k in range(scenarios)),
        GRB.MAXIMIZE,
    )

    # Contraintes de conservation du flot
    for k in sommets:
        if k == source:
            modele.addConstr(sum(x[source, j] for j in sommets if (source, j) in arcs) -
                             sum(x[i, source] for i in sommets if (i, source) in arcs) == 1)
        elif k == cible:
            modele.addConstr(sum(x[i, cible] for i in sommets if (i, cible) in arcs) -
                             sum(x[cible, j] for j in sommets if (cible, j) in arcs) == 1)
        else:
            modele.addConstr(sum(x[k, j] for j in sommets if (k, j) in arcs) -
                             sum(x[i, k] for i in sommets if (i, k) in arcs) == 0)

    # Contraintes pour les variables de regret
    for i in range(scenarios):
        for k in range(scenarios):
            modele.addConstr(r[k] - b[i, k] <= sum(couts[i][(u, v)] * x[u, v] for (u, v) in arcs))

    # Résolution
    modele.optimize()
    fin_temps = time.time()

    # Récupération du chemin
    if modele.status == GRB.OPTIMAL:
        chemin = [(u, v) for (u, v) in arcs if x[u, v].X > 0.5]
        return chemin, modele.objVal, fin_temps - debut_temps
    else:
        return None, None, fin_temps - debut_temps
    
def minOWA_regret_path(sommets, arcs, couts, scenarios, source, cible, poids):
    """
    Résout le problème minOWA des regrets pour trouver un chemin robuste dans un graphe.
    """
    debut_temps = time.time()

    # Calcul des z_star pour chaque scénario
    z_etoiles = calculate_z_star(sommets, arcs, couts, source, cible)

    # Calcul des poids w'
    w_prime = [poids[i] - poids[i + 1] if i < scenarios - 1 else poids[i] for i in range(scenarios)]

    # Création du modèle
    modele = Model("minOWA_Regret_path")
    modele.Params.OutputFlag = 0  # Désactiver les logs

    # Variables
    x = modele.addVars(arcs, vtype=GRB.BINARY, name="x")  # Variables pour les arcs
    r = modele.addVars(scenarios, vtype=GRB.CONTINUOUS, lb=0, name="r_k")  # Regrets
    b = modele.addVars(scenarios, scenarios, vtype=GRB.CONTINUOUS, lb=0, name="b")  # Variables auxiliaires b_sk

    # Fonction objectif : Minimiser l'OWA des regrets
    modele.setObjective(
        quicksum(w_prime[k] * ((k + 1) * r[k] + quicksum(b[s, k] for s in range(scenarios))) for k in range(scenarios)),
        GRB.MINIMIZE
    )

    # Contraintes de conservation du flot
    for noeud in sommets:
        if noeud == source:
            modele.addConstr(
                sum(x[source, j] for j in sommets if (source, j) in arcs) -
                sum(x[i, source] for i in sommets if (i, source) in arcs) == 1)
        elif noeud == cible:
            modele.addConstr(
                sum(x[i, cible] for i in sommets if (i, cible) in arcs) -
                sum(x[cible, j] for j in sommets if (cible, j) in arcs) == 1)
        else:
            modele.addConstr(
                sum(x[noeud, j] for j in sommets if (noeud, j) in arcs) -
                sum(x[i, noeud] for i in sommets if (i, noeud) in arcs) == 0)

    # Définition des regrets
    regrets = [sum(couts[s][(u, v)] * x[u, v] for (u, v) in arcs) - z_etoiles[s] for s in range(scenarios)]

    # Contraintes de regrets (triés en ordre décroissant)
    for s in range(scenarios):
        for k in range(scenarios):
            modele.addConstr(r[k] + b[s, k] >= regrets[s], name=f"contrainte_regret_{s}_{k}")

    # Pour gérer le cas où les scénarios sont ordonnés
    if scenarios <= 3:
        for k in range(scenarios - 1):
            modele.addConstr(regrets[k] >= regrets[k + 1], name=f"ordre_trie_{k}")

    # Résolution
    modele.optimize()
    fin_temps = time.time()

    # Extraction des résultats
    if modele.status == GRB.OPTIMAL:
        chemin = [(u, v) for (u, v) in arcs if x[u, v].X > 0.5]
        return chemin, modele.objVal, fin_temps - debut_temps
    else:
        return None, None, fin_temps - debut_temps


def calculate_z_star(sommets, arcs, couts, source, cible):
    z_etoiles = []
    for s, scenario_couts in enumerate(couts):
        try:
            chemin, cout = shortest_path(sommets, arcs, scenario_couts, source, cible)
            if cout is not None:
                z_etoiles.append(cout)
            else:
                z_etoiles.append(float('inf'))  # Aucun chemin trouvé pour ce scénario
        except Exception as e:
            print(f"Erreur lors du calcul de z_etoile pour le scénario {s}: {e}")
            z_etoiles.append(float('inf'))
    return z_etoiles


def shortest_path(sommets, arcs, couts, source, cible):
    modele = Model("ShortestPath")
    modele.Params.OutputFlag = 0  # Désactiver les logs de Gurobi

    # Variables x_ij pour chaque arc (i, j)
    x = modele.addVars(arcs, vtype=GRB.BINARY, name="x")

    # Fonction objectif : Minimiser le coût total
    modele.setObjective(sum(couts[i, j] * x[i, j] for i, j in arcs), GRB.MINIMIZE)

    # Contraintes de conservation du flot
    for k in sommets:
        if k == source:
            modele.addConstr(sum(x[source, j] for j in sommets if (source, j) in arcs) -
                             sum(x[i, source] for i in sommets if (i, source) in arcs) == 1)
        elif k == cible:
            modele.addConstr(sum(x[i, cible] for i in sommets if (i, cible) in arcs) -
                             sum(x[cible, j] for j in sommets if (cible, j) in arcs) == 1)
        else:
            modele.addConstr(sum(x[k, j] for j in sommets if (k, j) in arcs) -
                             sum(x[i, k] for i in sommets if (i, k) in arcs) == 0)

    # Résolution
    modele.optimize()

    # Récupération des résultats
    if modele.status == GRB.OPTIMAL:
        chemin = [(i, j) for i, j in arcs if x[i, j].X > 0.5]
        cout_total = modele.objVal
        return chemin, cout_total
    else:
        return None, None


def draw_graph_with_path(sommets, arcs, couts, chemin, titre):
    G = nx.DiGraph()  # Création d'un graphe orienté

    # Ajouter les sommets et les arcs avec leurs coûts
    for i, j in arcs:
        G.add_edge(i, j, weight=couts[i, j])

    # Définir les couleurs des arêtes pour distinguer le chemin optimal
    couleurs_arcs = ['red' if (i, j) in chemin else 'black' for i, j in G.edges()]

    # Positions des sommets pour un dessin propre
    pos = nx.spring_layout(G, seed=42)  # Layout pour la disposition des sommets

    # Ajouter le titre
    plt.title(titre)

    # Dessiner les nœuds et les arêtes
    nx.draw(G, pos, with_labels=True, node_color='lightblue', edge_color=couleurs_arcs, node_size=500, font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels={(i, j): couts[i, j] for i, j in G.edges()}, font_size=8)

    # Afficher le graphe
    plt.show()