import numpy as np
import statistics
import random
import time
import matplotlib.pyplot as plt

def euclidean_distance(point1, point2):
    return np.sqrt(np.sum((np.array(point1) - np.array(point2))**2))


def heap_push(heap, item):
    """Ajoute un element (distance, label) et remonte-le pour respecter la regle du tas."""
    heap.append(item)
    idx = len(heap) - 1
    while idx > 0:
        parent = (idx - 1) // 2
        if heap[idx][0] > heap[parent][0]:
            heap[idx], heap[parent] = heap[parent], heap[idx]
            idx = parent
        else:
            break

def heap_replace_root(heap, item):
    """Remplace la racine (le plus grand element) et redescend l`element pour reequilibrer le tas."""
    heap[0] = item
    idx = 0
    size = len(heap)
    while True:
        left = 2 * idx + 1
        right = 2 * idx + 2
        largest = idx
        
        if left < size and heap[left][0] > heap[largest][0]:
            largest = left
        if right < size and heap[right][0] > heap[largest][0]:
            largest = right
            
        if largest != idx:
            heap[idx], heap[largest] = heap[largest], heap[idx]
            idx = largest
        else:
            break

def knn_predict_n_log_k_custom(X, y, test_point, k):
    max_heap = []
    
    for i in range(len(X)):
        dist = euclidean_distance(test_point, X[i])
        
       
        if len(max_heap) < k:
            heap_push(max_heap, (dist, y[i]))
        else:
            if dist < max_heap[0][0]:
                heap_replace_root(max_heap, (dist, y[i]))
                

    k_nearest_labels = [label for _, label in max_heap]
    return statistics.mode(k_nearest_labels)

# --- TEST ET COMPARAISON POUR N = 10000 ---

random.seed(9)
Nb_points = 10000
plage = 100
X = [[random.randint(0, plage), random.randint(0, plage)] for _ in range(Nb_points)]
y = [random.randint(0, 1) for _ in range(Nb_points)]

st = time.process_time()
k = 3
test_point = [10, 10]
prediction = knn_predict_n_log_k_custom(X, y, test_point, k)
et = time.process_time()

print("Prediction :", prediction)
print("Temps O(N log K)  =", et - st)

# Trace des donnees
for point, label in zip(X, y):
    col = 'red' if label == 0 else 'blue'
    plt.scatter(point[0], point[1], color=col, marker='o')
plt.scatter(test_point[0], test_point[1], color='black', marker='x')
plt.show()