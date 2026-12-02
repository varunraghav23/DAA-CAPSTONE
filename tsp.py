def nearest_neighbor_tsp(distance_matrix, start):
    """
    Nearest-neighbor TSP approximation.
    Returns route and total distance.
    """
    unvisited = set(distance_matrix.keys())
    unvisited.remove(start)

    route = [start]
    total_distance = 0

    current = start
    while unvisited:
        next_node = min(
            unvisited,
            key=lambda node: (distance_matrix[current][node], node)
        )
        total_distance += distance_matrix[current][next_node]
        route.append(next_node)
        unvisited.remove(next_node)
        current = next_node

    total_distance += distance_matrix[current][start]
    route.append(start)

    return route, total_distance
