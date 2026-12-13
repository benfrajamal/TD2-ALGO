# PSO & ACO (Algorithmes Évolutionnaires)

Implémentations Python de deux métaheuristiques d'optimisation :

1. **PSO (`pso_function.py`)** : Optimisation par Essaim de Particules appliquée à la minimisation de la fonction de **Rastrigin** en dimension $n = 5$ sur $[-5.12, 5.12]^5$.
2. **ACO (`ACO_TSP.py`)** : Algorithme de Colonie de Fourmis appliqué au **Problème du Voyageur de Commerce (TSP)** sur une matrice de distances à 10 villes.

## Fichiers

- `pso_function.py` — Minimisation de la fonction de Rastrigin par PSO (avec mise à jour correcte de `personal_best_values`, copie indépendante de `global_best_position`, et décroissance linéaire du poids d'inertie $w \in [0.4, 0.9]$).
- `ACO_TSP.py` — Résolution du TSP à 10 villes par colonie de fourmis (gestion sûre des distances infinies `float('inf')`, sélection par roulette avec repli sûr, évaporation $(1 - \rho)\tau_{ij}$).

## Prérequis & Exécution

```bash
pip install numpy
python pso_function.py
python ACO_TSP.py
```

## Exemple de sortie

```text
Meilleure solution trouvée : [-9.94958638e-01  9.94958638e-01  1.20305796e-09 -2.27599243e-09 -4.35075886e-09]
Meilleure valeur trouvée : 1.9899181141865796

Meilleur Chemin: [6, 8, 7, 4, 3, 2, 9, 1, 0, 5]
Distance Totale: 17
```
