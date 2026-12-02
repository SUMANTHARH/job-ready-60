import csv
import json
from textwrap import indent

rows = [
    {"order_id": "101", "city": "Bengaluru", "amount": 1200},
    {"order_id": "102", "city": "Mysuru", "amount": 850},
]

with open("d:/python/job-ready-60/day3/orders.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["order_id", "city", "amount"])
    writer.writeheader()  # Writing the header row
    writer.writerows(rows)  # Writing the data rows


with open("d:/python/job-ready-60/day3/orders.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["order_id"], row["city"], row["amount"])  # Printing each row as a dictionary


report ={
    "status": "success",
    "total_orders": 2,
    "cities": ["Bengaluru", "Mysuru"]
}

with open("d:/python/job-ready-60/day3/sample_report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2)  # Writing the report dictionary to a JSON file with indentation for readability

with open("d:/python/job-ready-60/day3/sample_report.json", "r", encoding="utf-8") as f:
    loaded_report = json.load(f)
    print("Loaded city count", len(loaded_report["cities"]))  # Printing the count of cities in the loaded report