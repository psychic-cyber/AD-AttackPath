
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET = (
    PROJECT_ROOT
    / "datasets"
    / "raw"
    / "adsynth_vul_1k_seed1.json"
)

nodes = []
relationships = []

with DATASET.open("r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        line = line.strip()

        if not line:
            continue

        try:
            record = json.loads(line)
        except json.JSONDecodeError as error:
            raise ValueError(
                f"Invalid JSON on line {line_number}: {error}"
            ) from error

        if not isinstance(record, dict):
            raise ValueError(
                f"Expected JSON object on line {line_number}"
            )

        record_type = record.get("type")

        if record_type == "node":
            nodes.append(record)

        elif record_type == "relationship":
            relationships.append(record)

        else:
            raise ValueError(
                f"Unknown record type {record_type!r} "
                f"on line {line_number}"
            )


node_types = Counter()
relationship_types = Counter()

for node in nodes:
    labels = node.get("labels", [])

    # ADSynth often includes "Base" as a generic label.
    specific_labels = [
        label for label in labels
        if label != "Base"
    ]

    for label in specific_labels:
        node_types[label] += 1

for relationship in relationships:
    label = relationship.get("label", "UNKNOWN")
    relationship_types[label] += 1


print("=== ADSYNTH GRAPH INSPECTION ===")
print(f"Dataset: {DATASET.name}")
print(f"Total nodes: {len(nodes)}")
print(f"Total relationships: {len(relationships)}")

print("\n=== NODE TYPES ===")
for label, count in node_types.most_common():
    print(f"{label}: {count}")

print("\n=== RELATIONSHIP TYPES ===")
for label, count in relationship_types.most_common():
    print(f"{label}: {count}")

if nodes:
    print("\n=== SAMPLE NODE STRUCTURE ===")
    print("Keys:", list(nodes[0].keys()))
    print("Labels:", nodes[0].get("labels"))

if relationships:
    print("\n=== SAMPLE RELATIONSHIP STRUCTURE ===")
    print("Keys:", list(relationships[0].keys()))
    print("Label:", relationships[0].get("label"))
    print("Start keys:", list(relationships[0].get("start", {}).keys()))
    print("End keys:", list(relationships[0].get("end", {}).keys()))
