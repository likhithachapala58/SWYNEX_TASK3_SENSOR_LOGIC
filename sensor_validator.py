
import csv
import os
import sys
from datetime import datetime

INPUT_FILE = "input/practice-data (3).csv"
OUTPUT_FILE = "output/normal_results.csv"
REQUIRED_FIELDS = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]


def validate_sensor_data():
    results = []

    if not os.path.exists(INPUT_FILE):
        print("ERROR: Input file not found.")
        return

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            print("ERROR: Input file is empty.")
            return

        missing_headers = [
            field for field in REQUIRED_FIELDS
            if field not in reader.fieldnames
        ]

        if missing_headers:
            print("ERROR: Missing headers:", missing_headers)
            return

        for row_number, row in enumerate(reader, start=2):
            errors = []

            for field in REQUIRED_FIELDS:
                if not row.get(field) or not row[field].strip():
                    errors.append(f"Missing {field}")

            for field in ["value", "threshold"]:
                try:
                    number = float(row[field])
                    if number < 0:
                        errors.append(f"Negative {field}")
                except (ValueError, TypeError):
                    errors.append(f"Invalid {field}")

            try:
                datetime.fromisoformat(
                    row["timestamp"].replace("Z", "+00:00")
                )
            except (ValueError, AttributeError):
                errors.append("Invalid timestamp")

            results.append({
                "row_number": row_number,
                "sample_id": row.get("sample_id", ""),
                "validation_status": "INVALID" if errors else "VALID",
                "errors": "; ".join(errors)
            })

    if not results:
        print("ERROR: Input file contains headers but no records.")
        return

    os.makedirs("output", exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "row_number",
                "sample_id",
                "validation_status",
                "errors"
            ]
        )
        writer.writeheader()
        writer.writerows(results)

    print("Sensor validation completed!")
    print("Total records:", len(results))
    print("Valid records:", sum(
        r["validation_status"] == "VALID" for r in results
    ))
    print("Invalid records:", sum(
        r["validation_status"] == "INVALID" for r in results
    ))
    print("Output saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        INPUT_FILE = sys.argv[1]

        if "constraint" in INPUT_FILE:
            OUTPUT_FILE = "output/constraint_results.csv"
        else:
            OUTPUT_FILE = "output/test_results.csv"

    validate_sensor_data()
