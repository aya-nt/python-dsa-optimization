import numpy as np
import statistics
import random
import time
import matplotlib.pyplot as plt

def euclidean_distance(point1, point2):
    return np.sqrt(np.sum((np.array(point1) - np.array(point2))**2))

def selectionSort( T,y ): 
    t= y.copy()
    size = len( T )
    for ind in range(size - 1):
        min_index = ind

        for j in range(ind + 1, size):
            if T[j] < T[min_index]:
                min_index = j
        T[ ind ], T[ min_index ] = T[ min_index ], T [ind ]
        t[ ind ], t[ min_index ] = t[ min_index ], t[ ind ]
        
    return( t )

def knn_predict(X, y, test_point, k):
    distances = []
    for i in range(len( X )):
        dist = euclidean_distance(test_point, X[i])
        distances.append( dist )
    nt = selectionSort( distances,y )
    #print(distances[0:k], nt[0:k])
    return statistics.mode( nt[:k])

'''
X = [[1, 2], [2, 3], [3, 4], [5, 6], [7, 8]]
y = [0, 0, 1, 1, 1]
'''

''''Generate 50 points, each with two coordinates between 0 and 100 and 50 class labels: 0 or 1 '''
random.seed(9)
Nb_points = 10000
plage = 100
X = [[random.randint(0, plage), random.randint(0, plage)] for _ in range(Nb_points)]
y = [random.randint(0, 1) for _ in range(Nb_points)]



''' predict class for test_point '''
st = time.process_time()
k = 3
test_point = [10, 10]
prediction = knn_predict( X, y, test_point, k)
et = time.process_time()
print(prediction)
print("Temps = " , et-st)

'''  plot data  '''
for point, label in zip(X, y):
    #print(point, label)
    col = 'red' if label == 0 else 'blue'
    plt.scatter(point[0], point[1], color=col, marker='o')
plt.scatter( test_point[0], test_point[1], color='black', marker='x')
plt.show()