
import json
from collections import Counter
from pathlib import Path

import networkx as nx

from build_graph import build_graph, load_records, DATASET_PATH


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_ROOT / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def analyze_graph(graph):
    """Calculate structural properties of an AD graph."""

    node_count = graph.number_of_nodes()
    edge_count = graph.number_of_edges()

    weak_components = list(
        nx.weakly_connected_components(graph)
    )

    strong_components = list(
        nx.strongly_connected_components(graph)
    )

    node_types = Counter(
        label
        for _, data in graph.nodes(data=True)
        for label in data.get("labels", [])
        if label != "Base"
    )

    edge_types = Counter(
        data.get("relationship", "UNKNOWN")
        for _, _, data in graph.edges(data=True)
    )

    in_degrees = dict(graph.in_degree())
    out_degrees = dict(graph.out_degree())

    top_in_degree = sorted(
        in_degrees.items(),
        key=lambda item: (-item[1], str(item[0]))
    )[:10]

    top_out_degree = sorted(
        out_degrees.items(),
        key=lambda item: (-item[1], str(item[0]))
    )[:10]

    return {
        "graph_type": type(graph).__name__,
        "nodes": node_count,
        "edges": edge_count,
        "density": nx.density(graph),
        "weakly_connected_components": len(weak_components),
        "strongly_connected_components": len(strong_components),
        "largest_weak_component": max(
            map(len, weak_components), default=0
        ),
        "largest_strong_component": max(
            map(len, strong_components), default=0
        ),
        "node_types": dict(node_types),
        "relationship_types": dict(edge_types),
        "top_in_degree": top_in_degree,
        "top_out_degree": top_out_degree,
    }


def main():
    graph = build_graph(load_records(DATASET_PATH))

    results = analyze_graph(graph)

    output_path = RESULTS_DIR / "graph_statistics.json"

    output_path.write_text(
        json.dumps(results, indent=2),
        encoding="utf-8"
    )

    print("=== COMPLETE AD GRAPH BASELINE ===")
    print(f"Nodes: {results['nodes']}")
    print(f"Edges: {results['edges']}")
    print(f"Density: {results['density']:.6f}")

    print(
        "Weakly connected components:",
        results["weakly_connected_components"]
    )

    print(
        "Strongly connected components:",
        results["strongly_connected_components"]
    )

    print(
        "Largest weak component:",
        results["largest_weak_component"]
    )

    print(
        "Largest strong component:",
        results["largest_strong_component"]
    )

    print("\n=== TOP 10 IN-DEGREE NODES ===")
    for node_id, degree in results["top_in_degree"]:
        print(f"{node_id}: {degree}")

    print("\n=== TOP 10 OUT-DEGREE NODES ===")
    for node_id, degree in results["top_out_degree"]:
        print(f"{node_id}: {degree}")

    print(f"\nResults saved: {output_path}")


if __name__ == "__main__":
    main()
