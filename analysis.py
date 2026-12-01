"""
Python Basics Practice Project - Kenya Retail Sales
Answers to all 15 questions.
Run with:  python3 analysis.py
"""

import csv

# --- Load the data -------------------------------------------------------
with open("data/kenya_retail_sales.csv", newline="") as f:
    rows = list(csv.DictReader(f))

# Helper: order total as float
def order_total(row):
    return int(row["quantity"]) * float(row["unit_price"])

# Q1: How many orders are in the dataset?
print("Q1: Total orders =", len(rows))

# Q2: Print the column names (keys of the first row)
print("Q2: Columns =", list(rows[0].keys()))

# Q3: How many UNIQUE counties appear?
counties = {r["county"] for r in rows}
print("Q3: Unique counties =", len(counties), "->", sorted(counties))

# Q4: List all distinct product categories
categories = sorted({r["category"] for r in rows})
print("Q4: Categories =", categories)

# Q5: Total revenue (sum of quantity * unit_price)
total_revenue = sum(order_total(r) for r in rows)
print(f"Q5: Total revenue = KES {total_revenue:,.2f}")

# Q6: Average order value
avg_order = total_revenue / len(rows)
print(f"Q6: Average order value = KES {avg_order:,.2f}")

# Q7: How many orders paid with M-Pesa?
mpesa_count = sum(1 for r in rows if r["payment_method"] == "M-Pesa")
print("Q7: M-Pesa orders =", mpesa_count)

# Q8: How many orders had quantity >= 5?
qty5 = sum(1 for r in rows if int(r["quantity"]) >= 5)
print("Q8: Orders with quantity >= 5 =", qty5)

# Q9: Most expensive single order and who made it
biggest = max(rows, key=order_total)
print(f"Q9: Most expensive order = {biggest['order_id']} by {biggest['customer_name']} "
      f"-> KES {order_total(biggest):,.2f}")

# Q10: Count orders per county (dictionary)
county_counts = {}
for r in rows:
    county_counts[r["county"]] = county_counts.get(r["county"], 0) + 1
print("Q10: Orders per county:")
for county, cnt in sorted(county_counts.items(), key=lambda x: -x[1]):
    print(f"     {county}: {cnt}")

# Q11: Count orders per payment method
pay_counts = {}
for r in rows:
    pay_counts[r["payment_method"]] = pay_counts.get(r["payment_method"], 0) + 1
print("Q11: Orders per payment method:")
for method, cnt in sorted(pay_counts.items(), key=lambda x: -x[1]):
    print(f"     {method}: {cnt}")

# Q12: Total revenue per category
cat_revenue = {}
for r in rows:
    cat = r["category"]
    cat_revenue[cat] = cat_revenue.get(cat, 0) + order_total(r)
print("Q12: Revenue per category:")
for cat, rev in sorted(cat_revenue.items(), key=lambda x: -x[1]):
    print(f"     {cat}: KES {rev:,.2f}")

# Q13: Which product was sold the most times (by number of orders)?
product_counts = {}
for r in rows:
    product_counts[r["product"]] = product_counts.get(r["product"], 0) + 1
top_product = max(product_counts.items(), key=lambda x: x[1])
print(f"Q13: Most-sold product = {top_product[0]} ({top_product[1]} orders)")

# Q14: Function revenue_for_category(rows, category)
def revenue_for_category(rows, category):
    return sum(order_total(r) for r in rows if r["category"] == category)

print(f"Q14: Revenue for 'Groceries' = KES {revenue_for_category(rows, 'Groceries'):,.2f}")

# Q15: Count orders per month (YYYY-MM). Which month had the most?
month_counts = {}
for r in rows:
    # order_date is M/D/YYYY -> convert to YYYY-MM
    m, d, y = r["order_date"].split("/")
    month_key = f"{y}-{int(m):02d}"
    month_counts[month_key] = month_counts.get(month_key, 0) + 1

print("Q15: Orders per month:")
for month, cnt in sorted(month_counts.items()):
    print(f"     {month}: {cnt}")
best_month = max(month_counts.items(), key=lambda x: x[1])
print(f"     Month with most orders: {best_mont