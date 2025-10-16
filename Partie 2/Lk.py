from gurobipy import *

def primal_Lk(z, k):
    """
    Résout le programme primal pour calculer L_k(z).
    """
    n = len(z)
    modele_primal = Model(f"Primal_L{k}")

    # Variables a_ik
    a = modele_primal.addVars(n, vtype=GRB.CONTINUOUS, lb=0, ub=1, name="a")

    # Fonction objectif : minimiser somme(a[i] * z[i])
    modele_primal.setObjective(quicksum(a[i] * z[i] for i in range(n)), GRB.MINIMIZE)

    # Contraintes
    modele_primal.addConstr(quicksum(a[i] for i in range(n)) == k, "Contrainte_somme")

    # Résolution
    modele_primal.optimize()

    # Récupération des résultats
    if modele_primal.status == GRB.OPTIMAL:
        valeur_Lk = modele_primal.objVal
        valeurs_a = [a[i].X for i in range(n)]
        return valeur_Lk, valeurs_a
    else:
        print("Aucune solution optimale trouvée pour le primal.")
        return None, None

def dual_Lk(z, k):
    """
    Résout le programme dual pour calculer L_k(z).
    """
    n = len(z)
    modele_dual = Model(f"Dual_L{k}")

    # Variables duales
    r_k = modele_dual.addVar(vtype=GRB.CONTINUOUS, name="r_k")
    b = modele_dual.addVars(n, vtype=GRB.CONTINUOUS, lb=0, name="b")

    # Fonction objectif : maximiser k * r_k - somme(b[i])
    modele_dual.setObjective(k * r_k - b.sum(), GRB.MAXIMIZE)

    # Contraintes
    for i in range(n):
        modele_dual.addConstr(r_k - b[i] <= z[i], name=f"contrainte_{i}")

    # Résolution
    modele_dual.optimize()

    # Récupération des résultats
    if modele_dual.status == GRB.OPTIMAL:
        valeur_Lk = modele_dual.objVal
        valeur_rk = r_k.X
        valeurs_b = [b[i].X for i in range(n)]
        return valeur_Lk, valeur_rk, valeurs_b
    else:
        print("Aucune solution optimale trouvée pour le dual.")
        return None, None, None

def verifier_solution(z, k):
    """
    Vérifie et compare les solutions des problèmes primal et dual.
    """
    # Résolution
    valeur_primal, valeurs_a = primal_Lk(z, k)
    valeur_dual, valeur_rk, valeurs_b = dual_Lk(z, k)

    # Affichage
    print(f"\nRésolution du problème pour L = {z} et k = {k}.\n")
    print(f"Solution optimale (primal) : L_k(z) = {valeur_primal}")
    print(f"Valeurs des variables a_ik : {valeurs_a}\n")
    print(f"Solution optimale (dual) : L_k(z) = {valeur_dual}")
    print(f"Valeur de r_k : {valeur_rk}")
    print(f"Valeurs des variables duales b_ik : {valeurs_b}\n")

    # Vérification
    if abs(valeur_primal - valeur_dual) < 1e-6:
        print("Les solutions primal et dual sont égales : La solution est optimale.")
    else:
        print("La solution n'est pas optimale.")

# Lecture des données depuis le terminal
if __name__ == "__main__":
    # Entrée de l'utilisateur
    z = list(map(float, input("Entrez les composantes du vecteur L (séparées par des espaces) : ").split()))
    k = int(input(f"Entrez la valeur de k (1 ≤ k ≤ {len(z)}) : "))

    verifier_solution(z, k)