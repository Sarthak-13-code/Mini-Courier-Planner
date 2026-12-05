import unittest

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


class TestMergeSort(unittest.TestCase):

    def test_parcel_order(self):
        parcels = load_parcels()
        result = merge_sort(parcels)

        expected = [
            "P002", "P009", "P004", "P005", "P001",
            "P007", "P003", "P008", "P006", "P010"
        ]

        self.assertEqual(
            [p.parcel_id for p in result],
            expected
        )

    def test_empty_list(self):
        self.assertEqual(merge_sort([]), [])

    def test_single_parcel(self):
        parcels = load_parcels()[:1]
        self.assertEqual(merge_sort(parcels), parcels)


class TestKnapsack(unittest.TestCase):

    def test_maximum_delivery_value(self):
        parcels = merge_sort(load_parcels())

        selected, value, dp = knapsack(
            parcels, VEHICLE_CAPACITY
        )

        self.assertEqual(value, 335)

    def test_capacity_constraint(self):
        parcels = merge_sort(load_parcels())

        selected, value, dp = knapsack(
            parcels, VEHICLE_CAPACITY
        )

        total_weight = sum(p.weight for p in selected)

        self.assertLessEqual(
            total_weight, VEHICLE_CAPACITY
        )

        self.assertEqual(total_weight, 20)

    def test_zero_capacity(self):
        selected, value, dp = knapsack(
            load_parcels(), 0
        )

        self.assertEqual(value, 0)
        self.assertEqual(selected, [])

    def test_empty_parcels(self):
        selected, value, dp = knapsack([], 20)

        self.assertEqual(value, 0)
        self.assertEqual(selected, [])


class TestDijkstra(unittest.TestCase):

    def test_shortest_distances(self):
        graph = load_roads()

        distances, previous = dijkstra(graph, DEPOT)

        expected = {
            "Warehouse": 0,
            "A": 4,
            "B": 6,
            "C": 9,
            "D": 9,
            "E": 12,
            "F": 14,
            "G": 17
        }

        self.assertEqual(distances, expected)

    def test_path_reconstruction(self):
        graph = load_roads()

        distances, previous = dijkstra(graph, DEPOT)

        path = reconstruct_path(
            previous, DEPOT, "G"
        )

        self.assertEqual(
            path, ["Warehouse", "A", "D", "G"]
        )

    def test_source_distance(self):
        distances, previous = dijkstra(
            load_roads(), DEPOT
        )

        self.assertEqual(distances[DEPOT], 0)

    def test_disconnected_graph(self):
        graph = {
            "A": [("B", 5)],
            "B": [("A", 5)],
            "C": []
        }

        distances, previous = dijkstra(graph, "A")

        self.assertEqual(distances["C"], float("inf"))

        self.assertEqual(
            reconstruct_path(previous, "A", "C"),
            []
        )


class TestTSP(unittest.TestCase):

    def setUp(self):
        self.graph = load_roads()

        self.destinations = {
            "A", "B", "C", "D", "E", "G"
        }

    def test_total_distance(self):
        tour, path, distance, segments = (
            nearest_neighbor_tsp(
                self.graph, self.destinations
            )
        )

        self.assertEqual(distance, 41)

    def test_closed_tour(self):
        tour, path, distance, segments = (
            nearest_neighbor_tsp(
                self.graph, self.destinations
            )
        )

        self.assertEqual(tour[0], DEPOT)
        self.assertEqual(tour[-1], DEPOT)

    def test_all_destinations_visited(self):
        tour, path, distance, segments = (
            nearest_neighbor_tsp(
                self.graph, self.destinations
            )
        )

        self.assertEqual(
            set(tour) - {DEPOT},
            self.destinations
        )

    def test_empty_destinations(self):
        tour, path, distance, segments = (
            nearest_neighbor_tsp(self.graph, set())
        )

        self.assertEqual(tour, [DEPOT])
        self.assertEqual(distance, 0)

    def test_single_destination(self):
        tour, path, distance, segments = (
            nearest_neighbor_tsp(self.graph, {"A"})
        )

        self.assertEqual(
            tour, [DEPOT, "A", DEPOT]
        )

        self.assertEqual(distance, 8)

    def test_complete_road_path_distance(self):
        tour, path, distance, segments = (
            nearest_neighbor_tsp(
                self.graph, self.destinations
            )
        )

        calculated_distance = 0

        for source, destination in zip(path, path[1:]):

            neighbors = dict(self.graph[source])

            self.assertIn(destination, neighbors)

            calculated_distance += neighbors[destination]

        self.assertEqual(
            calculated_distance, distance
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
