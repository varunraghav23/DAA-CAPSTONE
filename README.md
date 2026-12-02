# Mini-Courier Planner

Design & Analysis of Algorithms (ETCCDA302) — K.R. Mangalam University

## Project Overview
This Python project implements the five phases of the Capstone Assignment:
1. Courier problem design and planning
2. Parcel prioritization using sorting + 0/1 Knapsack
3. Route planning using Dijkstra + Nearest-Neighbor TSP approximation
4. Runtime performance testing
5. Final output/documentation

## Algorithms
- Sorting: Merge Sort by parcel priority/deadline
- Dynamic Programming: 0/1 Knapsack
- Shortest Path: Dijkstra's Algorithm
- Route Approximation: Nearest-Neighbor TSP
- Performance: Python `time.perf_counter()`

## Run
```bash
python main.py
```

The program uses the sample datasets in `data/` and writes a detailed report to `output/results.txt`.

## Requirements
Python 3.9+ is recommended. No external packages are required.

## Project Structure
- `main.py` — integrated application
- `sorting.py` — merge sort
- `knapsack.py` — 0/1 knapsack
- `dijkstra.py` — Dijkstra shortest path
- `tsp.py` — nearest-neighbor TSP approximation
- `performance.py` — runtime testing
- `data/parcels.json` — parcel dataset
- `data/graph.json` — delivery graph
- `output/results.txt` — generated execution report
