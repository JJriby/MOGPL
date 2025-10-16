import os 
import random
import pandas as pd
import matplotlib.pyplot as plt
from Minmax_regret import *
from Maxmin import *

# Fonction pour générer une instance aléatoire
def generer_instance(nombre_scenarios, nombre_projets):
    couts = [random.randint(1, 100) for _ in range(nombre_projets)]  # Coûts des projets
    utilites = [[random.randint(1, 100) for _ in range(nombre_projets)] for _ in range(nombre_scenarios)]  # Utilités par scénario
    budget = int(0.5 * sum(couts))  # Budget = 50% du coût total
    return couts, utilites, budget

# Étudier les temps de résolution pour MaxMin et MinMax Regret
resultats = []

for nombre_scenarios in [5, 10, 15]:  # Nombre de scénarios
    for nombre_projets in [10, 15, 20]:  # Nombre de projets
        temps_maxmin = []
        temps_minmax_regret = []

        for _ in range(10):  # Générer 10 instances par couple (n, p)
            couts, utilites, budget = generer_instance(nombre_scenarios, nombre_projets)
            temps_maxmin.append(maxmin(couts, utilites, budget, nombre_scenarios, nombre_projets))
            temps_minmax_regret.append(minmax_regret(couts, utilites, budget, nombre_scenarios, nombre_projets))

        resultats.append({
            "nb scénarios": nombre_scenarios,
            "nb projets": nombre_projets,
            "Temps maxmin (moy)": sum(temps_maxmin) / 10,
            "Temps minmax regret (moy)": sum(temps_minmax_regret) / 10
        })        
# Convertir les résultats en DataFrame
resultats_df = pd.DataFrame(resultats)
print(resultats_df)

chemin_sauvegarde = os.getcwd()

def plot_comparison_graphs(resultats_df, chemin_sauvegarde=None):

    # Extraction des colonnes nécessaires pour les graphiques
    valeurs_projets = resultats_df["nb projets"].unique()
    valeurs_scenarios = resultats_df["nb scénarios"].unique()

    # Moyennes des temps pour MaxMin et MinMax Regret en fonction de n
    moyennes_maxmin = resultats_df.groupby("nb projets")["Temps maxmin (moy)"].mean()
    moyennes_minmax_regret = resultats_df.groupby("nb projets")["Temps minmax regret (moy)"].mean()

    # Graphique 1 : Temps en fonction de n (projets)
    plt.figure(figsize=(8, 6))
    plt.plot(valeurs_projets, moyennes_maxmin, marker='o', label='Maxmin')
    plt.plot(valeurs_projets, moyennes_minmax_regret, marker='o', label='Minmax regret')
    plt.xlabel("Nombre de projets (n)")
    plt.ylabel("Temps moyen (s)")
    plt.title("Évolution du temps moyen en fonction de n (projets)")
    plt.legend()
    plt.grid()
    if chemin_sauvegarde:
        plt.savefig(f"{chemin_sauvegarde}/temps_moyen_projets.png")
    plt.show()

    # Moyennes des temps pour MaxMin et MinMax Regret en fonction de p
    moyennes_maxmin = resultats_df.groupby("nb scénarios")["Temps maxmin (moy)"].mean()
    moyennes_minmax_regret = resultats_df.groupby("nb scénarios")["Temps minmax regret (moy)"].mean()

    # Graphique 2 : Temps en fonction de p (scénarios)
    plt.figure(figsize=(8, 6))
    plt.plot(valeurs_scenarios, moyennes_maxmin, marker='o', label='Maxmin')
    plt.plot(valeurs_scenarios, moyennes_minmax_regret, marker='o', label='Minmax regret')
    plt.xlabel("Nombre de scénarios (p)")
    plt.ylabel("Temps moyen (s)")
    plt.title("Évolution du temps moyen en fonction de p (scénarios)")
    plt.legend()
    plt.grid()
    if chemin_sauvegarde:
        plt.savefig(f"{chemin_sauvegarde}/temps_moyen_scenarios.png")
    plt.show()

    # Ajout d'une colonne pour le produit n * p
    resultats_df["n * p"] = resultats_df["nb projets"] * resultats_df["nb scénarios"]
    moyennes_maxmin = resultats_df.groupby("n * p")["Temps maxmin (moy)"].mean()
    moyennes_minmax_regret = resultats_df.groupby("n * p")["Temps minmax regret (moy)"].mean()

    # Graphique 3 : Temps en fonction de n * p
    plt.figure(figsize=(8, 6))
    plt.plot(moyennes_maxmin.index, moyennes_maxmin, marker='o', label='Maxmin')
    plt.plot(moyennes_minmax_regret.index, moyennes_minmax_regret, marker='o', label='Minmax regret')
    plt.xlabel("Produit n * p")
    plt.ylabel("Temps moyen (s)")
    plt.title("Évolution du temps moyen en fonction de n * p")
    plt.legend()
    plt.grid()
    if chemin_sauvegarde:
        plt.savefig(f"{chemin_sauvegarde}/temps_moyen_produit.png")
    plt.show()

#plot_comparison_graphs(resultats_df, chemin_sauvegarde)
plot_comparison_graphs(resultats_df)