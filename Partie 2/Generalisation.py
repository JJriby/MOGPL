import os
import random
import pandas as pd
import matplotlib.pyplot as plt
from Maxowa import *
from Minowa_regret import *

def generate_instance(nb_projets, nb_scenarios):
    """
    Génère une instance aléatoire avec nb_projets et nb_scenarios.
    """
    couts = [random.randint(1, 100) for _ in range(nb_projets)]
    utilites = [[random.randint(1, 100) for _ in range(nb_projets)] for _ in range(nb_scenarios)]
    budget = int(0.5 * sum(couts))  # 50% du coût total
    poids = [nb_scenarios - i for i in range(nb_scenarios)]  # Poids pour l'OWA

    return couts, utilites, budget, poids

# Étude des temps de résolution
resultats = []
for nb_projets in [5, 10, 15]:  # Nombre de projets
    for nb_scenarios in [10, 15, 20]:  # Nombre de scénarios
        temps_maxOWA = []
        temps_minOWA = []

        for _ in range(10):  # 10 instances par couple (nb_projets, nb_scenarios)
            couts, utilites, budget, poids = generate_instance(nb_projets, nb_scenarios)
            temps_maxOWA.append(maxOWA(nb_projets, nb_scenarios, couts, utilites, budget, poids))
            temps_minOWA.append(minOWA_regret(nb_projets, nb_scenarios, couts, utilites, budget, poids))

        resultats.append({
            "nb scénarios": nb_scenarios,
            "nb projets": nb_projets,
            "Temps maxOWA (moy)": sum(temps_maxOWA) / 10,
            "Temps minOWA regret(moy)": sum(temps_minOWA) / 10
        })

# Résultats sous forme de DataFrame
resultats_df = pd.DataFrame(resultats)
print(resultats_df)

chemin_sauvegarde = os.getcwd()  # Chemin pour sauvegarder les graphes

def plot_comparison_graphs(resultats_df, chemin_sauvegarde=None):

    # Extraction des colonnes nécessaires pour les graphiques
    valeurs_nb_projets = resultats_df["nb projets"].unique()
    valeurs_nb_scenarios = resultats_df["nb scénarios"].unique()

    # Moyennes des temps pour maxOWA et minOWA regret en fonction de nb_projets
    moyennes_maxOWA_projets = resultats_df.groupby("nb projets")["Temps maxOWA (moy)"].mean()
    moyennes_minOWA_projets = resultats_df.groupby("nb projets")["Temps minOWA regret(moy)"].mean()

    # Graphique 1 : Temps en fonction de nb_projets
    plt.figure(figsize=(8, 6))
    plt.plot(valeurs_nb_projets, moyennes_maxOWA_projets, marker='o', label='MaxOWA')
    plt.plot(valeurs_nb_projets, moyennes_minOWA_projets, marker='o', label='MinOWA regret')
    plt.xlabel("Nombre de projets (nb_projets)")
    plt.ylabel("Temps moyen (s)")
    plt.title("Évolution du temps moyen en fonction de nb_projets")
    plt.legend()
    plt.grid()
    if chemin_sauvegarde:
        plt.savefig(f"{chemin_sauvegarde}/Évolution_du_temps_moyen_en_fonction_de_nb_projets.png")
    plt.show()

    # Moyennes des temps pour maxOWA et minOWA regret en fonction de nb_scenarios
    moyennes_maxOWA_scenarios = resultats_df.groupby("nb scénarios")["Temps maxOWA (moy)"].mean()
    moyennes_minOWA_scenarios = resultats_df.groupby("nb scénarios")["Temps minOWA regret(moy)"].mean()

    # Graphique 2 : Temps en fonction de nb_scenarios
    plt.figure(figsize=(8, 6))
    plt.plot(valeurs_nb_scenarios, moyennes_maxOWA_scenarios, marker='o', label='MaxOWA')
    plt.plot(valeurs_nb_scenarios, moyennes_minOWA_scenarios, marker='o', label='MinOWA regret')
    plt.xlabel("Nombre de scénarios (nb_scenarios)")
    plt.ylabel("Temps moyen (s)")
    plt.title("Évolution du temps moyen en fonction de nb_scenarios")
    plt.legend()
    plt.grid()
    if chemin_sauvegarde:
        plt.savefig(f"{chemin_sauvegarde}/Évolution_du_temps_moyen_en_fonction_de_nb_scenarios.png")
    plt.show()

    # Ajout d'une colonne pour le produit nb_projets * nb_scenarios
    resultats_df["nb_projets * nb_scenarios"] = resultats_df["nb projets"] * resultats_df["nb scénarios"]
    moyennes_maxOWA_combinaison = resultats_df.groupby("nb_projets * nb_scenarios")["Temps maxOWA (moy)"].mean()
    moyennes_minOWA_combinaison = resultats_df.groupby("nb_projets * nb_scenarios")["Temps minOWA regret(moy)"].mean()

    # Graphique 3 : Temps en fonction de nb_projets * nb_scenarios
    plt.figure(figsize=(8, 6))
    plt.plot(moyennes_maxOWA_combinaison.index, moyennes_maxOWA_combinaison, marker='o', label='MaxOWA')
    plt.plot(moyennes_minOWA_combinaison.index, moyennes_minOWA_combinaison, marker='o', label='MinOWA regret')
    plt.xlabel("Produit nb_projets * nb_scenarios")
    plt.ylabel("Temps moyen (s)")
    plt.title("Évolution du temps moyen en fonction de nb_projets * nb_scenarios")
    plt.legend()
    plt.grid()
    if chemin_sauvegarde:
        plt.savefig(f"{chemin_sauvegarde}/Évolution_du_temps_moyen_en_fonction_de_nb_projets_nb_scenarios.png")
    plt.show()

#plot_comparison_graphs(resultats_df, chemin_sauvegarde)
plot_comparison_graphs(resultats_df)