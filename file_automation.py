# -----------------------------------------------------
# File Handling & Automation Project
# Sales Report daat from CSV
# Calculates Total Price, Discount, GST, Final Amount
# Generates sales_report.csv and summary.txt
# Creates Output folder and moves generated files
# -----------------------------------------------------

import csv
import os
import shutil
from collections import defaultdict
from datetime import datetime

try:
    input_file = "sales_data.csv"
    report_file = "sales_report.csv"
    summary_file = "summary.txt"
    output_folder = "Output"

    # Create Output folder,if it doesn't exist
    if not os.path.exists(output_folder):
        os.mkdir(output_folder)
    sales = []

    total_revenue = 0
    highest_sale = 0
    lowest_sale = float("inf")
    total_orders = 0
    total_quantity = 0
    product_quantity = defaultdict(int)
    category_revenue = defaultdict(float)

    # Read sales data
    with open(input_file, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            quantity = int(row["Quantity"])
            price = float(row["UnitPrice"])

            total_price = quantity * price
            # Discount Rules
            if total_price >= 100000:
                discount = total_price * 0.10
            elif total_price >= 50000:
                discount = total_price * 0.05
            else:
                discount = 0
            amount_after_discount = total_price - discount
            gst = amount_after_discount * 0.18
            final_amount = amount_after_discount + gst
            sales.append(
                [
                    row["OrderID"],
                    row["CustomerName"],
                    row["Product"],
                    row["Category"],
                    quantity,
                    price,
                    total_price,
                    round(discount, 2),
                    round(gst, 2),
                    round(final_amount, 2),
                ]
            )
            total_orders += 1
            total_quantity += quantity
            total_revenue += final_amount
            if final_amount > highest_sale:
                highest_sale = final_amount
            if final_amount < lowest_sale:
                lowest_sale = final_amount
            product_quantity[row["Product"]] += quantity
            category_revenue[row["Category"]] += final_amount
    average_sale = total_revenue / total_orders
    best_product = max(product_quantity, key=product_quantity.get)
    best_category = max(category_revenue, key=category_revenue.get)
    # create sales report CSV
    with open(report_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "OrderID",
                "CustomerName",
                "Product",
                "Category",
                "Quantity",
                "UnitPrice",
                "TotalPrice",
                "Discount",
                "GST",
                "FinalAmount",
            ]
        )
        writer.writerows(sales)
    # create summary file
    with open(summary_file, "w") as file:
        file.write("Sales report Summary\n")
        file.write("-------------------------\n\n")
        file.write(f"generated On: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n\n")
        file.write(f"Total Orders: {total_orders}\n")
        file.write(f"Total Quantity Sold:{total_quantity}")
        file.write(f"Total Revenue : Rs{total_revenue:.2f}\n")
        file.write(f"Highest Sale : Rs{highest_sale:.2f}\n")
        file.write(f"Lowest Sale : Rs{lowest_sale:.2f}\n")
        file.write(f"Average Sale : Rs{average_sale:.2f}\n")

        file.write("Category-wise Revenue\n")
        file.write("---------------------------\n")
        for category, revenue in category_revenue.items():
            file.write(f"{category} : rs{revenue:.2f}\n")
    shutil.move(report_file, os.path.join(output_folder, report_file))
    shutil.move(summary_file, os.path.join(output_folder, summary_file))

    print("Project completed successfully")
    print("Sales report generated")
    print("Summary report geenrated")
    print("Files moved to output folder")
except FileNotFoundError:
    print("Error: sales_data.csv  file not found.")
except PermissionError:
    print("Permission denied.")
except Exception as e:
    print("Unexpected Error:", e)
