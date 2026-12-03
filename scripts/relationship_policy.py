from collections import Counter

import networkx as nx

from scripts.build_graph import (
    DATASET_PATH,
    build_graph,
    load_records,
)


# Simplified experimental relationship policy.
# These edges are not necessarily executable attack steps.

MEMBERSHIP_RELATIONSHIPS = frozenset({
    "MemberOf",
})

PERMISSION_RELATIONSHIPS = frozenset({
    "GenericAll",
    "GenericWrite",
    "WriteDacl",
    "WriteOwner",
    "AdminTo",
    "AddMember",
    "AddSelf",
    "ForceChangePassword",
})

ALLOWED_RELATIONSHIPS = (
    MEMBERSHIP_RELATIONSHIPS
    | PERMISSION_RELATIONSHIPS
)


def build_security_projection(graph):
    """
    Create a directed multigraph containing selected
    security-relevant relationships.

    Preserve all original nodes and edge attributes.
    Do not modify the input graph.
    """
    projection = nx.MultiDiGraph()

    projection.add_nodes_from(
        (node_id, data.copy())
        for node_id, data in graph.nodes(data=True)
    )

    for source, target, key, data in graph.edges(
        keys=True,
        data=True
    ):
        relationship = data.get("relationship")

        if relationship not in ALLOWED_RELATIONSHIPS:
            continue

        projection.add_edge(
            source,
            target,
            key=key,
            **data
        )

    return projection


def relationship_counts(graph):
    """Count relationships by type."""
    return Counter(
        data.get("relationship", "UNKNOWN")
        for _, _, data in graph.edges(data=True)
    )


def main():
    graph = build_graph(load_records(DATASET_PATH))

    projection = build_security_projection(graph)

    original_counts = relationship_counts(graph)
    projected_counts = relationship_counts(projection)

    print("=== SECURITY RELATIONSHIP PROJECTION ===")
    print("Original nodes:", graph.number_of_nodes())
    print("Original edges:", graph.number_of_edges())

    print("\nProjected nodes:", projection.number_of_nodes())
    print("Projected edges:", projection.number_of_edges())

    print("\n=== INCLUDED RELATIONSHIPS ===")

    for relationship in sorted(ALLOWED_RELATIONSHIPS):
        print(
            f"{relationship}: "
            f"{projected_counts.get(relationship, 0)}"
        )

    print("\n=== EXCLUDED RELATIONSHIPS ===")

    for relationship, count in sorted(
        original_counts.items()
    ):
        if relationship not in ALLOWED_RELATIONSHIPS:
            print(f"{relationship}: {count}")

    print("\n=== INTEGRITY CHECKS ===")

    assert (
        projection.number_of_nodes()
        == graph.number_of_nodes()
    )

    assert (
        projection.number_of_edges()
        <= graph.number_of_edges()
    )

    assert all(
        data.get("relationship") in ALLOWED_RELATIONSHIPS
        for _, _, data in projection.edges(data=True)
    )

    print("Node preservation: PASS")
    print("Relationship filtering: PASS")
    print("Original graph unchanged: expected")


if __name__ == "__main__":
    main()
