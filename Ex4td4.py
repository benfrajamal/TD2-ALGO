
import random
import math

# ==========================================
# 1. DONNEES DU PROBLEME
# ==========================================

poids = [2, 3, 4, 5, 9]
valeurs = [3, 4, 5, 8, 10]

C = 10                  # Capacite du sac
n = len(poids)

# Parametres de l'algorithme
nb_fourmis = 10
nb_iterations = 100

alpha = 1               # Importance des pheromones
beta = 2                # Importance de la visibilite
rho = 0.1               # Taux d'evaporation
Q = 1                   # Quantite de pheromone deposee

random.seed(42)


# ==========================================
# 2. CALCUL DE LA VISIBILITE
# ==========================================

# La visibilite represente l'interet d'un objet
# Plus la valeur par poids est grande, plus
# l'objet est interessant.

visibilite = []

for i in range(n):
    visibilite.append(valeurs[i] / poids[i])


# ==========================================
# 3. EVALUATION D'UNE SOLUTION
# ==========================================

def evaluer(solution):

    poids_total = 0
    valeur_totale = 0

    for i in range(n):
        if solution[i] == 1:
            poids_total += poids[i]
            valeur_totale += valeurs[i]

    # Une solution qui depasse la capacite
    # est invalide.
    if poids_total > C:
        return 0, poids_total

    return valeur_totale, poids_total


# ==========================================
# 4. CONSTRUCTION D'UNE SOLUTION PAR UNE FOURMI
# ==========================================

def construire_solution(pheromones):

    solution = [0] * n

    poids_restant = C

    objets_disponibles = list(range(n))

    while objets_disponibles:

        candidats = []

        # Garder seulement les objets compatibles
        # avec la capacite restante.
        for i in objets_disponibles:
            if poids[i] <= poids_restant:
                candidats.append(i)

        # Aucun objet ne peut etre ajoute
        if not candidats:
            break

        # Calcul des probabilites de selection
        probabilites = []

        for i in candidats:

            desirabilite = (
                (pheromones[i] ** alpha)
                * (visibilite[i] ** beta)
            )

            probabilites.append(desirabilite)

        # Normalisation des probabilites
        total = sum(probabilites)

        probabilites = [
            p / total for p in probabilites
        ]

        # Selection aleatoire selon les probabilites
        objet = random.choices(
            candidats,
            weights=probabilites,
            k=1
        )[0]

        # Ajouter l'objet au sac
        solution[objet] = 1

        poids_restant -= poids[objet]

        # Ne pas choisir deux fois le meme objet
        objets_disponibles.remove(objet)

    return solution


# ==========================================
# 5. ALGORITHME DE COLONIE DE FOURMIS
# ==========================================

def ACO():

    # Initialisation des pheromones
    pheromones = [1.0] * n

    meilleure_solution = None
    meilleure_valeur = 0
    meilleur_poids = 0

    for iteration in range(nb_iterations):

        solutions_fourmis = []

        # Chaque fourmi construit une solution
        for f in range(nb_fourmis):

            solution = construire_solution(pheromones)

            valeur, poids_total = evaluer(solution)

            solutions_fourmis.append(
                (solution, valeur, poids_total)
            )

            # Mise a jour de la meilleure solution
            if valeur > meilleure_valeur:

                meilleure_valeur = valeur
                meilleure_solution = solution.copy()
                meilleur_poids = poids_total

        # ==================================
        # EVAPORATION DES PHEROMONES
        # ==================================

        for i in range(n):
            pheromones[i] *= (1 - rho)

        # ==================================
        # DEPOT DES PHEROMONES
        # ==================================

        for solution, valeur, poids_total in solutions_fourmis:

            if valeur > 0:

                depot = Q * valeur

                for i in range(n):
                    if solution[i] == 1:
                        pheromones[i] += depot

        # Affichage de chaque iteration
        if (iteration + 1) % 10 == 0:
            print(
                "Iteration", iteration + 1,
                "| Meilleure valeur =", meilleure_valeur
            )

    return meilleure_solution, meilleure_valeur, meilleur_poids


# ==========================================
# 6. EXECUTION
# ==========================================

print("===== PROBLEME DU SAC A DOS AVEC ACO =====")

solution, valeur, poids_total = ACO()

print("\n===== MEILLEURE SOLUTION =====")

print("Representation binaire :", solution)

print("Objets selectionnes :")

for i in range(n):
    if solution[i] == 1:
        print(
            "O" + str(i + 1),
            "- Poids :", poids[i],
            "- Valeur :", valeurs[i]
        )

print("\nPoids total :", poids_total)
print("Valeur totale :", valeur)
print("Capacite maximale :", C)
