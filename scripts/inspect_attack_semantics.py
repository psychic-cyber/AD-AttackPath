
from collections import Counter, defaultdict

from build_graph import DATASET_PATH, build_graph, load_records


def main():
    graph = build_graph(load_records(DATASET_PATH))

    relationships = defaultdict(Counter)

    for source, target, data in graph.edges(data=True):
        relation = data.get("relationship", "UNKNOWN")

        source_labels = tuple(
            sorted(
                label
                for label in graph.nodes[source].get("labels", [])
                if label != "Base"
            )
        )

        target_labels = tuple(
            sorted(
                label
                for label in graph.nodes[target].get("labels", [])
                if label != "Base"
            )
        )

        relationships[relation][
            (source_labels, target_labels)
        ] += 1

    print("=== AD RELATIONSHIP SEMANTICS AUDIT ===")

    for relation in sorted(relationships):
        print(f"\n{relation}")

        for (source_labels, target_labels), count in (
            relationships[relation].most_common()
        ):
            print(
                f"  {source_labels} -> {target_labels}: {count}"
            )


if __name__ == "__main__":
    main()
