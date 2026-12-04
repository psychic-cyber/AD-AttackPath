
import re
from collections import Counter

from scripts.build_graph import (
    DATASET_PATH,
    build_graph,
    load_records,
)


# Known privileged Active Directory groups and their RIDs.
PRIVILEGED_GROUPS = {
    "DOMAIN ADMINS": "512",
    "ENTERPRISE ADMINS": "519",
    "SCHEMA ADMINS": "518",
    "ADMINISTRATORS": "544",
}

# ADSynth may prefix a SID with the domain name.
# Example: TESTLAB.LOCALE-S-1-5-32-544
SID_PATTERN = re.compile(
    r"(?:^|.*-)(S-1-(?:\d+-)+\d+)$"
)


def normalize_name(value):
    """Normalize AD object names for comparison."""
    if value is None:
        return ""

    return str(value).strip().upper()


def extract_sid(object_id):
    """
    Extract a Windows SID from an ADSynth object identifier.

    Supports:
        S-1-5-32-544
        TESTLAB.LOCALE-S-1-5-32-544
        S-1-5-21-111-222-333-512

    Returns:
        Normalized SID string or None.
    """
    if not isinstance(object_id, str):
        return None

    match = SID_PATTERN.fullmatch(object_id.strip())

    if not match:
        return None

    return match.group(1)


def extract_rid(object_id):
    """Extract the final RID component from a normalized SID."""
    sid = extract_sid(object_id)

    if sid is None:
        return None

    return sid.rsplit("-", 1)[-1]


def verify_privileged_sid(group_name, object_id):
    """
    Verify the expected SID pattern for a privileged group.

    This checks identifier structure, not actual privileges.
    """
    sid = extract_sid(object_id)

    if sid is None:
        return False

    expected_rid = PRIVILEGED_GROUPS.get(group_name)

    if expected_rid is None:
        return False

    if group_name == "ADMINISTRATORS":
        return sid == "S-1-5-32-544"

    # Domain-specific privileged groups use domain SIDs.
    domain_sid_pattern = re.compile(
        r"S-1-5-21-\d+-\d+-\d+-"
        + re.escape(expected_rid)
        + r"$"
    )

    return bool(domain_sid_pattern.fullmatch(sid))


def discover_privileged_groups(graph):
    """Identify privileged group candidates by normalized name."""
    candidates = []

    for node_id, data in graph.nodes(data=True):
        labels = data.get("labels", [])

        if "Group" not in labels:
            continue

        properties = data.get("properties", {})

        full_name = normalize_name(
            properties.get("name", "")
        )

        short_name = full_name.split("@")[0]

        if "\\" in short_name:
            short_name = short_name.rsplit("\\", 1)[-1]

        if short_name not in PRIVILEGED_GROUPS:
            continue

        candidates.append({
            "id": str(node_id),
            "name": properties.get("name"),
            "short_name": short_name,
            "labels": labels,
            "properties": properties,
        })

    return sorted(
        candidates,
        key=lambda item: item["short_name"]
    )


def main():
    graph = build_graph(load_records(DATASET_PATH))

    print("=== AD PRIVILEGED TARGET DISCOVERY ===")
    print("Total nodes:", graph.number_of_nodes())

    # --------------------------------------------------
    # STEP 1: Inspect node property schema
    # --------------------------------------------------

    print("\n=== NODE PROPERTY SCHEMA ===")

    property_keys = Counter()

    for _, data in graph.nodes(data=True):
        properties = data.get("properties", {})
        property_keys.update(properties.keys())

    for key, count in property_keys.most_common():
        print(f"{key}: {count}")

    # --------------------------------------------------
    # STEP 2: Discover privileged group candidates
    # --------------------------------------------------

    print("\n=== PRIVILEGED GROUP CANDIDATES ===")

    candidates = discover_privileged_groups(graph)

    if not candidates:
        print("No privileged group candidates found.")
        print("Inspect naming conventions and object SIDs.")
        return

    for candidate in candidates:
        print("\nNode ID:", candidate["id"])
        print("Name:", candidate["name"])
        print("Labels:", candidate["labels"])

    print("\nTotal candidates:", len(candidates))

    # --------------------------------------------------
    # STEP 3: Verify SID, RID and security metadata
    # --------------------------------------------------

    print("\n=== PRIVILEGED GROUP VERIFICATION ===")

    verified_count = 0
    review_count = 0

    for candidate in candidates:
        properties = candidate["properties"]

        object_id = str(
            properties.get("objectid", "")
        )

        normalized_sid = extract_sid(object_id)
        rid = extract_rid(object_id)

        expected_rid = PRIVILEGED_GROUPS[
            candidate["short_name"]
        ]

        rid_matches = rid == expected_rid

        sid_matches = verify_privileged_sid(
            candidate["short_name"],
            object_id
        )

        if sid_matches:
            verified_count += 1
            verification_status = "SID PATTERN MATCH"
        else:
            review_count += 1
            verification_status = "REQUIRES REVIEW"

        print("\n" + "-" * 55)
        print("Node ID:", candidate["id"])
        print("Name:", candidate["name"])
        print("Object ID:", object_id)
        print("Normalized SID:", normalized_sid)
        print("RID:", rid)
        print("Expected RID:", expected_rid)
        print("RID Match:", rid_matches)
        print("SID Pattern Match:", sid_matches)

        print(
            "High Value:",
            properties.get("highvalue")
        )

        print(
            "Admin Count:",
            properties.get("admincount")
        )

        print(
            "Owned:",
            properties.get("owned")
        )

        print("Verification:", verification_status)

    # --------------------------------------------------
    # STEP 4: Final verification summary
    # --------------------------------------------------

    print("\n=== VERIFICATION SUMMARY ===")
    print("Total candidates:", len(candidates))
    print("SID pattern matches:", verified_count)
    print("Requires review:", review_count)

    print(
        "\nNOTE: SID pattern matching validates expected "
        "identifier structure, not actual privilege "
        "or exploitability."
    )

    print(
        "NOTE: ADSynth highvalue metadata may differ "
        "from SID-based privileged group classification."
    )


if __name__ == "__main__":
    main()
