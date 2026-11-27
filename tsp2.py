import itertools

# Vos datasets fournis
Graph5 = [
    [0, 5, 1, 3, 2],
    [5, 0, 2, 3, 1],
    [1, 2, 0, 2, 3],
    [3, 3, 2, 0, 4],
    [2, 1, 3, 4, 0]
]

Graph10 = [
    [0.0, 71.3, 64.6, 76.2, 26.9, 89.1, 28.3, 54.7, 45.3, 41.2],
    [71.3, 0.0, 83.1, 60.2, 64.2, 41.2, 68.4, 31.6, 93.3, 39.1],
    [64.6, 83.1, 0.0, 32.5, 86.0, 67.1, 35.4, 62.0, 30.0, 70.0],
    [76.2, 60.2, 32.5, 0.0, 80.8, 39.1, 47.2, 35.4, 61.0, 52.2],
    [26.9, 64.2, 86.0, 80.8, 0.0, 89.0, 51.5, 55.9, 70.3, 36.1],
    [89.1, 41.2, 67.1, 39.1, 89.0, 0.0, 71.6, 35.4, 93.0, 58.1],
    [28.3, 68.4, 35.4, 47.2, 51.5, 71.6, 0.0, 41.2, 20.6, 45.0],
    [54.7, 31.6, 62.0, 35.4, 55.9, 35.4, 41.2, 0.0, 73.1, 18.0],
    [45.3, 93.3, 30.0, 61.0, 70.3, 93.0, 20.6, 73.1, 0.0, 72.8],
    [41.2, 39.1, 70.0, 52.2, 36.1, 58.1, 45.0, 18.0, 72.8, 0.0]
]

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

def cout(s, graph):
    """
    Calcule la distance totale du tour :
    f = distance(xn, x1) + sum( distance(xi, xi+1) )
    """
    d = 0
    n = len(s)
    for i in range(n - 1):
        d += graph[s[i]][s[i+1]]
    # Retour au point de départ
    d += graph[s[n-1]][s[0]]
    return d

def solve_tsp_brute_force(graph):
    n = len(graph)
    cities = list(range(n))
    
    # On fixe la première ville à 0 pour éviter les rotations redondantes du cycle
    start_city = cities[0]
    other_cities = cities[1:]
    
    meilleure_solution = None
    meilleur_cout = float('inf')
    
    # Exploration de toutes les permutations possibles (Brute Force)[cite: 22, 27]
    for perm in itertools.permutations(other_cities):
        s = [start_city] + list(perm)
        c = cout(s, graph)
        
        if c < meilleur_cout:
            meilleur_cout = c
            meilleure_solution = s
            
    return meilleure_solution, meilleur_cout

# --- Exécution pour les trois graphs ---
for nom, g in [("Graph5", Graph5), ("Graph10", Graph10), ("Graph15", Graph15)]:
    sol, distance = solve_tsp_brute_force(g)
    print(f"=== {nom} (n = {len(g)}) ===")
    print(f"Meilleur tour : {sol}")
    print(f"Distance minimale : {distance}\n")