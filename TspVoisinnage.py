import random
import pandas as pd

# 1. Charger la matrice des distances depuis le fichier CSV fourni
## df = pd.read_csv('tsp_20_cities_matrix.csv', header=None)
## distance_matrix = df.values
## n = len(distance_matrix)
Graph15 = [
    [0, 29, 82, 46, 68, 52, 72, 42, 51, 55, 29, 74, 23, 72, 46],
    [29, 0, 55, 46, 42, 43, 43, 23, 23, 31, 41, 51, 11, 52, 21],
    [82, 55, 0, 68, 46, 55, 23, 43, 41, 29, 79, 21, 64, 31, 51],
    [46, 46, 68, 0, 82, 15, 72, 31, 62, 42, 21, 51, 51, 43, 64],
    [68, 42, 46, 82, 0, 74, 23, 52, 21, 46, 82, 58, 46, 65, 23],
    [52, 43, 55, 15, 74, 0, 61, 23, 55, 31, 33, 37, 51, 29, 59],
    [72, 43, 23, 72, 23, 61, 0, 42, 23, 31, 77, 37, 51, 46, 33],
    [42, 23, 43, 31, 52, 23, 42, 0, 33, 15, 37, 33, 33, 31, 37],
    [51, 23, 41, 62, 21, 55, 23, 33, 0, 29, 62, 46, 29, 51, 11],
    [55, 31, 29, 42, 46, 31, 31, 15, 29, 0, 51, 21, 41, 23, 37],
    [29, 41, 79, 21, 82, 33, 77, 37, 62, 51, 0, 65, 42, 59, 61],
    [74, 51, 21, 51, 58, 37, 37, 33, 46, 21, 65, 0, 61, 11, 55],
    [23, 11, 64, 51, 46, 51, 51, 33, 29, 41, 42, 61, 0, 62, 23],
    [72, 52, 31, 43, 65, 29, 46, 31, 51, 23, 59, 11, 62, 0, 59],
    [46, 21, 51, 64, 23, 59, 33, 37, 11, 37, 61, 55, 23, 59, 0]
]

def cout(s, matrix):
    """Calcule la distance totale d'un tour s."""
    d = 0
    for i in range(len(s) - 1):
        d += matrix[s[i]][s[i+1]]
    # Retour à la ville de départ
    d += matrix[s[-1]][s[0]]
    return d

def generer_solution_initiale(n):
    """Génère un tour aléatoire (permutation des villes de 0 à n-1)."""
    s = list(range(n))
    random.shuffle(s)
    return s

def generer_voisin(s):
    """
    Génère un voisin unique en échangeant aléatoirement 
    deux villes dans le tour (mouvement swap 2-opt simplifié).
    """
    voisin = list(s)
    i, j = random.sample(range(len(s)), 2)
    voisin[i], voisin[j] = voisin[j], voisin[i]
    return voisin

def recherche_locale_tsp(matrix, Niter):
    # s = générer une solution initiale (aléatoire)
    s = generer_solution_initiale(len(matrix))
    c = cout(s, matrix)
    
    # POUR i = 1 jusqu'à Niter
    for i in range(1, Niter + 1):
        # s' modifier aléatoirement s (dans son voisinage)
        s_prime = generer_voisin(s)
        
        # c' = évaluer s'
        c_prime = cout(s_prime, matrix)
        
        # SI c' meilleur que c -> Évolution (mise à jour)
        if c_prime < c:
            s = s_prime
            c = c_prime
            
    # Écrire s la meilleure solution obtenue
    return s, c

# --- Exécution de l'algorithme ---
Niter = 50000  # Nombre d'itérations fixée
meilleur_tour, meilleure_distance = recherche_locale_tsp(Graph15, Niter)

print(f"=== Recherche Locale TSP (Niter = {Niter}) ===")
print(f"Meilleur tour trouvé : {meilleur_tour}")
print(f"Distance minimale    : {meilleure_distance}")