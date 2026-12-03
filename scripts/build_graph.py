
import json
from collections import Counter
from pathlib import Path

import networkx as nx

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = (
    PROJECT_ROOT
    / "datasets/raw/adsynth_vul_1k_seed1.json"
)


def load_records(path: Path):
    """Load ADSynth's newline-delimited JSON records."""
    records = []

    with path.open(encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"Invalid JSON at line {line_number}"
                ) from exc

    return records


def extract_id(value):
    """Extract an ID from an endpoint reference."""
    if isinstance(value, dict):
        return value["id"]
    return value


def build_graph(records):
    """Construct a directed multigraph from ADSynth records."""
    graph = nx.MultiDiGraph()

    nodes = []
    relationships = []

    for record in records:
        if record.get("type") == "node":
            nodes.append(record)
        elif "start" in record and "end" in record:
            relationships.append(record)

    for node in nodes:
        node_id = node["id"]

        if node_id in graph:
            raise ValueError(f"Duplicate node ID: {node_id}")

        graph.add_node(
            node_id,
            labels=node.get("labels", []),
            properties=node.get("properties", {}),
        )

    for relationship in relationships:
        source = extract_id(relationship["start"])
        target = extract_id(relationship["end"])

        if source not in graph or target not in graph:
            raise ValueError(
                f"Missing endpoint: {source} -> {target}"
            )

        graph.add_edge(
            source,
            target,
            relationship=relationship.get("label"),
            properties=relationship.get("properties", {}),
        )

    return graph


def main():
    records = load_records(DATASET_PATH)
    graph = build_graph(records)

    node_types = Counter(
        label
        for _, attributes in graph.nodes(data=True)
        for label in attributes["labels"]
        if label != "Base"
    )

    edge_types = Counter(
        attributes["relationship"]
        for _, _, attributes in graph.edges(data=True)
    )

    print("=== ADSYNTH DIRECTED GRAPH ===")
    print(f"Nodes: {graph.number_of_nodes()}")
    print(f"Edges: {graph.number_of_edges()}")
    print(f"Graph type: {type(graph).__name__}")

    print("\n=== NODE LABELS ===")
    for label, count in node_types.most_common():
        print(f"{label}: {count}")

    print("\n=== RELATIONSHIP TYPES ===")
    for relationship, count in edge_types.most_common():
        print(f"{relationship}: {count}")


if __name__ == "__main__":
    main()
