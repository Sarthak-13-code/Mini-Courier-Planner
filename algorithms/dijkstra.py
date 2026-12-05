import heapq
from data_loader import load_roads, DEPOT


# Dijkstra's shortest path algorithm
def dijkstra(graph, source):

    distances = {
        node: float("inf")
        for node in graph
    }

    previous = {
        node: None
        for node in graph
    }

    distances[source] = 0

    priority_queue = [(0, source)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(
            priority_queue
        )

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:

            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance

                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    return distances, previous


# Reconstruct the shortest path
def reconstruct_path(previous, source, destination):

    path = []
    current = destination

    while current is not None:

        path.append(current)

        if current == source:
            return path[::-1]

        current = previous[current]

    return []


# Display shortest path results
def display_dijkstra_results(graph, source):

    distances, previous = dijkstra(graph, source)

    print("\n" + "=" * 75)
    print("              DIJKSTRA'S SHORTEST PATH ALGORITHM")
    print("=" * 75)

    print("Starting location:", source)
    print("Total locations:", len(graph))

    print("\nSHORTEST PATH RESULTS")
    print("-" * 75)

    print(f"{'Destination':<15}{'Distance':<15}{'Shortest Path'}")

    print("-" * 75)

    for destination in sorted(graph):

        path = reconstruct_path(
            previous,
            source,
            destination
        )

        distance = distances[destination]

        if distance == float("inf"):
            distance_text = "Unreachable"
        else:
            distance_text = f"{distance:g} km"

        path_text = " -> ".join(path) if path else "No path"

        print(
            f"{destination:<15}"
            f"{distance_text:<15}"
            f"{path_text}"
        )

    print("-" * 75)

    print("\nAlgorithm: Dijkstra's Algorithm")
    print("Approach: Greedy Algorithm")
    print("Data Structure: Min Priority Queue")
    print("Time Complexity: O((V + E) log V)")
    print("Auxiliary Space: O(V + E)")
    print("V = Number of vertices")
    print("E = Number of edges")

    print("\nDijkstra's algorithm completed successfully!")


if __name__ == "__main__":

    graph = load_roads()

    display_dijkstra_results(graph, DEPOT)
