from pathlib import Path

from data_loader import (
    load_parcels,
    load_roads,
    DEPOT,
    VEHICLE_CAPACITY
)

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra, reconstruct_path
from algorithms.tsp import nearest_neighbor_tsp
from route_visualization import draw_delivery_route


BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"


def main():

    print("=" * 75)
    print("                  MINI-COURIER PLANNER")
    print("           Design and Analysis of Algorithms")
    print("=" * 75)

    # STEP 1: Load input datasets
    parcels = load_parcels()
    graph = load_roads()

    print("\n[STEP 1] DATA LOADING")
    print("-" * 75)

    print("Total parcels:", len(parcels))
    print("Total locations:", len(graph))
    print("Total roads:", sum(len(v) for v in graph.values()) // 2)
    print("Vehicle capacity:", VEHICLE_CAPACITY, "kg")
    print("Starting depot:", DEPOT)

    # STEP 2: Merge Sort
    sorted_parcels = merge_sort(parcels)

    print("\n[STEP 2] MERGE SORT - PARCEL PRIORITIZATION")
    print("-" * 75)

    print("Sorted parcel order:")
    print(" -> ".join(p.parcel_id for p in sorted_parcels))

    # STEP 3: 0/1 Knapsack
    selected, max_value, dp_table = knapsack(
        sorted_parcels,
        VEHICLE_CAPACITY
    )

    total_weight = sum(p.weight for p in selected)

    selected_ids = {p.parcel_id for p in selected}

    rejected = [
        p for p in parcels
        if p.parcel_id not in selected_ids
    ]

    print("\n[STEP 3] 0/1 KNAPSACK - PARCEL SELECTION")
    print("-" * 75)

    print(f"{'ID':<10}{'Weight':<12}{'Value':<12}"
          f"{'Deadline':<15}{'Destination'}")

    print("-" * 75)

    for p in selected:

        print(
            f"{p.parcel_id:<10}"
            f"{p.weight:<12}"
            f"{p.value:<12}"
            f"{p.deadline:<15}"
            f"{p.destination}"
        )

    print("\nSelected parcels:", len(selected))
    print("Rejected parcels:", len(rejected))
    print("Loaded weight:", total_weight, "kg")
    print("Maximum delivery value:", max_value)

    # STEP 4: Dijkstra's Algorithm
    distances, previous = dijkstra(graph, DEPOT)

    print("\n[STEP 4] DIJKSTRA - SHORTEST PATHS")
    print("-" * 75)

    print(f"{'Destination':<15}{'Distance':<15}{'Shortest Path'}")

    for node in sorted(graph):

        path = reconstruct_path(previous, DEPOT, node)

        print(
            f"{node:<15}"
            f'{distances[node]:g} km'.ljust(15)
            + " -> ".join(path)
        )

    # STEP 5: Nearest Neighbor TSP
    destinations = {p.destination for p in selected}

    tour, complete_path, total_distance, segments = (
        nearest_neighbor_tsp(graph, destinations)
    )

    print("\n[STEP 5] NEAREST NEIGHBOR TSP")
    print("-" * 75)

    print("Delivery tour:")
    print(" -> ".join(tour))

    print("\nComplete road path:")
    print(" -> ".join(complete_path))

    print(f"\nTotal delivery distance: {total_distance:g} km")

    # STEP 6: Final delivery summary
    utilization = (
        total_weight / VEHICLE_CAPACITY * 100
        if VEHICLE_CAPACITY else 0
    )

    summary = [
        "=" * 75,
        "                    FINAL DELIVERY PLAN",
        "=" * 75,
        f"Total available parcels: {len(parcels)}",
        f"Selected parcels: {len(selected)}",
        f"Rejected parcels: {len(rejected)}",
        f"Vehicle capacity: {VEHICLE_CAPACITY} kg",
        f"Total loaded weight: {total_weight} kg",
        f"Maximum delivery value: {max_value}",
        f"Remaining capacity: {VEHICLE_CAPACITY - total_weight} kg",
        f"Vehicle utilization: {utilization:.2f}%",
        f"Delivery destinations: {len(destinations - {DEPOT})}",
        f"Total delivery distance: {total_distance:g} km",
        f"Returned to Warehouse: {'Yes' if tour[0] == tour[-1] else 'No'}",
        "",
        "Selected parcel IDs:",
        ", ".join(p.parcel_id for p in selected),
        "",
        "Rejected parcel IDs:",
        ", ".join(p.parcel_id for p in rejected),
        "",
        "Delivery tour:",
        " -> ".join(tour),
        "",
        "Complete road path:",
        " -> ".join(complete_path),
        "",
        "Algorithms used:",
        "1. Merge Sort - Divide and Conquer",
        "2. 0/1 Knapsack - Dynamic Programming",
        "3. Dijkstra - Greedy Algorithm",
        "4. Nearest Neighbor TSP - Greedy Heuristic",
        "",
        "Route solution type: Approximate",
        "Delivery deadlines are used for sorting only.",
        "=" * 75
    ]

    print("\n" + "\n".join(summary))

    # STEP 7: Export delivery results
    RESULTS_DIR.mkdir(exist_ok=True)

    output_path = RESULTS_DIR / "delivery_plan.txt"

    output_path.write_text(
        "\n".join(summary),
        encoding="utf-8"
    )

    print("\nDelivery plan saved successfully!")
    print("Saved to:", output_path)

    # STEP 8: Generate delivery route visualization
    print("\nGenerating delivery route visualization...")

    draw_delivery_route(
        graph,
        selected,
        tour,
        total_distance,
        segments
    )

    print("\nMini-Courier Planner executed successfully!")


if __name__ == "__main__":
    main()
