import itertools

def partition_problem(A):
    n = len(A)
    
    # Générer toutes les combinaisons possibles de vecteurs binaires (0 ou 1) de taille n
    # (Ex: pour n=4, cela génère de '0000' à '1111')
    P = itertools.product([0, 1], repeat=n)
    
    solutions_trouvees = []
    
    # Parcourir chaque combinaison possible (satisfaction de contrainte)
    for sp in P:
        B = []
        C = []
        somme_B = 0
        somme_C = 0
        
        # Répartition des éléments selon le vecteur binaire sp
        for i in range(n):
            if sp[i] == 0:
                B.append(A[i])
                somme_B += A[i]
            else:
                C.append(A[i])
                somme_C += A[i]
                
        # CONTRAINTE : La somme des éléments de B doit être égale à la somme de C
        if somme_B == somme_C:
            solutions_trouvees.append((B, C))
            
    return solutions_trouvees

# --- Exemple d'utilisation ---
A = [2, 4, 3, 1]

print(f"Vecteur initial A : {A}")
resultats = partition_problem(A)

if resultats:
    print("\nSolutions valides trouvées (Sommes égales) :")
    for b, c in resultats:
        print(f"Vecteur B = {b} (Somme = {sum(b)}) | Vecteur C = {c} (Somme = {sum(c)})")
else:
    print("Aucune partition parfaite avec des sommes égales n'est possible pour ce vecteur.")