
import json
from pathlib import Path

ADSYNTH_DIR = Path.home() / "Research" / "ADSynth"
PRESET_DIR = ADSYNTH_DIR / "adsynth" / "experiment_params"

secure_path = PRESET_DIR / "secure_1k.json"
vulnerable_path = PRESET_DIR / "vul_1k.json"

with secure_path.open(encoding="utf-8") as file:
    secure = json.load(file)

with vulnerable_path.open(encoding="utf-8") as file:
    vulnerable = json.load(file)


def compare_values(left, right, path=""):
    """Recursively compare two JSON configurations."""
    differences = []

    if isinstance(left, dict) and isinstance(right, dict):
        for key in sorted(left.keys() | right.keys()):
            current_path = f"{path}.{key}" if path else key

            if key not in left:
                differences.append((current_path, "<MISSING>", right[key]))
            elif key not in right:
                differences.append((current_path, left[key], "<MISSING>"))
            else:
                differences.extend(
                    compare_values(left[key], right[key], current_path)
                )

    elif left != right:
        differences.append((path, left, right))

    return differences


differences = compare_values(secure, vulnerable)

print("=== ADSYNTH PRESET COMPARISON ===")
print(f"Secure preset: {secure_path.name}")
print(f"Vulnerable preset: {vulnerable_path.name}")
print(f"Different parameters: {len(differences)}")

for parameter, secure_value, vulnerable_value in differences:
    print(f"\nParameter: {parameter}")
    print(f"  Secure:     {secure_value}")
    print(f"  Vulnerable: {vulnerable_value}")
