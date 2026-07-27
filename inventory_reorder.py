import csv

INPUT_FILE = r"D:\Programzz\python\Inventory_Reorder_Alert_System\inventory.csv"
OUTPUT_FILE = r"D:\Programzz\python\Inventory_Reorder_Alert_System\restock_report.csv"

low_stock_items = []

with open(INPUT_FILE, mode="r", newline="") as file:
    reader = csv.DictReader(file)

    print("=" * 60)
    print("        INVENTORY REORDER ALERT SYSTEM")
    print("=" * 60)

    for row in reader:
        current_stock = int(row["Current Stock"])
        reorder_level = int(row["Reorder Level"])

        if current_stock <= reorder_level:
            shortage = reorder_level - current_stock + 1

            low_stock_items.append({
                "Item ID": row["Item ID"],
                "Item Name": row["Item Name"],
                "Current Stock": current_stock,
                "Reorder Level": reorder_level,
                "Supplier": row["Supplier"],
                "Recommended Order": shortage
            })

if low_stock_items:

    print("\nLOW STOCK ITEMS\n")

    print("{:<8} {:<18} {:<12} {:<15} {:<10}".format(
        "ID", "Item", "Stock", "Reorder Level", "Order"
    ))

    print("-" * 65)

    for item in low_stock_items:
        print("{:<8} {:<18} {:<12} {:<15} {:<10}".format(
            item["Item ID"],
            item["Item Name"],
            item["Current Stock"],
            item["Reorder Level"],
            item["Recommended Order"]
        ))

    with open(OUTPUT_FILE, mode="w", newline="") as file:
        fieldnames = [
            "Item ID",
            "Item Name",
            "Current Stock",
            "Reorder Level",
            "Supplier",
            "Recommended Order"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for item in low_stock_items:
            writer.writerow(item)

    print("\nRestock report generated successfully!")
    print("File Saved:", OUTPUT_FILE)

else:
    print("\nAll inventory levels are sufficient.")