# MOGPL

##Description
Ce projet met en œuvre diverses techniques et algorithmes d'optimisation pour résoudre des problèmes en utilisant Python et Gurobi. Il comprend des modules et des scripts organisés en trois parties principales, chacune ayant des fonctionnalités spécifiques.

##Structure

###Partie 1
- Objectif : Implémentation d'algorithmes d'optimisation tels que Minmax Regret et Maxmin.
- Fichiers Clés :
  - Maxmin.py : Implémente l'algorithme Maxmin.
  - Minmax_regret.py : Implémente l'algorithme Minmax Regret.
  - Generalisation.py : Teste les algorithmes Maxmin et Minmax Regret sur des instances générées aléatoirement de different tailles pour étudier le temps de résolution avec une visualisation graphique.

###Partie 2
- Objectif : Techniques avancées d'optimisation, y compris MaxOWA et MinOWA.
- Fichiers Clés :
  - Lk.py : Implémente les PLs dont l’optimum est L_k(z) dans le primal et le dual.
  - Maxowa.py : Implémente la méthode MaxOWA.
  - Minowa_regret.py : Implémente la méthode MinOWA regret.
  - Generalisation.py : Teste les algorithmes MaxOWA et MinOWA Regret sur des instances générées aléatoirement de different tailles pour étudier le temps de résolution avec une visualisation graphique.

###Partie 3
- Objectif : Optimisation basée sur des graphes et problèmes de recherche de chemins.
- Fichiers Clés :
  - functions.py : Fonctions principales pour les calculs basés sur des graphes ainsi que les 4 algorithmes d’optimisation proposés et une fonction pour dessiner un chemin donné dans un graph.
  - graphPL.py : Gère les deux graphe de l’exemple 2.
  - generalisation.py : Teste les 4 algorithmes proposés sur des graphes générées aléatoirement de different tailles pour étudier le temps de résolution avec une visualisation graphique.
  - g.py : Teste les 4 algorithmes proposés sur les graphes de l’exemple 2 en variant les poids.

##Dépendances
- Python 3.x
- Gurobi Optimizer
- Bibliothèques Python requises : gurobipy, matplotlib, networkx, numpy.

##Installation
1. Installer les dépendances Python :
   pip install gurobipy matplotlib networkx numpy

2. Configurer Gurobi :
   - Assurez-vous que Gurobi est installé et licencié sur votre machine.

##Utilisation
1. Partie 1 :
   - Exécutez les Minmax_regret.py ou Maxmin.py pour exécuter des algorithmes d'optimisation spécifiques, et Genenralisation.py pour l’étude du temps de résolution.

2. Partie 2 :
   - Exécutez les Minowa_regret.py ou Maxwa.py pour exécuter des algorithmes d'optimisation spécifiques, et Genenralisation.py pour l’étude du temps de résolution.

3. Partie 3 :
   - Utilisez le modules basé sur des graphes functions.py pour des tâches de recherche de chemins ou d'optimisation de flux, faire des testes sur l’exemple 2 en exécutant graphPL.py ou g.py et Genenralisation.py pour l’étude du temps de résolution.

