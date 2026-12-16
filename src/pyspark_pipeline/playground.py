import csv
from pathlib import Path

filepath = Path(__file__).resolve().parents[2] / "data" / "dirty" / "order_items.csv"

with open(filepath, "r", newline="") as file:
    reader = csv.DictReader(file)

    invalid_rows = [
        row for row in reader
        if float(row["subtotal"]) <= 0
    ]

    print("Invalid subtotal records:", len(invalid_rows))
    print(invalid_rows[:10])