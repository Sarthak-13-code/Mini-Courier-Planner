from data_loader import load_parcels, load_roads, DEPOT, VEHICLE_CAPACITY
from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra, reconstruct_path


# Nearest Neighbor TSP using shortest road distances
def nearest_neighbor_tsp(graph, destinations, start=DEPOT):

    unvisited = set(destinations)
    unvisited.discard(start)

    current = start
    tour = [start]
    complete_path = [start]
    total_distance = 0
    segments = []

    while unvisited:

        distances, previous = dijkstra(graph, current)

        # Find nearest unvisited delivery destination
        nearest = min(
            unvisited,
            key=lambda node: (distances[node], node)
        )

        distance = distances[nearest]

        if distance == float("inf"):
            raise ValueError("Delivery destination is unreachable.")

        path = reconstruct_path(previous, current, nearest)

        segments.append((current, nearest, distance, path))

        total_distance += distance
        complete_path.extend(path[1:])

        tour.append(nearest)
        unvisited.remove(nearest)

        current = nearest

    # Return to Warehouse
    if current != start:

        distances, previous = dijkstra(graph, current)

        distance = distances[start]

        if distance == float("inf"):
            raise ValueError("Cannot return to Warehouse.")

        path = reconstruct_path(previous, current, start)

        segments.append((current, start, distance, path))

        total_distance += distance
        complete_path.extend(path[1:])
        tour.append(start)

    return tour, complete_path, total_distance, segments


# Display TSP results
def display_tsp_results(tour, complete_path, total_distance, segments):

    print("\n" + "=" * 75)
    print("          TSP - NEAREST NEIGHBOR DELIVERY ROUTE")
    print("=" * 75)

    print("\nDELIVERY TOUR")
    print(" -> ".join(tour))

    print("\nROUTE SEGMENTS")
    print("-" * 75)

    print(f"{'From':<15}{'To':<15}{'Distance':<15}{'Road Path'}")

    print("-" * 75)

    for source, destination, distance, path in segments:

        print(
            f"{source:<15}"
            f"{destination:<15}"
            f"{f'{distance:g} km':<15}"
            f"{' -> '.join(path)}"
        )

    print("-" * 75)

    print("\nCOMPLETE ROAD PATH")
    print(" -> ".join(complete_path))

    print("\nROUTE SUMMARY")
    print("-" * 75)

    print("Starting location:", tour[0])
    print("Ending location:", tour[-1])
    print("Delivery destinations:", len(set(tour) - {tour[0]}))
    print(f"Total delivery distance: {total_distance:g} km")
    print("Returned to Warehouse:", "Yes" if tour[0] == tour[-1] else "No")

    print("\nAlgorithm: Nearest Neighbor TSP")
    print("Approach: Greedy Heuristic")
    print("Nearest Neighbor Complexity: O(k^2)")
    print("Combined Time: O(k * (V + E) * log V + k^2)")
    print("k = Number of delivery destinations")
    print("V = Number of vertices")
    print("E = Number of edges")
    print("Solution Type: Approximate")

    print("\nTSP completed successfully!")


if __name__ == "__main__":

    parcels = load_parcels()
    graph = load_roads()

    sorted_parcels = merge_sort(parcels)

    selected, max_value, dp_table = knapsack(
        sorted_parcels,
        VEHICLE_CAPACITY
    )

    destinations = {p.destination for p in selected}

    tour, complete_path, total_distance, segments = (
        nearest_neighbor_tsp(graph, destinations)
    )

    display_tsp_results(
        tour,
        complete_path,
        total_distance,
        segments
    )
