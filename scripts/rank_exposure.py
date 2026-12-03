
import json
from pathlib import Path

import networkx as nx

from scripts.build_graph import (
    DATASET_PATH,
    build_graph,
    load_records,
)
from scripts.relationship_policy import build_security_projection


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "results" / "reference_ranking.json"

PRIVILEGED_TARGETS = {"40", "68", "69", "70"}


def calculate_exposure_ranking(graph, targets):
    """
    Rank user/group nodes by directed structural proximity
    to selected privileged groups.

    This is a simplified connectivity measure, not proof
    of a feasible attack path.
    """
    candidates = [
        node
        for node, data in graph.nodes(data=True)
        if (
            "User" in data.get("labels", [])
            or "Group" in data.get("labels", [])
        )
        and node not in targets
    ]

    # Reverse graph to efficiently calculate distances
    # from all nodes to each privileged target.
    reversed_graph = graph.reverse(copy=False)

    distances = {}

    for target in targets:
        if target not in graph:
            raise ValueError(f"Missing target: {target}")

        distances[target] = nx.single_source_shortest_path_length(
            reversed_graph,
            target
        )

    ranking = []

    for node in candidates:
        reachable_distances = [
            target_distances[node]
            for target_distances in distances.values()
            if node in target_distances
        ]

        if reachable_distances:
            nearest_distance = min(reachable_distances)
            reachable_targets = len(reachable_distances)

            # Simple, interpretable structural exposure score.
            score = reachable_targets / (1 + nearest_distance)
        else:
            nearest_distance = None
            reachable_targets = 0
            score = 0.0

        ranking.append({
            "node_id": str(node),
            "score": round(score, 6),
            "reachable_targets": reachable_targets,
            "nearest_distance": nearest_distance,
        })

    ranking.sort(
        key=lambda item: (
            -item["score"],
            item["node_id"]
        )
    )

    return ranking


def main():
    complete = build_graph(load_records(DATASET_PATH))
    projection = build_security_projection(complete)

    ranking = calculate_exposure_ranking(
        projection,
        PRIVILEGED_TARGETS
    )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    OUTPUT.write_text(
        json.dumps(ranking, indent=2),
        encoding="utf-8"
    )

    print("=== REFERENCE EXPOSURE RANKING ===")
    print("Candidates:", len(ranking))

    print("\n=== TOP 15 ===")

    for rank, item in enumerate(ranking[:15], start=1):
        print(
            f"{rank:2}. "
            f"Node={item['node_id']} | "
            f"Score={item['score']:.4f} | "
            f"Targets={item['reachable_targets']} | "
            f"Distance={item['nearest_distance']}"
        )

    print("\nSaved:", OUTPUT)


if __name__ == "__main__":
    main()
