# Mini-Courier Planner

### Design and Analysis of Algorithms — Capstone Project

**Submitted by:** Sarthak Gupta  
**Roll No.:** 2501420068  
**Under the supervision of:** Dr. Vishwanil Suman

A Python-based courier delivery planning system that applies fundamental algorithmic techniques to parcel prioritization, vehicle capacity optimization, shortest path calculation and delivery route planning.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Algorithms](https://img.shields.io/badge/Algorithms-4-purple)
![Tests](https://img.shields.io/badge/Tests-17%20Passed-brightgreen)
![Status](https://img.shields.io/badge/Implementation-Completed-success)

---

## 1. Project Overview

The Mini-Courier Planner simulates a courier delivery system in which a vehicle must deliver selected parcels across a weighted road network while operating under a limited carrying capacity.

The system combines four algorithms to prioritize parcels, maximize delivery value, calculate shortest paths and construct an approximate delivery tour that returns to the warehouse.

## 2. Project Objectives

- Prioritize parcels according to delivery deadlines and values.
- Maximize total delivery value within vehicle capacity.
- Calculate shortest paths across a weighted road network.
- Generate an approximate closed delivery tour.
- Visualize the road network and selected delivery route.
- Analyze algorithm execution time and scalability.
- Validate algorithm correctness through automated testing.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Matplotlib | Graphs and performance visualization |
| NetworkX | Road network visualization |
| CSV | Dataset storage |
| unittest | Automated algorithm testing |
| heapq | Min-priority queue |
| Git and GitHub | Version control |

## 4. System Workflow

![System Workflow](screenshots/04_system_workflow.png)

The system follows these stages:

1. Load and validate parcel and road datasets.
2. Prioritize parcels using Merge Sort.
3. Select parcels using 0/1 Knapsack.
4. Calculate shortest paths using Dijkstra's Algorithm.
5. Construct a delivery tour using Nearest Neighbor TSP.
6. Generate the final delivery plan and route visualization.

## 5. Input Dataset

### Parcel Dataset

The parcel dataset contains parcel IDs, weights, delivery values, deadlines and destinations.

| Parameter | Value |
|---|---:|
| Total parcels | 10 |
| Total parcel weight | 41 kg |
| Total delivery value | 640 |
| Vehicle capacity | 20 kg |

![Parcel Dataset](screenshots/01_parcel_dataset.png)

### Road Network

The road network is represented as an undirected weighted graph using an adjacency list.

- Total locations: 8
- Total roads: 14
- Starting depot: Warehouse
- Edge weights: Distance in kilometers

![Road Network](screenshots/02_road_network.png)

### Weighted Graph Visualization

![Weighted Road Network](screenshots/03_graph_visualization.png)

## 6. Algorithms Implemented

### 6.1 Merge Sort — Parcel Prioritization

**Algorithmic Approach:** Divide and Conquer

Merge Sort prioritizes parcels using the following criteria:

1. Delivery deadline in ascending order.
2. Delivery value in descending order for equal deadlines.

**Time Complexity:** O(n log n)

**Auxiliary Space Complexity:** O(n)

![Merge Sort Output](screenshots/05_merge_sort.png)

### 6.2 0/1 Knapsack — Optimal Parcel Selection

**Algorithmic Approach:** Dynamic Programming

The 0/1 Knapsack algorithm selects a combination of parcels that maximizes total delivery value without exceeding the vehicle's carrying capacity.

Each parcel is either selected completely or rejected.

**Time Complexity:** O(nW)

**Space Complexity:** O(nW)

Where:

- n = Number of parcels
- W = Vehicle capacity

![Knapsack Output](screenshots/06_knapsack.png)

### 6.3 Dijkstra's Algorithm — Shortest Path Calculation

**Algorithmic Approach:** Greedy Algorithm

Dijkstra's Algorithm calculates the shortest distances and corresponding paths between locations in the weighted road network.

A min-priority queue is used to efficiently process locations.

**Time Complexity:** O((V + E) log V)

**Auxiliary Space Complexity:** O(V + E)

Where:

- V = Number of vertices
- E = Number of edges

![Dijkstra Output](screenshots/07_dijkstra.png)

### 6.4 Nearest Neighbor TSP — Delivery Route Planning

**Algorithmic Approach:** Greedy Heuristic

The Nearest Neighbor heuristic constructs a delivery tour by repeatedly selecting the nearest unvisited delivery destination using shortest path distances.

After visiting all selected destinations, the vehicle returns to the warehouse.

**Nearest Neighbor Time Complexity:** O(k²)

**Combined Time Complexity:** O(k(V + E) log V + k²)

Where:

- k = Number of delivery destinations
- V = Number of vertices
- E = Number of edges

The algorithm generates an approximate solution and does not guarantee a globally optimal delivery tour.

![TSP Output](screenshots/08_tsp.png)

## 7. Algorithm Complexity Comparison

| Algorithm | Approach | Time Complexity |
|---|---|---|
| Merge Sort | Divide and Conquer | O(n log n) |
| 0/1 Knapsack | Dynamic Programming | O(nW) |
| Dijkstra | Greedy | O((V + E) log V) |
| Nearest Neighbor TSP | Greedy Heuristic | O(k²) |
| TSP with shortest path calculations | Combined Approach | O(k(V + E) log V + k²) |

## 8. Final Delivery Plan

### Optimization Results

| Parameter | Result |
|---|---:|
| Available parcels | 10 |
| Selected parcels | 6 |
| Rejected parcels | 4 |
| Vehicle capacity | 20 kg |
| Total loaded weight | 20 kg |
| Maximum delivery value | 335 |
| Remaining capacity | 0 kg |
| Vehicle utilization | 100% |
| Delivery destinations | 6 |
| Total delivery distance | 41 km |
| Returned to warehouse | Yes |

### Selected Parcels

| Parcel ID | Weight (kg) | Delivery Value | Deadline | Destination |
|---|---:|---:|---:|---|
| P009 | 2 | 40 | 1 | E |
| P004 | 2 | 35 | 1 | D |
| P001 | 4 | 65 | 2 | A |
| P007 | 3 | 55 | 2 | G |
| P008 | 4 | 60 | 3 | B |
| P010 | 5 | 80 | 4 | C |
| **Total** | **20** | **335** | — | — |

### Rejected Parcels

P002, P003, P005, P006

### Delivery Tour

```text
Warehouse -> A -> B -> C -> E -> D -> G -> Warehouse
```

### Complete Road Path

```text
Warehouse -> A -> B -> C -> E -> D -> G -> D -> A -> Warehouse
```

### Delivery Route Visualization

![Delivery Route](screenshots/09_delivery_route.png)

### Final Application Output

![Final Delivery Plan](screenshots/10_final_delivery_plan.png)

## 9. Automated Testing

The project uses Python's unittest framework to validate algorithm correctness and important edge cases.

| Algorithm | Test Cases | Status |
|---|---:|---|
| Merge Sort | 3 | Passed |
| 0/1 Knapsack | 4 | Passed |
| Dijkstra | 4 | Passed |
| Nearest Neighbor TSP | 6 | Passed |
| **Total** | **17** | **All Passed** |

Test coverage includes:

- Empty and single-element inputs
- Correct parcel ordering
- Maximum delivery value
- Vehicle capacity constraints
- Zero vehicle capacity
- Shortest path correctness
- Disconnected graphs
- Path reconstruction
- Delivery destination coverage
- Closed delivery tour validation
- Total route distance verification

![Automated Testing](screenshots/11_algorithm_testing.png)

## 10. Performance Benchmarking

Each algorithm was executed 1,000 times on the original courier dataset to measure its execution performance.

Execution times are measured in microseconds.

| Algorithm | Average Time (µs) | Median Time (µs) |
|---|---:|---:|
| Merge Sort | 18.170 | 16.900 |
| 0/1 Knapsack | 81.531 | 65.300 |
| Dijkstra | 16.389 | 12.000 |
| Nearest Neighbor TSP | 197.112 | 105.900 |

![Performance Benchmark](screenshots/12_performance_benchmark.png)

### Performance Comparison

![Performance Comparison](screenshots/13_performance_comparison.png)

### Observations

- Dijkstra recorded the lowest average execution time on the original dataset.
- Merge Sort efficiently prioritized the available parcels.
- Knapsack required additional computation to evaluate parcel combinations.
- Nearest Neighbor TSP recorded the highest execution time because route construction involves multiple shortest path calculations.

These measurements are specific to the tested dataset and execution environment. They may vary across machines and repeated executions.

The algorithms perform different computational tasks, so execution times should not be interpreted as a universal ranking of algorithm efficiency.

## 11. Scalability Analysis

Scalability testing was performed using synthetic datasets of increasing input sizes.

- Executions per input size: 30
- Measurement unit: Milliseconds
- Fixed random seed: 42
- Knapsack capacity during scalability testing: 100

| Algorithm | Tested Input Sizes |
|---|---|
| Merge Sort | 100, 250, 500, 1000, 2000 parcels |
| 0/1 Knapsack | 50, 100, 200, 400, 800 parcels |
| Dijkstra | 20, 50, 100, 200, 400 locations |
| Nearest Neighbor TSP | 5, 10, 15, 20, 25 destinations |

![Scalability Benchmark](screenshots/14_scalability_benchmark.png)

### Scalability Visualization

![Scalability Analysis](screenshots/15_scalability_analysis.png)

### Observations

- Merge Sort execution time generally increases with the number of parcels.
- Knapsack execution time increases with the number of parcels at a fixed capacity.
- Dijkstra requires more computation as the road network grows.
- Nearest Neighbor TSP generally requires more computation as the number of delivery destinations increases.
- Minor timing fluctuations can occur due to system scheduling and runtime conditions.

The empirical results illustrate runtime growth but do not independently prove theoretical time complexities.

## 12. Project Structure

```text
Mini-Courier-Planner/
│
├── algorithms/
│   ├── __init__.py
│   ├── sorting.py
│   ├── knapsack.py
│   ├── dijkstra.py
│   └── tsp.py
│
├── data/
│   ├── parcels.csv
│   └── roads.csv
│
├── performance/
│   ├── benchmark.py
│   └── scalability.py
│
├── tests/
│   └── test_algorithms.py
│
├── results/
│   ├── benchmark_results.csv
│   ├── delivery_plan.txt
│   ├── delivery_route.png
│   ├── performance_comparison.png
│   ├── road_network.png
│   ├── scalability_analysis.png
│   └── scalability_results.csv
│
├── screenshots/
│   └── 15 project screenshots
│
├── data_loader.py
├── main.py
├── visualization.py
├── route_visualization.py
├── workflow.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 13. Installation and Execution

### Prerequisites

- Python 3
- pip
- Git (optional for cloning)

### Clone the Repository

```bash
git clone https://github.com/Sarthak-13-code/Mini-Courier-Planner.git
cd Mini-Courier-Planner
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the Complete Application

```bash
python main.py
```

### Run Individual Algorithms

```bash
python -m algorithms.sorting
python -m algorithms.knapsack
python -m algorithms.dijkstra
python -m algorithms.tsp
```

### Validate Input Data

```bash
python data_loader.py
```

### Generate Road Network Visualization

```bash
python visualization.py
```

### Generate System Workflow

```bash
python workflow.py
```

### Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

### Run Performance Benchmark

```bash
python performance/benchmark.py
```

### Run Scalability Analysis

```bash
python performance/scalability.py
```

## 14. Generated Results

The results directory contains the generated delivery plan, benchmark datasets and graphical visualizations.

| File | Description |
|---|---|
| delivery_plan.txt | Final delivery plan |
| delivery_route.png | Selected delivery route |
| road_network.png | Weighted road network |
| benchmark_results.csv | Execution time measurements |
| performance_comparison.png | Algorithm performance chart |
| scalability_results.csv | Scalability measurements |
| scalability_analysis.png | Input size versus execution time |

## 15. Project Limitations

- The system uses a static road network.
- Only one delivery vehicle is considered.
- Delivery deadlines are used for parcel prioritization, not enforced as route constraints.
- Knapsack maximizes delivery value independently of route distance.
- Nearest Neighbor TSP provides an approximate solution.
- Real-time traffic and road conditions are not considered.

## 16. Future Enhancements

- Multiple delivery vehicle support.
- Real-time traffic integration.
- Deadline-aware delivery scheduling.
- Interactive graphical user interface.
- Advanced route optimization using 2-opt.
- Comparison with exact TSP solutions.
- Integration with real-world geographical datasets.

## 17. Capstone Completion Status

- [x] Project structure and environment setup
- [x] Parcel dataset creation
- [x] Weighted road network creation
- [x] Data loading and validation
- [x] Merge Sort implementation
- [x] 0/1 Knapsack implementation
- [x] Dijkstra's Algorithm implementation
- [x] Nearest Neighbor TSP implementation
- [x] Road network visualization
- [x] System workflow visualization
- [x] Delivery route visualization
- [x] Complete system integration
- [x] Automated testing — 17 tests passed
- [x] Performance benchmarking
- [x] Scalability analysis
- [x] Final delivery plan generation
- [x] Screenshot documentation
- [x] README documentation
- [ ] Final project report upload (pending)
- [x] Project files uploaded to GitHub

## 18. Conclusion

The Mini-Courier Planner demonstrates the practical application of Divide and Conquer, Dynamic Programming, Greedy Algorithms and Greedy Heuristics in a courier delivery planning problem.

The system successfully selects six parcels with a maximum delivery value of 335, achieves 100% vehicle capacity utilization and generates an approximate closed delivery tour of 41 kilometers.

Automated testing, performance benchmarking and scalability analysis provide additional evidence of the correctness and computational behavior of the implemented algorithms.

---

**Developed as part of the Design and Analysis of Algorithms Capstone Project.**
