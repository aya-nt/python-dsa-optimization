import random
import pandas as pd

# 1. Charger la matrice des distances depuis le fichier CSV fourni
df = pd.read_csv('tsp_20_cities_matrix.csv', header=None)
distance_matrix = df.values
n = len(distance_matrix)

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
Niter = 80000  # Nombre d'itérations fixée
meilleur_tour, meilleure_distance = recherche_locale_tsp(distance_matrix, Niter)

print(f"=== Recherche Locale TSP (Niter = {Niter}) ===")
print(f"Meilleur tour trouvé : {meilleur_tour}")
print(f"Distance minimale    : {meilleure_distance}")