import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SCREENSHOTS_DIR = BASE_DIR / "screenshots"


def generate_workflow():

    fig, ax = plt.subplots(figsize=(10, 13))

    steps = [
        ("INPUT DATA",
         "Parcel dataset, road network and vehicle capacity",
         "#475569"),

        ("DATA LOADING AND VALIDATION",
         "Read CSV files and construct weighted graph",
         "#475569"),

        ("MERGE SORT",
         "Sort parcels by deadline and delivery value",
         "#2563eb"),

        ("0/1 KNAPSACK",
         "Select parcels with maximum total value",
         "#7c3aed"),

        ("DIJKSTRA'S ALGORITHM",
         "Calculate shortest paths between delivery locations",
         "#0e7490"),

        ("NEAREST NEIGHBOR TSP",
         "Construct an approximate closed delivery tour",
         "#15803d"),

        ("FINAL DELIVERY PLAN",
         "Selected parcels, delivery route and total distance",
         "#166534")
    ]

    for i, (title, description, color) in enumerate(steps):

        y = 6 - i

        ax.text(
            0.5, y,
            title + "\n\n" + description,
            ha="center",
            va="center",
            fontsize=12,
            color="white",
            bbox=dict(
                boxstyle="round,pad=0.8",
                facecolor=color,
                edgecolor=color
            )
        )

        if i < len(steps) - 1:
            ax.annotate(
                "",
                xy=(0.5, y - 0.65),
                xytext=(0.5, y - 0.35),
                arrowprops=dict(
                    arrowstyle="->",
                    color="#64748b",
                    lw=2
                )
            )

    ax.set_xlim(0, 1)
    ax.set_ylim(-0.6, 6.6)
    ax.axis("off")

    fig.suptitle(
        "Mini-Courier Planner\nSystem Workflow",
        fontsize=22,
        fontweight="bold",
        y=0.97
    )

    fig.subplots_adjust(
        top=0.88,
        bottom=0.05
    )

    SCREENSHOTS_DIR.mkdir(exist_ok=True)

    output_path = SCREENSHOTS_DIR / "04_system_workflow.png"

    fig.savefig(
        output_path,
        dpi=300,
        facecolor="white"
    )

    print("System workflow generated successfully!")
    print("Saved to:", output_path)

    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    generate_workflow()
