import sys
import csv
import time
import statistics
from pathlib import Path

import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from data_loader import (
    load_parcels,
    load_roads,
    DEPOT,
    VEHICLE_CAPACITY
)

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra
from algorithms.tsp import nearest_neighbor_tsp


RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)

REPETITIONS = 1000


# Measure execution time in microseconds
def measure_time(function, *args):

    timings = []

    # Warm-up executions
    for _ in range(10):
        function(*args)

    for _ in range(REPETITIONS):

        start = time.perf_counter_ns()

        function(*args)

        end = time.perf_counter_ns()

        timings.append((end - start) / 1000)

    return {
        "average": statistics.mean(timings),
        "median": statistics.median(timings),
        "minimum": min(timings),
        "maximum": max(timings)
    }


def run_benchmark():

    parcels = load_parcels()
    graph = load_roads()

    sorted_parcels = merge_sort(parcels)

    selected, value, dp = knapsack(
        sorted_parcels,
        VEHICLE_CAPACITY
    )

    destinations = {
        p.destination for p in selected
    }

    algorithms = [

        (
            "Merge Sort",
            merge_sort,
            (parcels,),
            "O(n log n)"
        ),

        (
            "0/1 Knapsack",
            knapsack,
            (sorted_parcels, VEHICLE_CAPACITY),
            "O(nW)"
        ),

        (
            "Dijkstra",
            dijkstra,
            (graph, DEPOT),
            "O((V+E) log V)"
        ),

        (
            "Nearest Neighbor TSP",
            nearest_neighbor_tsp,
            (graph, destinations),
            "O(k(V+E) log V + k^2)"
        )
    ]

    results = []

    print("=" * 85)
    print("              ALGORITHM PERFORMANCE BENCHMARK")
    print("=" * 85)

    print("Executions per algorithm:", REPETITIONS)
    print("Total parcels:", len(parcels))
    print("Total locations:", len(graph))
    print("Vehicle capacity:", VEHICLE_CAPACITY, "kg")
    print("Delivery destinations:", len(destinations))
    print("Measurement unit: Microseconds")

    print("\n" + "-" * 85)

    print(
        f"{'Algorithm':<25}"
        f"{'Average':>12}"
        f"{'Median':>12}"
        f"{'Minimum':>12}"
        f"{'Maximum':>12}"
    )

    print("-" * 85)

    for name, function, args, complexity in algorithms:

        timing = measure_time(function, *args)

        results.append({
            "algorithm": name,
            "average": timing["average"],
            "median": timing["median"],
            "minimum": timing["minimum"],
            "maximum": timing["maximum"],
            "complexity": complexity
        })

        print(
            f"{name:<25}"
            f"{timing['average']:>12.3f}"
            f"{timing['median']:>12.3f}"
            f"{timing['minimum']:>12.3f}"
            f"{timing['maximum']:>12.3f}"
        )

    print("-" * 85)

    return results


# Export benchmark results to CSV
def save_results(results):

    output_path = RESULTS_DIR / "benchmark_results.csv"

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
                "average",
                "median",
                "minimum",
                "maximum",
                "complexity"
            ]
        )

        writer.writeheader()

        for result in results:
            writer.writerow(result)

    print("\nBenchmark CSV saved successfully!")
    print("Saved to:", output_path)


# Generate performance comparison chart
def draw_benchmark_chart(results):

    names = [
        r["algorithm"] for r in results
    ]

    averages = [
        r["average"] for r in results
    ]

    medians = [
        r["median"] for r in results
    ]

    positions = list(range(len(names)))

    fig, ax = plt.subplots(figsize=(12, 7))

    width = 0.35

    bars1 = ax.bar(
        [x - width / 2 for x in positions],
        averages,
        width,
        label="Average execution time",
        color="#2563eb"
    )

    bars2 = ax.bar(
        [x + width / 2 for x in positions],
        medians,
        width,
        label="Median execution time",
        color="#16a34a"
    )

    ax.bar_label(
        bars1,
        fmt="%.2f",
        padding=4,
        fontsize=10
    )

    ax.bar_label(
        bars2,
        fmt="%.2f",
        padding=4,
        fontsize=10
    )

    ax.set_xticks(positions)
    ax.set_xticklabels(names, fontsize=11)

    ax.set_ylabel(
        "Execution Time (Microseconds)",
        fontsize=12
    )

    ax.set_title(
        "Mini-Courier Planner\n"
        "Algorithm Performance Comparison",
        fontsize=19,
        fontweight="bold",
        pad=20
    )

    ax.set_ylim(
        0,
        max(averages + medians) * 1.30
    )

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    ax.set_axisbelow(True)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.legend()

    fig.text(
        0.5, 0.025,
        f"{REPETITIONS} executions per algorithm | "
        "Original courier dataset | "
        "Lower execution time is better",
        ha="center",
        fontsize=11
    )

    fig.subplots_adjust(
        left=0.12,
        right=0.96,
        top=0.83,
        bottom=0.15
    )

    output_path = (
        RESULTS_DIR / "performance_comparison.png"
    )

    fig.savefig(
        output_path,
        dpi=300,
        facecolor="white"
    )

    print("\nPerformance chart generated successfully!")
    print("Saved to:", output_path)

    plt.show()
    plt.close(fig)


if __name__ == "__main__":

    results = run_benchmark()

    save_results(results)

    draw_benchmark_chart(results)

    print("\nPerformance benchmarking completed successfully!")
