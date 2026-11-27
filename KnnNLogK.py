import numpy as np
import statistics
import random
import time
import heapq
import matplotlib.pyplot as plt

def euclidean_distance(point1, point2):
    return np.sqrt(np.sum((np.array(point1) - np.array(point2))**2))

def knn_predict_n_log_k(X, y, test_point, k):
    max_heap = []
    
    for i in range(len(X)):
        dist = euclidean_distance(test_point, X[i])
        
        # Si le tas na pas encore k éléments, on y ajoute la distance et le label
        if len(max_heap) < k:
            # On stocke (-dist, label) car heapq gère un min-heap par défaut
            heapq.heappush(max_heap, (-dist, y[i]))
        else:
            # Si on trouve un point plus proche que le plus éloigné du tas actuel
            if dist < -max_heap[0][0]:
                heapq.heappushpop(max_heap, (-dist, y[i]))
                
    # Extraire les labels des k plus proches voisins
    k_nearest_labels = [label for _, label in max_heap]
    return statistics.mode(k_nearest_labels)

# Génération des points pour N = 10000
random.seed(9)
Nb_points = 10000
plage = 100
X = [[random.randint(0, plage), random.randint(0, plage)] for _ in range(Nb_points)]
y = [random.randint(0, 1) for _ in range(Nb_points)]

# Prédiction et mesure du temps pour la version O(N log K)
st = time.process_time()
k = 3
test_point = [10, 10]
prediction = knn_predict_n_log_k(X, y, test_point, k)
et = time.process_time()

print("Prédiction :", prediction)
print("Temps (O(N log K)) =", et - st)

# Tracé des données
for point, label in zip(X, y):
    col = 'red' if label == 0 else 'blue'
    plt.scatter(point[0], point[1], color=col, marker='o')
plt.scatter(test_point[0], test_point[1], color='black', marker='x')
plt.show()