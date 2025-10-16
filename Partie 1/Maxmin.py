from gurobipy import *
import time


def maxmin(couts, utilites, budget, nombre_scenarios, nombre_projets):

    debut_temps = time.time()

    modele = Model("Maxmin")
    modele.setParam('OutputFlag', 0)  # Désactiver la sortie du solveur
    x = modele.addVars(nombre_projets, vtype=GRB.BINARY, name="x")
    g = modele.addVar(vtype=GRB.CONTINUOUS, name="g")

    # Fonction objectif : maximiser g (la pire utilité)
    modele.setObjective(g, GRB.MAXIMIZE)

    # Contraintes : g est inférieur la somme des utilités dans chaque scénario
    for scenario in range(nombre_scenarios):
        modele.addConstr(g <= quicksum(utilites[scenario][i] * x[i] for i in range(nombre_projets)))

    # Contrainte de budget
    modele.addConstr(quicksum(couts[i] * x[i] for i in range(nombre_projets)) <= budget, "Budget")

    # Résolution
    modele.optimize()
    temps_resolution = time.time() - debut_temps

    # Affichage résultats pour l'exemple 1 
    if scenario <3:
        if modele.status == GRB.OPTIMAL:
            solution = modele.getAttr('x', x)
            projets_selectionnes = [i+1 for i in range(nombre_projets) if solution[i] == 1]  # Liste des projets sélectionnés
            valeur_g = g.X  # Valeur optimale de g
            z=[]
            for scenario in range(nombre_scenarios):

                z.append( sum(utilites[scenario][i] * solution[i] for i in range(nombre_projets)))  # Utilité totale dans le scénario s1
                #z2 = sum(utilites[i] * solution[i] for i in range(nombre_projets))  # Utilité totale dans le scénario s2
            
            print(f"Projets sélectionnés : {projets_selectionnes}")
            print(f"Valeur optimale de g : {valeur_g}")
            print(f"z(x'*) = ({z[0]},{z[1]})")
        else:
            print("Pas de solution optimale trouvée.")

    return temps_resolution


if __name__ == "__main__":

    couts = [60, 10, 15, 20, 25, 20, 5, 15, 20, 60]  # Coûts des projets
    utilites = [[70, 18, 16, 14, 12, 10, 8, 6, 4, 2],  # Utilités dans le scénario s1
    [2, 4, 6, 8, 10, 12, 14, 16, 18, 70]]  # Utilités dans le scénario s2
    budget = 100  # Budget disponible (en Keuros)
    nb_projets = 10  # Nombre total de projets
    nombre_scenarios=2

    _ = maxmin(couts, utilites, budget, nombre_scenarios, nb_projets)