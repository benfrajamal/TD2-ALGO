import random
# ==========================================
# 1. FONCTION OBJECTIF
# ==========================================
def f(x):
    return -x**2 + 4*x

# ==========================================
# 2. PARAMETRES DU PSO
# ==========================================

c1 = 0.8
c2 = 2
c3 = 2

borne_min = -5
borne_max = 5

random.seed(42)


# ==========================================
# 3. INITIALISATION DE L'EXERCICE
# ==========================================

positions = [2, 4, -1]
vitesses = [0, 0, 0]

n = len(positions)

# Chaque particule commence avec sa position
# comme meilleure position personnelle
pbest = positions.copy()

# Calcul des valeurs de fitness
fitness = [f(x) for x in positions]

# Recherche de la meilleure particule
indice = fitness.index(max(fitness))
gbest = pbest[indice]

# ==========================================
# 4. AFFICHAGE DE L'INITIALISATION
# ==========================================

print("========== INITIALISATION ==========")

for i in range(n):

    print(
        "Particule", i+1,
        "| Position =", positions[i],
        "| Vitesse =", vitesses[i],
        "| f(x) =", f(positions[i]),
        "| Pbest =", pbest[i]
    )

print("Gbest initial =", gbest)


# ==========================================
# 5. PREMIERE ITERATION
# ==========================================

print("\n========== PREMIERE ITERATION ==========")

for i in range(n):

    r1 = random.random()
    r2 = random.random()

    # Calcul de la nouvelle vitesse
    vitesses[i] = (
        c1 * vitesses[i]
        + c2 * r1 * (pbest[i] - positions[i])
        + c3 * r2 * (gbest - positions[i])
    )

    # Calcul de la nouvelle position
    positions[i] = positions[i] + vitesses[i]

    # Respect des bornes [-5, 5]
    positions[i] = max(
        borne_min,
        min(borne_max, positions[i])
    )

    # Mise a jour du pbest
    if f(positions[i]) > f(pbest[i]):

        pbest[i] = positions[i]

    print(
        "Particule", i+1,
        "| Nouvelle vitesse =", round(vitesses[i], 4),
        "| Nouvelle position =", round(positions[i], 4),
        "| Pbest =", round(pbest[i], 4)
    )


# Mise a jour du gbest
indice = max(
    range(n),
    key=lambda i: f(pbest[i])
)

gbest = pbest[indice]

print("\nGbest apres iteration 1 =", round(gbest, 4))
print("Meilleure valeur =", round(f(gbest), 4))


# ==========================================
# 6. INITIALISATION DE N PARTICULES ALEATOIRES
# ==========================================

def initialiser_population(n):
    # Positions aleatoires dans [-5, 5]
    x = [
        random.uniform(borne_min, borne_max)
        for i in range(n)
    ]

    # Vitesses aleatoires dans [-1, 1]
    v = [
        random.uniform(-1, 1)
        for i in range(n)
    ]

    # Initialisation des meilleures positions
    pbest = x.copy()

    # Meilleure position globale
    indice = max(
        range(n),
        key=lambda i: f(pbest[i])
    )

    gbest = pbest[indice]

    return x, v, pbest, gbest


# ==========================================
# 7. ALGORITHME PSO GENERAL
# ==========================================

def PSO(n, nb_iterations):

    x, v, pbest, gbest = initialiser_population(n)

    print("\n========== DEBUT PSO GENERAL ==========")

    for t in range(nb_iterations):

        for i in range(n):

            r1 = random.random()
            r2 = random.random()

            # Mise a jour de la vitesse
            v[i] = (
                c1 * v[i]
                + c2 * r1 * (pbest[i] - x[i])
                + c3 * r2 * (gbest - x[i])
            )

            # Mise a jour de la position
            x[i] = x[i] + v[i]

            # Respect des bornes
            x[i] = max(
                borne_min,
                min(borne_max, x[i])
            )

            # Mise a jour du pbest
            if f(x[i]) > f(pbest[i]):

                pbest[i] = x[i]

        # Mise a jour du gbest
        indice = max(
            range(n),
            key=lambda i: f(pbest[i])
        )

        gbest = pbest[indice]

        print(
            "Iteration", t+1,
            "| Gbest =", round(gbest, 4),
            "| f(Gbest) =", round(f(gbest), 4)
        )

    return gbest


# ==========================================
# 8. EXECUTION DE L'ALGORITHME GENERAL
# ==========================================

print("\n========== EXECUTION GENERALE ==========")

meilleur_x = PSO(
    n=10,
    nb_iterations=50
)

print("\n========== RESULTAT FINAL ==========")

print("Meilleure position :", round(meilleur_x, 4))

print("Maximum trouve :", round(f(meilleur_x), 4))
