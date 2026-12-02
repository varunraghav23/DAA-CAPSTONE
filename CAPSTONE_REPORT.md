# Mini-Courier Planner — Capstone Report

## 1. Problem Design
The system models a courier company with parcels, delivery customers, and weighted roads. Parcels have priority, deadline, weight, value, and destination.

## 2. Algorithm Selection
- Merge Sort: prioritizes parcels efficiently.
- 0/1 Knapsack: selects the best feasible parcel set under a vehicle capacity.
- Dijkstra: calculates shortest paths from the depot.
- Nearest-Neighbor TSP: creates an approximate tour visiting selected customers.
- Runtime measurement: compares practical execution times.

## 3. Workflow
Input parcels → Sort by priority/deadline → Knapsack selection → Build customer graph → Dijkstra shortest paths → Nearest-Neighbor route → Runtime comparison → Final report.

## 4. Complexity
| Algorithm | Time Complexity |
|---|---|
| Merge Sort | O(n log n) |
| 0/1 Knapsack | O(nW) |
| Dijkstra (heap) | O((V+E) log V) |
| Nearest-Neighbor TSP | O(V²) |

## 5. Testing
Run:
```bash
python main.py
```
The program creates `output/results.txt`.

## 6. Viva Points
Be prepared to explain:
- Why Merge Sort is used.
- Why the Knapsack problem is 0/1.
- Why Dijkstra requires non-negative edge weights.
- Why nearest-neighbor TSP is an approximation.
- Difference between shortest path and a complete delivery tour.
- Time and space complexity of each algorithm.
