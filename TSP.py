import itertools

def tsp_permutation_brute_force(graph, start_city=0):
    """
    Solves the Traveling Salesman Problem exactly by checking all path permutations.
    
    :param graph: A 2D list (adjacency matrix) where graph[i][j] is the weight of edge (i -> j)
    :param start_city: The fixed starting city node
    :return: A tuple containing (optimal_route_list, minimum_cost)
    """
    num_cities = len(graph)
    
    # Generate list of all cities except the starting city
    other_cities = [city for city in range(num_cities) if city != start_city]
    
    min_cost = float('inf')
    best_route = []
    
    # Generate every unique permutation of the remaining cities
    for perm in itertools.permutations(other_cities):
        current_cost = 0
        current_city = start_city
        
        # Calculate the path cost for the current permutation
        for next_city in perm:
            current_cost += graph[current_city][next_city]
            current_city = next_city
            
        # Add the cost to return to the starting city from the last city
        current_cost += graph[current_city][start_city]
        
        # Keep track of the absolute minimum cost path
        if current_cost < min_cost:
            min_cost = current_cost
            best_route = [start_city] + list(perm) + [start_city]
            
    return best_route, min_cost

# --- Example Graph Setup ---
# A 4-city complete graph represented by an adjacency matrix.
# 0 means no self-loops; others represent directed/undirected edge weights.
distance_matrix = [
[0.0, 71.3, 64.6, 76.2, 26.9, 89.1, 28.3,54.7, 45.3, 41.2],

]

# Run the permutation algorithm starting at City 0
optimal_path, path_cost = tsp_permutation_brute_force(distance_matrix, start_city=0)

print(f"Optimal Permutation Route: {optimal_path}")
print(f"Minimum Path Cost: {path_cost}")