
from pathlib import Path
from collections import Counter

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.lines import Line2D

from build_graph import DATASET_PATH, build_graph, load_records


ROOT = Path(__file__).resolve().parents[1]
FIGURES_DIR = ROOT / "results" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT = FIGURES_DIR / "ad_subgraph.png"

# Visualization only: not a validated attack-path policy.
RELATIONSHIP_TYPES = {
    "MemberOf",
    "GenericAll",
    "GenericWrite",
    "WriteDacl",
    "WriteOwner",
    "AdminTo",
    "AddMember",
    "ForceChangePassword",
}

COLORS = {
    "User": "#3B82F6",
    "Group": "#F59E0B",
    "Computer": "#10B981",
    "OU": "#8B5CF6",
    "Domain": "#EF4444",
    "Other": "#94A3B8",
}


def node_category(labels):
    """Assign one display category to a node."""
    for category in [
        "User", "Group", "Computer", "OU", "Domain"
    ]:
        if category in labels:
            return category
    return "Other"


def main():
    graph = build_graph(load_records(DATASET_PATH))

    # Use a reproducible selection of security-relevant edges.
    eligible_edges = [
        (u, v, key, data)
        for u, v, key, data in graph.edges(
            keys=True, data=True
        )
        if data.get("relationship") in RELATIONSHIP_TYPES
    ]

    # Select the highest-degree eligible node as a focal point.
    degree_counts = Counter()

    for u, v, _, _ in eligible_edges:
        degree_counts[u] += 1
        degree_counts[v] += 1

    if not degree_counts:
        raise RuntimeError(
            "No eligible relationships found."
        )

    focal_node = sorted(
        degree_counts,
        key=lambda node: (
            -degree_counts[node],
            str(node)
        )
    )[0]

    # Build a local neighborhood around the focal node.
    selected_edges = [
        (u, v, key, data)
        for u, v, key, data in eligible_edges
        if u == focal_node or v == focal_node
    ]

    # Keep the diagram readable.
    selected_edges = sorted(
        selected_edges,
        key=lambda item: (
            str(item[0]),
            str(item[1]),
            str(item[3].get("relationship"))
        )
    )[:24]

    subgraph = nx.MultiDiGraph()
    subgraph.add_node(
        focal_node,
        **graph.nodes[focal_node]
    )

    for u, v, key, data in selected_edges:
        subgraph.add_node(u, **graph.nodes[u])
        subgraph.add_node(v, **graph.nodes[v])
        subgraph.add_edge(u, v, key=key, **data)

    positions = nx.spring_layout(
        subgraph,
        seed=42,
        iterations=100
    )

    categories = {
        node: node_category(data.get("labels", []))
        for node, data in subgraph.nodes(data=True)
    }

    node_colors = [
        COLORS[categories[node]]
        for node in subgraph.nodes()
    ]

    node_sizes = [
        850 if node == focal_node else 420
        for node in subgraph.nodes()
    ]

    fig, ax = plt.subplots(figsize=(13, 9))

    nx.draw_networkx_nodes(
        subgraph,
        positions,
        node_color=node_colors,
        node_size=node_sizes,
        edgecolors="white",
        linewidths=1.2,
        ax=ax
    )

    nx.draw_networkx_edges(
        subgraph,
        positions,
        arrows=True,
        arrowstyle="-|>",
        arrowsize=13,
        edge_color="#64748B",
        alpha=0.65,
        connectionstyle="arc3,rad=0.08",
        ax=ax
    )

    labels = {
        node: f"{categories[node]}\n{node}"
        for node in subgraph.nodes()
    }

    nx.draw_networkx_labels(
        subgraph,
        positions,
        labels=labels,
        font_size=7,
        font_weight="medium",
        ax=ax
    )

    legend = [
        Line2D(
            [0], [0],
            marker="o",
            color="w",
            markerfacecolor=color,
            markeredgecolor="white",
            markersize=10,
            label=category
        )
        for category, color in COLORS.items()
        if category in categories.values()
    ]

    ax.legend(
        handles=legend,
        loc="upper left",
        frameon=False
    )

    ax.set_title(
        "ADSynth Active Directory Relationship Subgraph\n"
        f"Focal node: {focal_node} | "
        f"Nodes: {subgraph.number_of_nodes()} | "
        f"Edges: {subgraph.number_of_edges()}",
        fontsize=14,
        fontweight="bold"
    )

    ax.text(
        0.5, -0.02,
        "Selected local neighborhood; "
        "not an independently validated exploitation path.",
        transform=ax.transAxes,
        ha="center",
        fontsize=9
    )

    ax.axis("off")
    fig.tight_layout()

    fig.savefig(
        OUTPUT,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("=== AD GRAPH VISUALIZATION ===")
    print("Complete nodes:", graph.number_of_nodes())
    print("Complete edges:", graph.number_of_edges())
    print("Focal node:", focal_node)
    print("Displayed nodes:", subgraph.number_of_nodes())
    print("Displayed edges:", subgraph.number_of_edges())
    print("Saved figure:", OUTPUT)


if __name__ == "__main__":
    main()
