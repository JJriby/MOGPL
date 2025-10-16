from gurobipy import *
import time

def maxOWA(nb_projets, nb_scenarios, couts, utilites, budget, poids):
    """
    Résout le problème maxOWA pour une instance donnée.
    """
    debut_temps = time.time()
    modele = Model("maxOWA")
    modele.Params.OutputFlag = 0  # Désactiver la sortie du solveur

    # Calcul des poids w'
    w_prime = [poids[i] - poids[i + 1] if i < nb_scenarios - 1 else poids[i] for i in range(nb_scenarios)]

    # Variables
    x = modele.addVars(nb_projets, vtype=GRB.BINARY, name="x")
    r = modele.addVars(nb_scenarios, vtype=GRB.CONTINUOUS, name="r")
    b = modele.addVars(nb_scenarios, nb_scenarios, vtype=GRB.CONTINUOUS, lb=0, name="b")

    # Fonction objectif
    modele.setObjective(
        quicksum(w_prime[k] * ((k + 1) * r[k] - quicksum(b[i, k] for i in range(nb_scenarios))) for k in range(nb_scenarios)),
        GRB.MAXIMIZE,
    )

    # Contraintes
    sommes_utilites = [quicksum(utilites[i][j] * x[j] for j in range(nb_projets)) for i in range(nb_scenarios)]

    for i in range(nb_scenarios):
        for k in range(nb_scenarios):
            modele.addConstr(r[k] - b[i, k] <= sommes_utilites[i], name=f"contrainte_r_b_{i}_{k}")

    modele.addConstr(quicksum(couts[j] * x[j] for j in range(nb_projets)) <= budget)

    # Résolution
    modele.optimize()
    fin_temps = time.time()

    # Affichage des résultats pour l'exemple avec moins de 3 scénarios
    if nb_scenarios < 3:
        if modele.status == GRB.OPTIMAL:
            valeurs_x = [int(x[j].X) for j in range(nb_projets)]
            valeurs_r = [r[k].X for k in range(nb_scenarios)]
            valeurs_b = [[b[i, k].X for k in range(nb_scenarios)] for i in range(nb_scenarios)]
            print("Solution optimale :")
            projets_selectionnes = [j + 1 for j in range(nb_projets) if x[j].X == 1]
            print(f"Projets sélectionnés : {projets_selectionnes}")
            print(f"  Projets sélectionnés (x_i) : {valeurs_x}")
            print(f"  Valeurs des r_k : {valeurs_r}")
            print(f"  Valeurs des b_ik : {valeurs_b}")
            print(f"  Valeur optimale de l'OWA : {modele.objVal}")
        else:
            print("Aucune solution optimale trouvée.")
    return fin_temps - debut_temps


if __name__ == "__main__":

    # Données de l'exemple
    nb_scenarios = 2  # Nombre de scénarios
    nb_projets = 10   # Nombre de projets

    # Utilités pour les deux scénarios
    utilites = [
        [70, 18, 16, 14, 12, 10, 8, 6, 4, 2],  # Scénario 1
        [2, 4, 6, 8, 10, 12, 14, 16, 18, 70]   # Scénario 2
    ]

    # Coûts des projets
    couts = [60, 10, 15, 20, 25, 20, 5, 15, 20, 60]

    # Budget total (en milliers d'euros)
    budget = 100

    # Poids pour l'OWA
    poids = [2, 1]
    _ = maxOWA(nb_projets, nb_scenarios, couts, utilites, budget, poids)