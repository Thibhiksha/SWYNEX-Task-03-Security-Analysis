
import csv
from pathlib import Path
from collections import Counter

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Input and output files
INPUT_FILE = BASE_DIR / "input" / "practice-data (1).csv"
OUTPUT_FILE = BASE_DIR / "output" / "dataset_profile.txt"

# Required dataset columns
REQUIRED_FIELDS = [
    "event_id",
    "asset",
    "service",
    "severity",
    "event_type",
    "decision"
]


def review_dataset():

    print("=" * 55)
    print("SWYNEX SECURITY ANALYST - DATASET REVIEW")
    print("=" * 55)

    # Check whether input file exists
    if not INPUT_FILE.exists():
        print(f"\nERROR: Input file not found: {INPUT_FILE}")
        return

    # Read CSV file
    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        actual_fields = reader.fieldnames

        # Validate column names and order
        if actual_fields != REQUIRED_FIELDS:
            print("\nERROR: Dataset columns do not match.")
            print("Expected:", REQUIRED_FIELDS)
            print("Found:", actual_fields)
            return

        rows = list(reader)

    # Basic dataset statistics
    total_records = len(rows)
    total_fields = len(REQUIRED_FIELDS)

    # Count missing values
    missing_values = sum(
        1
        for row in rows
        for field in REQUIRED_FIELDS
        if row[field] is None or row[field].strip() == ""
    )

    # Check duplicate event IDs
    event_ids = [row["event_id"] for row in rows]
    duplicate_ids = len(event_ids) - len(set(event_ids))

    # Count category values
    severity_counts = Counter(row["severity"] for row in rows)
    decision_counts = Counter(row["decision"] for row in rows)
    event_type_counts = Counter(row["event_type"] for row in rows)
    asset_counts = Counter(row["asset"] for row in rows)

    # Identify high-severity events marked allow
    review_candidates = [
        row for row in rows
        if row["severity"].strip().lower() == "high"
        and row["decision"].strip().lower() == "allow"
    ]

    # Build report
    report = []

    report.append("SWYNEX SECURITY ANALYST - DATASET REVIEW")
    report.append("=" * 55)
    report.append("Dataset type: Synthetic practice data")
    report.append(f"Input file: {INPUT_FILE.name}")
    report.append("")

    report.append("1. DATASET OVERVIEW")
    report.append("-" * 30)
    report.append(f"Total records: {total_records}")
    report.append(f"Total fields: {total_fields}")
    report.append(f"Missing values: {missing_values}")
    report.append(f"Duplicate event IDs: {duplicate_ids}")
    report.append("")

    report.append("2. SEVERITY DISTRIBUTION")
    report.append("-" * 30)
    for value, count in sorted(severity_counts.items()):
        report.append(f"{value}: {count}")
    report.append("")

    report.append("3. DECISION DISTRIBUTION")
    report.append("-" * 30)
    for value, count in sorted(decision_counts.items()):
        report.append(f"{value}: {count}")
    report.append("")

    report.append("4. EVENT TYPE DISTRIBUTION")
    report.append("-" * 30)
    for value, count in sorted(event_type_counts.items()):
        report.append(f"{value}: {count}")
    report.append("")

    report.append("5. ASSET DISTRIBUTION")
    report.append("-" * 30)
    for value, count in sorted(asset_counts.items()):
        report.append(f"{value}: {count}")
    report.append("")

    report.append("6. DEFENSIVE REVIEW FINDINGS")
    report.append("-" * 30)
    report.append(
        f"High-severity events marked allow: {len(review_candidates)}"
    )

    if review_candidates:
        report.append(
            "These records are review candidates, not confirmed vulnerabilities."
        )
        report.append(
            "The authorization policy baseline was not supplied."
        )

        for row in review_candidates:
            report.append(
                f"{row['event_id']} | Asset: {row['asset']} | "
                f"Service: {row['service']} | "
                f"Event: {row['event_type']}"
            )

    report.append("")
    report.append("7. LIMITATIONS")
    report.append("-" * 30)
    report.append(
        "No authorization policy or configuration baseline was provided."
    )
    report.append(
        "Therefore, high-severity events marked allow require review "
        "but cannot be classified as confirmed policy violations."
    )
    report.append("")

    # Save report
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    # Display report in terminal
    print("\n".join(report))
    print("\nReport saved successfully:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    review_dataset()
