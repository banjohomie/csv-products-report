from pathlib import Path
import csv

input_path = Path("products.csv")
output_path = Path("report.csv")

with open(input_path, "r", encoding="utf-8-sig", newline="") as input_file:
    reader = csv.DictReader(input_file)

    with open(output_path, "w", encoding="utf-8-sig", newline="") as output_file:
        fieldnames = ["name", "price", "quantity", "item_total"]
        writer = csv.DictWriter(output_file, fieldnames=fieldnames)

        writer.writeheader()

        for row in reader:
            name = row["name"].strip()
            price = int(row["price"])
            quantity = int(row["quantity"])

            item_total = price * quantity

            writer.writerow({
                "name": name,
                "price": price,
                "quantity": quantity,
                "item_total": item_total
            })

print("Report created successfully.")