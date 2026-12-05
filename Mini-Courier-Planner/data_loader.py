import csv
import math
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

VEHICLE_CAPACITY = 20
DEPOT = "Warehouse"


@dataclass
class Parcel:
    parcel_id: str
    weight: int
    value: int
    deadline: int
    destination: str


# Load parcel data from CSV
def load_parcels(file_path=DATA_DIR / "parcels.csv"):
    parcels = []
    seen_ids = set()

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            parcel = Parcel(
                parcel_id=row["parcel_id"].strip(),
                weight=int(row["weight"]),
                value=int(row["value"]),
                deadline=int(row["deadline"]),
                destination=row["destination"].strip()
            )

            if not parcel.parcel_id or not parcel.destination:
                raise ValueError("Parcel ID and destination cannot be empty.")

            if parcel.parcel_id in seen_ids:
                raise ValueError("Duplicate parcel ID found.")

            if parcel.weight <= 0:
                raise ValueError("Parcel weight must be positive.")

            if parcel.value < 0 or parcel.deadline < 0:
                raise ValueError("Value and deadline cannot be negative.")

            seen_ids.add(parcel.parcel_id)
            parcels.append(parcel)

    return parcels


# Load roads and construct an undirected weighted graph
def load_roads(file_path=DATA_DIR / "roads.csv"):
    graph = {}

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            source = row["source"].strip()
            destination = row["destination"].strip()
            distance = float(row["distance"])

            if not source or not destination:
                raise ValueError("Road locations cannot be empty.")

            if not math.isfinite(distance) or distance <= 0:
                raise ValueError("Road distance must be finite and positive.")

            graph.setdefault(source, [])
            graph.setdefault(destination, [])

            graph[source].append((destination, distance))
            graph[destination].append((source, distance))

    return graph


# Display parcel information
def display_parcels(parcels):
    print("\n" + "=" * 65)
    print("                    PARCEL DATASET")
    print("=" * 65)

    print(f"{'ID':<10}{'Weight':<12}{'Value':<12}"
          f"{'Deadline':<15}{'Destination':<15}")

    print("-" * 65)

    for p in parcels:
        print(f"{p.parcel_id:<10}{p.weight:<12}{p.value:<12}"
              f"{p.deadline:<15}{p.destination:<15}")

    print("-" * 65)
    print("Total parcels:", len(parcels))
    print("Total parcel weight:", sum(p.weight for p in parcels), "kg")
    print("Total delivery value:", sum(p.value for p in parcels))
    print("Vehicle capacity:", VEHICLE_CAPACITY, "kg")


# Display weighted adjacency list
def display_graph(graph):
    print("\n" + "=" * 65)
    print("              WEIGHTED ROAD NETWORK")
    print("=" * 65)

    for node, neighbors in graph.items():
        connections = ", ".join(
            f"{neighbor} ({distance:g} km)"
            for neighbor, distance in neighbors
        )

        print(f"{node:<12} -> {connections}")

    print("-" * 65)
    print("Total locations:", len(graph))
    print("Total roads:", sum(len(v) for v in graph.values()) // 2)
    print("Starting depot:", DEPOT)


# Validate parcel destinations
def validate_destinations(parcels, graph):
    if DEPOT not in graph:
        raise ValueError("Warehouse is missing from the road network.")

    for parcel in parcels:
        if parcel.destination not in graph:
            raise ValueError(
                f"Invalid destination for {parcel.parcel_id}"
            )


# Test the data loader independently
if __name__ == "__main__":
    parcels = load_parcels()
    graph = load_roads()

    validate_destinations(parcels, graph)

    display_parcels(parcels)
    display_graph(graph)

    print("\nData validation successful!")
