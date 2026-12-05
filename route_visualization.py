import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.lines import Line2D
from pathlib import Path

from data_loader import (
    load_parcels,
    load_roads,
    DEPOT,
    VEHICLE_CAPACITY
)

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.tsp import nearest_neighbor_tsp


BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"


def draw_delivery_route(graph, selected, tour,
                        total_distance, segments):

    G = nx.Graph()

    for source, neighbors in graph.items():
        for destination, distance in neighbors:
            G.add_edge(source, destination, weight=distance)

    positions = {
        "Warehouse": (0, 4),
        "A": (-2, 2),
        "B": (0, 2),
        "C": (2, 2),
        "D": (-2, 0),
        "E": (0, 0),
        "F": (2, 0),
        "G": (0, -2)
    }

    destinations = {p.destination for p in selected}

    node_colors = []

    for node in G.nodes():

        if node == DEPOT:
            node_colors.append("#16a34a")

        elif node in destinations:
            node_colors.append("#2563eb")

        else:
            node_colors.append("#94a3b8")

    node_sizes = [
        5000 if node == DEPOT else 2800
        for node in G.nodes()
    ]

    outbound_edges = []
    return_edges = []

    for source, destination, distance, path in segments:

        edges = list(zip(path, path[1:]))

        if destination == DEPOT:
            return_edges.extend(edges)
        else:
            outbound_edges.extend(edges)

    fig, ax = plt.subplots(figsize=(12, 10))

    # Draw original road network
    nx.draw_networkx_edges(
        G, positions,
        edge_color="#cbd5e1",
        width=1.8,
        ax=ax
    )

    # Highlight outbound delivery roads
    nx.draw_networkx_edges(
        G, positions,
        edgelist=outbound_edges,
        edge_color="#16a34a",
        width=4.5,
        ax=ax
    )

    # Highlight return journey
    nx.draw_networkx_edges(
        G, positions,
        edgelist=return_edges,
        edge_color="#ea580c",
        width=2.8,
        style="dashed",
        ax=ax
    )

    # Draw locations
    nx.draw_networkx_nodes(
        G, positions,
        node_color=node_colors,
        node_size=node_sizes,
        ax=ax
    )

    nx.draw_networkx_labels(
        G, positions,
        font_color="white",
        font_weight="bold",
        font_size=11,
        ax=ax
    )

    # Display road distances
    edge_labels = {
        (u, v): f"{d['weight']:g} km"
        for u, v, d in G.edges(data=True)
    }

    nx.draw_networkx_edge_labels(
        G, positions,
        edge_labels=edge_labels,
        font_size=10,
        rotate=False,
        ax=ax
    )

    # Display delivery sequence
    for order, node in enumerate(tour[1:-1], start=1):

        x, y = positions[node]

        ax.annotate(
            str(order),
            xy=(x, y),
            xytext=(25, 25),
            textcoords="offset points",
            ha="center",
            va="center",
            fontsize=10,
            fontweight="bold",
            color="white",
            bbox=dict(
                boxstyle="circle,pad=0.35",
                facecolor="#1e293b",
                edgecolor="white"
            )
        )

    # Legend
    legend_items = [

        Line2D(
            [0], [0],
            color="#16a34a",
            lw=4.5,
            label="Outbound delivery"
        ),

        Line2D(
            [0], [0],
            color="#ea580c",
            lw=2.8,
            linestyle="--",
            label="Return journey"
        ),

        Line2D(
            [0], [0],
            color="#cbd5e1",
            lw=2,
            label="Unused road"
        )
    ]

    fig.legend(
        handles=legend_items,
        loc="lower center",
        bbox_to_anchor=(0.5, 0.075),
        ncol=3,
        frameon=False,
        fontsize=11
    )

    fig.suptitle(
        "Mini-Courier Planner\n"
        "Nearest Neighbor Delivery Route",
        fontsize=19,
        fontweight="bold",
        y=0.96
    )

    total_weight = sum(p.weight for p in selected)
    total_value = sum(p.value for p in selected)

    fig.text(
        0.5, 0.045,
        f"Distance: {total_distance:g} km | "
        f"Loaded Weight: {total_weight} kg | "
        f"Delivery Value: {total_value}",
        ha="center",
        fontsize=12,
        fontweight="bold"
    )

    fig.text(
        0.5, 0.018,
        " -> ".join(tour),
        ha="center",
        fontsize=10
    )

    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 5.3)
    ax.axis("off")

    fig.subplots_adjust(
        left=0.05,
        right=0.95,
        top=0.86,
        bottom=0.16
    )

    RESULTS_DIR.mkdir(exist_ok=True)

    output_path = RESULTS_DIR / "delivery_route.png"

    fig.savefig(
        output_path,
        dpi=300,
        facecolor="white"
    )

    print("Delivery route visualization generated successfully!")
    print("Saved to:", output_path)
    print(f"Total delivery distance: {total_distance:g} km")

    plt.show()
    plt.close(fig)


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

    draw_delivery_route(
        graph,
        selected,
        tour,
        total_distance,
        segments
    )
