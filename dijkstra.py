import heapq

def dijkstra(graph, source):
    """Return shortest distances and predecessor map from source."""
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[source] = 0

    pq = [(0, source)]

    while pq:
        current_distance, u = heapq.heappop(pq)

        if current_distance != distances[u]:
            continue

        for v, weight in graph[u].items():
            new_distance = current_distance + weight
            if new_distance < distances[v]:
                distances[v] = new_distance
                previous[v] = u
                heapq.heappush(pq, (new_distance, v))

    return distances, previous


def reconstruct_path(previous, source, target):
    path = []
    current = target

    while current is not None:
        path.append(current)
        if current == source:
            break
        current = previous[current]

    path.reverse()
    if not path or path[0] != source:
        return []
    return path
