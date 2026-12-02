import json
from pathlib import Path

from sorting import merge_sort
from knapsack import knapsack_01
from dijkstra import dijkstra, reconstruct_path
from tsp import nearest_neighbor_tsp
from performance import measure_runtime

BASE = Path(__file__).resolve().parent


def load_data():
    with open(BASE / "data" / "parcels.json", "r", encoding="utf-8") as f:
        parcels = json.load(f)
    with open(BASE / "data" / "graph.json", "r", encoding="utf-8") as f:
        graph = json.load(f)
    return parcels, graph


def build_distance_matrix(graph, nodes):
    matrix = {}
    for source in nodes:
        distances, _ = dijkstra(graph, source)
        matrix[source] = {target: distances[target] for target in nodes}
    return matrix


def main():
    parcels, graph = load_data()

    print("=" * 65)
    print("MINI-COURIER PLANNER")
    print("Design & Analysis of Algorithms - ETCCDA302")
    print("=" * 65)

    # Phase 2: sorting
    sorted_parcels = merge_sort(parcels)
    print("\n[PHASE 2] PRIORITIZED PARCELS")
    print("ID   Priority  Deadline  Weight  Value  Destination")
    for p in sorted_parcels:
        print(f'{p["id"]:<4} {p["priority"]:<9} {p["deadline"]:<9} '
              f'{p["weight"]:<7} {p["value"]:<6} {p["destination"]}')

    # Phase 2: knapsack
    capacity = 15
    selected, max_value, dp = knapsack_01(sorted_parcels, capacity)

    print(f"\nKnapsack capacity: {capacity}")
    print("Selected parcels:", ", ".join(p["id"] for p in selected))
    print("Total weight:", sum(p["weight"] for p in selected))
    print("Maximum value:", max_value)

    # Phase 3: Dijkstra for individual customer paths
    customers = sorted({p["destination"] for p in selected})
    nodes = ["Depot"] + customers

    print("\n[PHASE 3] DIJKSTRA SHORTEST PATHS")
    path_lengths = {}
    for customer in customers:
        distances, previous = dijkstra(graph, "Depot")
        path = reconstruct_path(previous, "Depot", customer)
        path_lengths[customer] = distances[customer]
        print(f"Depot -> {customer}: {' -> '.join(path)} | distance = {distances[customer]}")

    # Phase 3: TSP approximation
    matrix = build_distance_matrix(graph, nodes)
    route, route_length = nearest_neighbor_tsp(matrix, "Depot")
    print("\nNEAREST-NEIGHBOR TSP ROUTE")
    print(" -> ".join(route))
    print("Total route length:", route_length)

    # Phase 4: runtime
    sort_time = measure_runtime(merge_sort, parcels)
    knapsack_time = measure_runtime(knapsack_01, sorted_parcels, capacity)
    dijkstra_time = measure_runtime(dijkstra, graph, "Depot")
    tsp_time = measure_runtime(nearest_neighbor_tsp, matrix, "Depot")

    print("\n[PHASE 4] PERFORMANCE")
    print(f"Merge Sort: {sort_time:.8f} seconds")
    print(f"0/1 Knapsack: {knapsack_time:.8f} seconds")
    print(f"Dijkstra: {dijkstra_time:.8f} seconds")
    print(f"Nearest-Neighbor TSP: {tsp_time:.8f} seconds")

    output = []
    output.append("MINI-COURIER PLANNER - EXECUTION REPORT")
    output.append("=" * 55)
    output.append("Phase 2 - Parcel Prioritization")
    output.append("Sorted order: " + ", ".join(p["id"] for p in sorted_parcels))
    output.append(f"Knapsack capacity: {capacity}")
    output.append("Selected parcels: " + ", ".join(p["id"] for p in selected))
    output.append(f"Selected weight: {sum(p['weight'] for p in selected)}")
    output.append(f"Maximum value: {max_value}")
    output.append("")
    output.append("Phase 3 - Route Maker")
    for customer in customers:
        output.append(f"Depot -> {customer}: distance {path_lengths[customer]}")
    output.append("TSP route: " + " -> ".join(route))
    output.append(f"TSP route length: {route_length}")
    output.append("")
    output.append("Phase 4 - Runtime Performance")
    output.append(f"Merge Sort: {sort_time:.8f} seconds")
    output.append(f"0/1 Knapsack: {knapsack_time:.8f} seconds")
    output.append(f"Dijkstra: {dijkstra_time:.8f} seconds")
    output.append(f"Nearest-Neighbor TSP: {tsp_time:.8f} seconds")
    output.append("")
    output.append("Complexities")
    output.append("Merge Sort: O(n log n) time, O(n) auxiliary space")
    output.append("0/1 Knapsack: O(nW) time and O(nW) DP-table space")
    output.append("Dijkstra with heap: O((V+E) log V) time")
    output.append("Nearest-Neighbor TSP: O(V^2) time")
    output.append("")
    output.append("Phase 5 - Conclusion")
    output.append("The integrated planner prioritizes parcels, selects a feasible high-value")
    output.append("set, computes shortest paths, builds an approximate delivery tour,")
    output.append("and records runtime for comparison.")

    output_path = BASE / "output" / "results.txt"
    output_path.write_text("\n".join(output), encoding="utf-8")

    print("\nReport saved to output/results.txt")
    print("\nProject completed successfully.")


if __name__ == "__main__":
    main()
