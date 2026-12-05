import matplotlib.pyplot as plt
import networkx as nx
from pathlib import Path
from data_loader import load_roads, DEPOT

BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"


def draw_road_network(graph):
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

    node_colors = [
        "#16a34a" if node == DEPOT else "#2563eb"
        for node in G.nodes()
    ]

    node_sizes = [
        5000 if node == DEPOT else 2800
        for node in G.nodes()
    ]

    fig, ax = plt.subplots(figsize=(12, 10))

    nx.draw_networkx_edges(
        G, positions,
        width=2,
        edge_color="#64748b",
        ax=ax
    )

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

    fig.suptitle(
        "Mini-Courier Planner\nWeighted Road Network",
        fontsize=19,
        fontweight="bold",
        y=0.96
    )

    fig.text(
        0.5, 0.045,
        f"{G.number_of_nodes()} Locations | "
        f"{G.number_of_edges()} Roads | "
        "Undirected Weighted Graph",
        ha="center",
        fontsize=12
    )

    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 5.3)
    ax.axis("off")

    fig.subplots_adjust(
        left=0.05,
        right=0.95,
        top=0.86,
        bottom=0.10
    )

    RESULTS_DIR.mkdir(exist_ok=True)

    output_path = RESULTS_DIR / "road_network.png"

    fig.savefig(
        output_path,
        dpi=300,
        facecolor="white"
    )

    print("Road network visualization generated successfully!")
    print("Saved to:", output_path)

    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    graph = load_roads()
    draw_road_network(graph)
