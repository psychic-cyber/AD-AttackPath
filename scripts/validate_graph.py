
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets/raw/adsynth_vul_1k_seed1.json"

nodes = {}
edges = []
duplicate_ids = []
missing_endpoints = []

with DATASET.open(encoding="utf-8") as file:
    for line_number, line in enumerate(file, 1):
        if not line.strip():
            continue

        record = json.loads(line)

        if record["type"] == "node":
            node_id = str(record["id"])

            if node_id in nodes:
                duplicate_ids.append(node_id)

            nodes[node_id] = record

        elif record["type"] == "relationship":
            edges.append(record)

for edge in edges:
    source = str(edge["start"]["id"])
    target = str(edge["end"]["id"])

    if source not in nodes or target not in nodes:
        missing_endpoints.append(
            (edge["id"], source, target)
        )

label_combinations = Counter(
    tuple(sorted(node.get("labels", [])))
    for node in nodes.values()
)

print("=== GRAPH INTEGRITY REPORT ===")
print("Unique nodes:", len(nodes))
print("Relationships:", len(edges))
print("Duplicate node IDs:", len(duplicate_ids))
print("Relationships with missing endpoints:", len(missing_endpoints))

print("\n=== NODE LABEL COMBINATIONS ===")
for labels, count in label_combinations.most_common():
    print(f"{labels}: {count}")

if missing_endpoints:
    print("\nSample missing endpoints:")
    for item in missing_endpoints[:10]:
        print(item)

if duplicate_ids or missing_endpoints:
    print("\nSTATUS: VALIDATION ISSUES FOUND")
else:
    print("\nSTATUS: BASIC GRAPH INTEGRITY PASSED")
