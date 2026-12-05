import sys
import csv
import time
import random
import statistics
from pathlib import Path
from dataclasses import dataclass

import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra
from algorithms.tsp import nearest_neighbor_tsp

RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)

REPETITIONS = 30

random.seed(42)


@dataclass
class Parcel:
    parcel_id: str
    weight: int
    value: int
    deadline: int
    destination: str


# Generate synthetic parcel datasets
def generate_parcels(n):

    return [
        Parcel(
            parcel_id=f"P{i + 1:04d}",
            weight=random.randint(1, 10),
            value=random.randint(10, 100),
            deadline=random.randint(1, 10),
            destination=f"L{i % 10}"
        )
        for i in range(n)
    ]


# Generate a connected weighted graph
def generate_graph(n):

    nodes = ["Warehouse"] + [
        f"L{i}" for i in range(1, n)
    ]

    graph = {node: [] for node in nodes}

    edges = set()

    def add_edge(a, b):

        edge = tuple(sorted((a, b)))

        if a == b or edge in edges:
            return

        weight = random.randint(1, 20)

        graph[a].append((b, weight))
        graph[b].append((a, weight))

        edges.add(edge)

    # Ensure graph connectivity
    for i in range(n - 1):
        add_edge(nodes[i], nodes[i + 1])

    # Add additional roads
    for _ in range(n * 2):
        a, b = random.sample(nodes, 2)
        add_edge(a, b)

    return graph


# Measure median execution time in milliseconds
def measure_time(function, *args):

    timings = []

    for _ in range(3):
        function(*args)

    for _ in range(REPETITIONS):

        start = time.perf_counter_ns()

        function(*args)

        end = time.perf_counter_ns()

        timings.append((end - start) / 1_000_000)

    return statistics.median(timings)


def run_scalability():

    results = []

    experiments = [
        ("Merge Sort", [100, 250, 500, 1000, 2000]),
        ("0/1 Knapsack", [50, 100, 200, 400, 800]),
        ("Dijkstra", [20, 50, 100, 200, 400]),
        ("Nearest Neighbor TSP", [5, 10, 15, 20, 25])
    ]

    print("=" * 75)
    print("          ALGORITHM SCALABILITY ANALYSIS")
    print("=" * 75)

    print("Executions per input size:", REPETITIONS)
    print("Measurement unit: Milliseconds")
    print("Dataset type: Synthetic")
    print("Random seed: 42")

    for name, sizes in experiments:

        print("\n" + "-" * 75)
        print(name.upper())
        print("-" * 75)

        print(f"{'Input Size':<20}{'Median Time (ms)':>20}")

        for size in sizes:

            if name == "Merge Sort":

                parcels = generate_parcels(size)

                elapsed = measure_time(
                    merge_sort, parcels
                )

            elif name == "0/1 Knapsack":

                parcels = generate_parcels(size)

                elapsed = measure_time(
                    knapsack, parcels, 100
                )

            elif name == "Dijkstra":

                graph = generate_graph(size)

                elapsed = measure_time(
                    dijkstra, graph, "Warehouse"
                )

            else:

                graph = generate_graph(size + 1)

                destinations = set(graph) - {
                    "Warehouse"
                }

                elapsed = measure_time(
                    nearest_neighbor_tsp,
                    graph,
                    destinations
                )

            results.append({
                "algorithm": name,
                "input_size": size,
                "median_time_ms": elapsed
            })

            print(
                f"{size:<20}{elapsed:>20.6f}"
            )

    return results


def save_results(results):

    output_path = RESULTS_DIR / "scalability_results.csv"

    with open(
        output_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "algorithm",
                "input_size",
                "median_time_ms"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nScalability CSV saved successfully!")
    print("Saved to:", output_path)


def draw_scalability_chart(results):

    algorithms = [
        ("Merge Sort", "#2563eb",
         "Number of parcels", "O(n log n)"),

        ("0/1 Knapsack", "#7c3aed",
         "Number of parcels", "O(nW), W = 100"),

        ("Dijkstra", "#0e7490",
         "Number of locations", "O((V + E) log V)"),

        ("Nearest Neighbor TSP", "#16a34a",
         "Number of destinations",
         "O(k(V + E) log V + k^2)")
    ]

    fig, axes = plt.subplots(
        2, 2, figsize=(14, 10)
    )

    for ax, info in zip(axes.flat, algorithms):

        name, color, xlabel, complexity = info

        rows = [
            r for r in results
            if r["algorithm"] == name
        ]

        sizes = [
            r["input_size"] for r in rows
        ]

        times = [
            r["median_time_ms"] for r in rows
        ]

        ax.plot(
            sizes,
            times,
            marker="o",
            linewidth=2.5,
            markersize=7,
            color=color
        )

        ax.set_title(
            f"{name}\n{complexity}",
            fontsize=13,
            fontweight="bold"
        )

        ax.set_xlabel(xlabel)
        ax.set_ylabel("Median execution time (ms)")

        ax.set_xticks(sizes)
        ax.set_ylim(bottom=0)

        ax.grid(
            linestyle="--",
            alpha=0.3
        )

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.suptitle(
        "Mini-Courier Planner\n"
        "Algorithm Scalability Analysis",
        fontsize=20,
        fontweight="bold"
    )

    fig.text(
        0.5, 0.025,
        "30 executions per input size | "
        "Synthetic datasets | Fixed random seed: 42",
        ha="center",
        fontsize=11
    )

    fig.subplots_adjust(
        left=0.09,
        right=0.96,
        top=0.83,
        bottom=0.11,
        hspace=0.45,
        wspace=0.30
    )

    output_path = (
        RESULTS_DIR / "scalability_analysis.png"
    )

    fig.savefig(
        output_path,
        dpi=300,
        facecolor="white"
    )

    print("\nScalability chart generated successfully!")
    print("Saved to:", output_path)

    plt.show()
    plt.close(fig)


if __name__ == "__main__":

    results = run_scalability()

    save_results(results)

    draw_scalability_chart(results)

    print("\nScalability analysis completed successfully!")
