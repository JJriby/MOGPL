from gurobipy import *
import time

def minmax_regret(couts, utilites, budget, nombre_scenarios, nombre_projets):
    debut_temps = time.time()
    
    # Calcul des z*_s (utilité maximale possible pour chaque scénario)
    z_star = []
    for scenario in range(nombre_scenarios):
        modele = Model(f"z_etoile_scenario_{scenario}")
        modele.setParam('OutputFlag', 0) # Désactiver la sortie du solveur
        x = modele.addVars(nombre_projets, vtype=GRB.BINARY, name="x")
        
        # Fonction objectif : maximiser l'utilité totale pour ce scénario
        modele.setObjective(sum(utilites[scenario][i] * x[i] for i in range(nombre_projets)), GRB.MAXIMIZE)
        
        # Contrainte de budget
        modele.addConstr(sum(couts[i] * x[i] for i in range(nombre_projets)) <= budget, "Budget")
        
        # Résolution
        modele.optimize()
        
        # Récupérer la valeur optimale de z^*_s
        if modele.status == GRB.OPTIMAL:
            z_star.append(modele.objVal)
        else:
            z_star.append(0) # Si aucun résultat, z^*_s est nul

    modele = Model("Minmax_Regret")
    modele.setParam('OutputFlag', 0)
    x = modele.addVars(nombre_projets, vtype=GRB.BINARY, name="x")
    g = modele.addVar(vtype=GRB.CONTINUOUS, name="g")
    r = modele.addVars(nombre_scenarios, vtype=GRB.CONTINUOUS, name="r")

    # Fonction objectif : minimiser g (le regret maximal)
    modele.setObjective(g, GRB.MINIMIZE)

    # Contraintes de regret
    for scenario in range(nombre_scenarios):
        modele.addConstr(r[scenario] >= z_star[scenario] - quicksum(utilites[scenario][i] * x[i] for i in range(nombre_projets)))
        modele.addConstr(g >= r[scenario])

    # Contrainte de budget
    modele.addConstr(quicksum(couts[i] * x[i] for i in range(nombre_projets)) <= budget, "Budget")

    # Résolution
    modele.optimize()
    temps_resolution = time.time() - debut_temps

    # Affichage résultats pour l'exemple 1 
    if nombre_scenarios <3:
        if modele.status == GRB.OPTIMAL:
            solution = modele.getAttr('x', x)
            projets_selectionnes = [i+1 for i in range(nombre_projets) if solution[i] ==1 ]
            regret_maximal = g.X
            z=[]
            for scenario in range(nombre_scenarios):
                z.append( sum(utilites[scenario][i] * solution[i] for i in range(nombre_projets)))  # Utilité totale dans le scénario s1
                
                print(f"z*_{scenario+1} : {z_star[scenario]}" )
            print(f"Projets sélectionnés : {projets_selectionnes}")
            print(f"Regret maximal minimisé : {regret_maximal}")
            print(f"z(x*) = ({z[0]},{z[1]})")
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

    _ = minmax_regret(couts, utilites, budget, nombre_scenarios, nb_projets)