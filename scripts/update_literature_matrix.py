
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "literature" / "literature_matrix.csv"

NEW_PAPERS = [

    {
        "ID": "P06",
        "Paper title": (
            "Progressive attack graph: a technique for "
            "scalable and adaptive attack graph generation"
        ),
        "Authors": "Palma; Cicimurri; Angelini",
        "Year": "2025",
        "Venue": "International Journal of Information Security",
        "Research problem": (
            "Scalable attack graph generation and "
            "analysis using partial graphs"
        ),
        "Method": (
            "StatAG progressive sampling and statistical "
            "stability; SteerAG ML-guided generation"
        ),
        "Data / evaluation": (
            "Quantitative experiments and a realistic "
            "network case study"
        ),
        "Supported finding": (
            "Progressive attack graph generation supports "
            "earlier analysis with statistical quality measures"
        ),
        "Scope / caveat (not claimed author limitation)": (
            "Partial graph generation differs from random "
            "missing AD relationship observations"
        ),
        "Relevance to SEC511": (
            "Directly related partial-graph methodology; "
            "compare uncertainty and ranking stability"
        ),
        "Verification depth": (
            "Publisher full text inspected; "
            "detailed evaluation review pending"
        ),
        "Source URL": (
            "https://doi.org/10.1007/s10207-025-01125-w"
        ),
    },

    {
        "ID": "P07",
        "Paper title": "Attribute evaluation on attack trees with incomplete information",
        "Authors": "Buldas; Gadyatskaya; Lenin; Mauw; Trujillo-Rasua",
        "Year": "2020",
        "Venue": "Computers & Security",
        "Research problem": "Incomplete attack-tree information",
        "Method": "Quantitative evaluation under incomplete information",
        "Data / evaluation": "Security case study; details pending verification",
        "Supported finding": "Investigates attack-tree evaluation with incomplete information",
        "Scope / caveat (not claimed author limitation)": "Attack trees differ from Active Directory relationship graphs",
        "Relevance to SEC511": "Background on incomplete security-model information",
        "Verification depth": "Bibliographic and full-text verification pending",
        "Source URL": "https://doi.org/10.1016/j.cose.2019.101630",
    },
    {
        "ID": "P08",
        "Paper title": "Attack graph analysis: An explanatory guide",
        "Authors": "Full author list pending verification",
        "Year": "2023",
        "Venue": "Computers & Security",
        "Research problem": "Attack graph analysis fundamentals",
        "Method": "Literature-based explanatory review",
        "Data / evaluation": "Literature review; details pending verification",
        "Supported finding": "Discusses attack-graph analysis concepts",
        "Scope / caveat (not claimed author limitation)": "Not direct evidence of AD missing-edge ranking robustness",
        "Relevance to SEC511": "Background for graph representation and analysis",
        "Verification depth": "Bibliographic and full-text verification pending",
        "Source URL": "https://doi.org/10.1016/j.cose.2022.103081",
    },
]


def main():
    with CSV_PATH.open(
        "r", encoding="utf-8", newline=""
    ) as file:
        reader = csv.DictReader(file)
        fields = reader.fieldnames
        rows = list(reader)

    if fields is None:
        raise ValueError("CSV header missing")

    existing_ids = {row["ID"] for row in rows}

    for paper in NEW_PAPERS:
        if paper["ID"] in existing_ids:
            print(f"{paper['ID']} already exists — skipped")
            continue

        if set(paper) != set(fields):
            raise ValueError(
                f"Column mismatch for {paper['ID']}"
            )

        rows.append(paper)
        existing_ids.add(paper["ID"])
        print(f"Added: {paper['ID']}")

    with CSV_PATH.open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fields,
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)

    print("\n=== LITERATURE MATRIX ===")
    print("Total papers:", len(rows))
    print("Paper IDs:", [row["ID"] for row in rows])


if __name__ == "__main__":
    main()
