from gurobipy import *
from functions import *

def robust_path(sommets, arcs, couts, scenarios, source, cible, methode, poids=None):

    # Vérification des méthodes disponibles
    if methode not in ["maxmin", "minmax_regret", "maxowa", "minowa_regret"]:
        raise ValueError("Méthode invalide. Choisissez parmi : 'maxmin', 'minmax_regret', 'maxowa', 'minowa_regret'.")

    # Appel de la fonction adaptée selon la méthode
    if methode == "maxmin":
        chemin, cout_total, _ = maxmin_path(sommets, arcs, couts, scenarios, source, cible)
    elif methode == "minmax_regret":
        chemin, cout_total, _ = minmax_regret_path(sommets, arcs, couts, scenarios, source, cible)
    elif methode == "maxowa":
        if poids is None:
            raise ValueError("Les poids doivent être spécifiés pour la méthode 'maxowa'.")
        chemin, cout_total, _ = maxOWA_path(sommets, arcs, couts, scenarios, source, cible, poids)
    elif methode == "minowa_regret":
        if poids is None:
            raise ValueError("Les poids doivent être spécifiés pour la méthode 'minowa_regret'.")
        chemin, cout_total, _ = minOWA_regret_path(sommets, arcs, couts, scenarios, source, cible, poids)

    return chemin, cout_total


# Données des graphes de la figure 2
sommets_gauche = ['a', 'b', 'c', 'd', 'e', 'f']
arcs_gauche = [('a', 'b'), ('a', 'c'), ('b', 'c'), ('b', 'd'), ('b', 'e'), ('b', 'f'),
               ('c', 'e'), ('c', 'd'), ('e', 'f'), ('d', 'f')]

couts_gauche = [
    {('a', 'b'): 4, ('a', 'c'): 5, ('b', 'c'): 2, ('b', 'd'): 1, ('b', 'e'): 2,
     ('b', 'f'): 7, ('c', 'e'): 2, ('c', 'd'): 5, ('e', 'f'): 5, ('d', 'f'): 3},  # Scénario 1
    {('a', 'b'): 3, ('a', 'c'): 1, ('b', 'c'): 1, ('b', 'd'): 4, ('b', 'e'): 2,
     ('b', 'f'): 5, ('c', 'e'): 7, ('c', 'd'): 1, ('e', 'f'): 2, ('d', 'f'): 2}   # Scénario 2
]

sommets_droite = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
arcs_droite = [('a', 'b'), ('a', 'c'), ('a', 'd'), ('b', 'd'), ('b', 'c'), ('b', 'e'),
               ('d', 'f'), ('d', 'c'), ('c', 'e'), ('c', 'f'), ('e', 'g'), ('f', 'g')]

couts_droite = [
    {('a', 'b'): 5, ('a', 'c'): 10, ('a', 'd'): 2, ('b', 'd'): 1, ('b', 'c'): 4, ('b', 'e'): 4,
     ('d', 'f'): 3, ('d', 'c'): 1, ('c', 'e'): 3, ('c', 'f'): 1, ('e', 'g'): 1, ('f', 'g'): 1},  # Scénario 1
    {('a', 'b'): 3, ('a', 'c'): 4, ('a', 'd'): 6, ('b', 'd'): 3, ('b', 'c'): 2, ('b', 'e'): 6,
     ('d', 'f'): 5, ('d', 'c'): 4, ('c', 'e'): 1, ('c', 'f'): 2, ('e', 'g'): 1, ('f', 'g'): 1}   # Scénario 2
]

source = 'a'
cible_gauche = 'f'
cible_droite = 'g'
scenarios = 2
poids_k = [2, 4, 8, 16]

# Résultats pour les graphes de gauche et de droite
resultats = {'gauche': {}, 'droite': {}}

# Tester chaque méthode pour les deux graphes
methodes = ["maxmin", "minmax_regret", "maxowa", "minowa_regret"]

for methode in methodes:
    resultats['gauche'][methode] = {}
    resultats['droite'][methode] = {}

    for k in poids_k if methode in ["maxowa", "minowa_regret"] else [None]:
        poids = [k, 1] if k else None

        # Graphe de gauche
        chemin_gauche, cout_gauche = robust_path(sommets_gauche, arcs_gauche, couts_gauche, scenarios, source, cible_gauche, methode=methode, poids=poids)
        resultats['gauche'][methode][f'k={k}' if k else 'K=default'] = {'Chemin': chemin_gauche, 'Cout': cout_gauche}

        # Graphe de droite
        chemin_droite, cout_droite = robust_path(sommets_droite, arcs_droite, couts_droite, scenarios, source, cible_droite, methode=methode, poids=poids)
        resultats['droite'][methode][f'k={k}' if k else 'K=default'] = {'Chemin': chemin_droite, 'Cout': cout_droite}

# Afficher les résultats
for nom_graphe, resultats_graphe in resultats.items():
    print(f"Résultats pour le graphe {nom_graphe} :\n")
    for methode, resultats_methode in resultats_graphe.items():
        print(f"Méthode : {methode}")
        for k, resultat in resultats_methode.items():
            print(f"{k}: Chemin = {resultat['Chemin']}, Coût = {resultat['Cout']:.2f}")
        print()