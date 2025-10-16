import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
from functions import *
import random
import os

def generate_random_graph(nombre_noeuds, densite_arcs=0.5):
    """
    Génère un graphe orienté aléatoire avec une taille et une densité d'arcs spécifiées.
    """
    graphe = nx.DiGraph()  # Crée un graphe orienté
    graphe.add_nodes_from(range(nombre_noeuds))  # Ajouter des noeuds de 0 à nombre_noeuds-1

    # Calculer le nombre d'arcs souhaités en fonction de la densité
    nombre_arcs = int(densite_arcs * nombre_noeuds * (nombre_noeuds - 1))  # Graphe complet orienté = n*(n-1)
    
    # Ajouter des arcs aléatoires jusqu'à atteindre nombre_arcs
    while len(graphe.edges) < nombre_arcs:
        u, v = random.sample(range(nombre_noeuds), 2)  # Tirer deux noeuds aléatoires
        if not graphe.has_edge(u, v):  # Éviter les doublons
            graphe.add_edge(u, v)  # Ajouter l'arc (u, v)
    
    return graphe

# Fonction pour générer des coûts aléatoires pour les arcs
def generate_scenario_costs(graphe, scenarios, plage_couts=(1, 100)):
    arcs = list(graphe.edges)
    couts = []
    for _ in range(scenarios):
        scenario_cout = {arc: random.randint(*plage_couts) for arc in arcs}
        couts.append(scenario_cout)
    return arcs, couts

# Étude des temps de résolution pour différentes configurations
resultats = []

# Paramètres des tests
nombre_scenarios = [2, 5, 10]  # Nombre de scénarios
nombre_noeuds = [10, 15, 20]  # Nombre de noeuds

for scenarios in nombre_scenarios:
    
    poids = list(range(scenarios, 0, -1))  # Poids pour OWA
    for noeuds in nombre_noeuds:
        temps = {"maxmin": [], "minmax_regret": [], "maxowa": [], "minowa_regret": []}

        for _ in range(10):
            # Générer un graphe aléatoire
            graphe = generate_random_graph(noeuds, densite_arcs=0.4)
            sommets = list(graphe.nodes)
            arcs, couts = generate_scenario_costs(graphe, scenarios)
            source, cible = 0, noeuds - 1  # Sommets de départ et d'arrivée

            # Tester chaque méthode
            chemin, _, temps_execution = maxmin_path(sommets, arcs, couts, scenarios, source, cible)
            temps["maxmin"].append(temps_execution)

            chemin, _, temps_execution = minmax_regret_path(sommets, arcs, couts, scenarios, source, cible)
            temps["minmax_regret"].append(temps_execution)

            chemin, _, temps_execution = maxOWA_path(sommets, arcs, couts, scenarios, source, cible, poids)
            temps["maxowa"].append(temps_execution)

            chemin, _, temps_execution = minOWA_regret_path(sommets, arcs, couts, scenarios, source, cible, poids)
            temps["minowa_regret"].append(temps_execution)

        # Calcul des temps moyens
        resultats.append({
            "n (scénarios)": scenarios,
            "p (noeuds)": noeuds,
            "Temps maxmin (moy)": sum(temps["maxmin"]) / 10,
            "Temps minmax_regret (moy)": sum(temps["minmax_regret"]) / 10,
            "Temps maxowa (moy)": sum(temps["maxowa"]) / 10,
            "Temps minowa_regret (moy)": sum(temps["minowa_regret"]) / 10
        })

# Résultats sous forme de DataFrame
resultats_df = pd.DataFrame(resultats)
print(resultats_df)
resultats_df["n*p"] = resultats_df["n (scénarios)"] * resultats_df["p (noeuds)"]

chemin_sauvegarde = os.getcwd()

# Fonction pour tracer les graphiques
def plot_comparison_graphs(resultats_df, chemin_sauvegarde=None):

    # Graphique 1 : Temps moyen en fonction de n (scénarios)
    plt.figure(figsize=(12, 6))
    for methode in ["Temps maxmin (moy)", "Temps minmax_regret (moy)", "Temps maxowa (moy)", "Temps minowa_regret (moy)"]:
        plt.plot(resultats_df["n (scénarios)"].unique(), 
                 resultats_df.groupby("n (scénarios)")[methode].mean(), 
                 label=methode)
        plt.title("Évolution du temps moyen en fonction du nombre de scénarios")
        plt.xlabel("Nombre de scénarios (n)")
        plt.ylabel("Temps moyen (s)")
        plt.legend()
        plt.grid(True)
    if chemin_sauvegarde:
        plt.savefig(f"{chemin_sauvegarde}/temps_moyen_par_n.png")
    plt.show()

    # Graphique 2 : Temps moyen en fonction de p (noeuds)
    plt.figure(figsize=(12, 6))
    for methode in ["Temps maxmin (moy)", "Temps minmax_regret (moy)", "Temps maxowa (moy)", "Temps minowa_regret (moy)"]:
        plt.plot(resultats_df["p (noeuds)"].unique(), 
                 resultats_df.groupby("p (noeuds)")[methode].mean(), 
                 label=methode)
        plt.title("Évolution du temps moyen en fonction du nombre de noeuds")
        plt.xlabel("Nombre de noeuds (p)")
        plt.ylabel("Temps moyen (s)")
        plt.legend()
        plt.grid(True)
    if chemin_sauvegarde:
        plt.savefig(f"{chemin_sauvegarde}/temps_moyen_par_p.png")
    plt.show()

    # Graphique 3 : Temps moyen en fonction de n*p (complexité combinée)
    plt.figure(figsize=(12, 6))
    for methode in ["Temps maxmin (moy)", "Temps minmax_regret (moy)", "Temps maxowa (moy)", "Temps minowa_regret (moy)"]:
        plt.plot(resultats_df["n*p"].unique(), 
                 resultats_df.groupby("n*p")[methode].mean(), 
                 label=methode)
        plt.title("Évolution du temps moyen en fonction de n*p (complexité combinée)")
        plt.xlabel("n * p (complexité combinée)")
        plt.ylabel("Temps moyen (s)")
        plt.legend()
        plt.grid(True)
    if chemin_sauvegarde:
        plt.savefig(f"{chemin_sauvegarde}/temps_moyen_par_n_p.png")
    plt.show()

#plot_comparison_graphs(resultats_df, chemin_sauvegarde)
plot_comparison_graphs(resultats_df)