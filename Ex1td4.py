
import random

# ==========================================
# 1. DONNEES DU PROBLEME
# ==========================================

poids = [2, 3, 4, 5, 9]
valeurs = [3, 4, 5, 8, 10]

capacite = 10

# Parametres de l'algorithme genetique
taille_population = 6
nb_generations = 50
pc = 0.8
pm = 0.1

random.seed(42)


# ==========================================
# 2. GENERATION D'UN CHROMOSOME
# ==========================================

def generer_chromosome():
    chromosome = [
        random.randint(0, 1)
        for i in range(len(poids))
    ]

    return reparer(chromosome)


# ==========================================
# 3. REPARATION DES SOLUTIONS
# ==========================================

def reparer(chromosome):

    while sum(
        chromosome[i] * poids[i]
        for i in range(len(poids))
    ) > capacite:

        objets_selectionnes = [
            i for i in range(len(poids))
            if chromosome[i] == 1
        ]

        # Supprimer l'objet ayant le plus
        # faible rapport valeur / poids
        objet = min(
            objets_selectionnes,
            key=lambda i: valeurs[i] / poids[i]
        )

        chromosome[objet] = 0

    return chromosome


# ==========================================
# 4. CALCUL DU POIDS ET DE LA VALEUR
# ==========================================

def calculer_poids(chromosome):

    total = 0

    for i in range(len(poids)):
        total += chromosome[i] * poids[i]

    return total


def calculer_valeur(chromosome):

    total = 0

    for i in range(len(valeurs)):
        total += chromosome[i] * valeurs[i]

    return total


# ==========================================
# 5. FONCTION FITNESS
# ==========================================

def fitness(chromosome):

    if calculer_poids(chromosome) > capacite:
        return 0

    return calculer_valeur(chromosome)


# ==========================================
# 6. INITIALISATION DE LA POPULATION
# ==========================================

def initialiser_population():

    population = []

    for i in range(taille_population):

        chromosome = generer_chromosome()

        population.append(chromosome)

    return population


# ==========================================
# 7. SELECTION PAR ROULETTE
# ==========================================

def selection_roulette(population):

    scores = [fitness(c) for c in population]

    total = sum(scores)

    if total == 0:
        return random.choice(population).copy()

    probabilites = [score / total for score in scores]

    parent = random.choices(
        population,
        weights=probabilites,
        k=1
    )[0]

    return parent.copy()


# ==========================================
# 8. CROISEMENT EN UN POINT
# ==========================================

def croisement(parent1, parent2):

    if random.random() < pc:

        point = random.randint(1, len(poids) - 1)

        enfant1 = (
            parent1[:point] + parent2[point:]
        )

        enfant2 = (
            parent2[:point] + parent1[point:]
        )

        return reparer(enfant1), reparer(enfant2)

    return parent1.copy(), parent2.copy()


# ==========================================
# 9. MUTATION
# ==========================================

def mutation(chromosome):

    for i in range(len(chromosome)):

        if random.random() < pm:

            chromosome[i] = 1 - chromosome[i]

    return reparer(chromosome)


# ==========================================
# 10. ALGORITHME GENETIQUE
# ==========================================

def algorithme_genetique():

    population = initialiser_population()

    meilleur_global = max(
        population,
        key=fitness
    ).copy()

    print("POPULATION INITIALE")

    for c in population:
        print(
            c,
            "Poids =", calculer_poids(c),
            "Valeur =", calculer_valeur(c)
        )

    for generation in range(nb_generations):

        nouvelle_population = []

        # Elitisme : conserver le meilleur chromosome
        meilleur = max(population, key=fitness)

        nouvelle_population.append(meilleur.copy())

        while len(nouvelle_population) < taille_population:

            # Selection des parents
            parent1 = selection_roulette(population)
            parent2 = selection_roulette(population)

            # Croisement
            enfant1, enfant2 = croisement(
                parent1, parent2
            )

            # Mutation
            enfant1 = mutation(enfant1)
            enfant2 = mutation(enfant2)

            nouvelle_population.append(enfant1)

            if len(nouvelle_population) < taille_population:
                nouvelle_population.append(enfant2)

        population = nouvelle_population

        # Mise a jour du meilleur resultat global
        meilleur_generation = max(
            population,
            key=fitness
        )

        if fitness(meilleur_generation) > fitness(meilleur_global):

            meilleur_global = meilleur_generation.copy()

        print(
            "Generation", generation + 1,
            "| Meilleure valeur =",
            fitness(meilleur_global)
        )

    # Affichage du resultat final
    print("\n========== RESULTAT FINAL ==========")

    print("Meilleur chromosome :", meilleur_global)

    print("Poids total :", calculer_poids(meilleur_global))

    print("Valeur maximale :", calculer_valeur(meilleur_global))

    print("\nObjets selectionnes :")

    for i in range(len(poids)):

        if meilleur_global[i] == 1:

            print(
                "Objet", i + 1,
                "| Poids =", poids[i],
                "| Valeur =", valeurs[i]
            )


# ==========================================
# 11. EXECUTION DU PROGRAMME
# ==========================================

algorithme_genetique()