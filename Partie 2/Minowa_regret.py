from gurobipy import *
import time

def minOWA_regret(nb_projets, nb_scenarios, couts, utilites, budget, poids):
    """
    Résout le problème minOWA des regrets pour une instance donnée.
    """
    debut_temps = time.time()

    # Calcul des poids w'
    w_prime = [poids[i] - poids[i + 1] if i < nb_scenarios - 1 else poids[i] for i in range(nb_scenarios)]

    # Calcul des z_étoiles pour chaque scénario
    z_etoiles = []
    for scenario in range(nb_scenarios):
        modele = Model(f"z_etoile_scenario_{scenario}")
        modele.Params.OutputFlag = 0  # Désactiver les logs
        x = modele.addVars(nb_projets, vtype=GRB.BINARY, name="x")

        # Fonction objectif : maximiser l'utilité totale pour ce scénario
        modele.setObjective(
            quicksum(utilites[scenario][i] * x[i] for i in range(nb_projets)), GRB.MAXIMIZE
        )

        # Contrainte de budget
        modele.addConstr(
            quicksum(couts[i] * x[i] for i in range(nb_projets)) <= budget, "budget"
        )

        # Résolution
        modele.optimize()

        # Récupérer la valeur optimale de z_étoile pour ce scénario
        if modele.status == GRB.OPTIMAL:
            z_etoiles.append(modele.objVal)
        else:
            z_etoiles.append(0)

    # Création du modèle pour MinOWA des regrets
    modele = Model("minOWA_Regret")
    modele.Params.OutputFlag = 0  # Désactiver les logs

    # Variables de sélection des projets
    x = modele.addVars(nb_projets, vtype=GRB.BINARY, name="x")

    # Variables de regrets
    r = modele.addVars(nb_scenarios, vtype=GRB.CONTINUOUS, lb=0, name="r")  # Regrets
    b = modele.addVars(nb_scenarios, nb_scenarios, vtype=GRB.CONTINUOUS, lb=0, name="b")  # Variables auxiliaires b_sk

    # Fonction objectif : Minimiser l'OWA des regrets
    modele.setObjective(
        quicksum(w_prime[k] * ((k + 1) * r[k] + quicksum(b[s, k] for s in range(nb_scenarios))) for k in range(nb_scenarios)),
        GRB.MINIMIZE
    )

    # Formulation des regrets
    regrets = [z_etoiles[s] - quicksum(utilites[s][i] * x[i] for i in range(nb_projets)) for s in range(nb_scenarios)]

    # Contraintes de définition des regrets
    for s in range(nb_scenarios):
        for k in range(nb_scenarios):
            modele.addConstr(r[k] + b[s, k] >= regrets[s], name=f"regret_{s}_rang_{k}")
    
    # Contrainte de budget
    modele.addConstr(quicksum(couts[i] * x[i] for i in range(nb_projets)) <= budget, "budget")

    # Résolution
    modele.optimize()
    fin_temps = time.time()

    # Affichage des résultats pour l'exemple avec moins de 3 scénarios
    if nb_scenarios < 3:
        if modele.status == GRB.OPTIMAL:
            projets_selectionnes = [i + 1 for i in range(nb_projets) if x[i].X > 0.5]
            valeurs_r = [r[k].X for k in range(nb_scenarios)]
            print(f"Projets sélectionnés : {projets_selectionnes}")
            print(f"Valeur optimale (minOWA des regrets) : {modele.objVal}")
            print(f"Regrets : {valeurs_r}")
        else:
            print("Aucune solution optimale trouvée.")

    return fin_temps - debut_temps


if __name__ == "__main__":

    # Données de l'exemple
    scenarios = 2  # Nombre de scénarios
    projets = 10   # Nombre de projets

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
    _ = minOWA_regret(projets, scenarios, couts, utilites, budget, poids)