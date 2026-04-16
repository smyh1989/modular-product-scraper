import csv
import json
import sqlite3
from pathlib import Path

try:
    from openpyxl import Workbook
except ImportError:
    Workbook = None


def save_to_csv(products, filename="products.csv"):
    if not products:
        print("No products found.")
        return

    fieldnames = ["title", "price", "rating", "product_url", "description", "specs"]

    rows = []
    for product in products:
        row = product.copy()
        row["specs"] = json.dumps(row.get("specs", {}), ensure_ascii=False)
        rows.append(row)

    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved {len(products)} products to CSV: {filename}")


def save_to_json(products, filename="products.json"):
    if not products:
        print("No products found.")
        return

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(products, file, ensure_ascii=False, indent=2)

    print(f"Saved {len(products)} products to JSON: {filename}")


def save_to_excel(products, filename="products.xlsx"):
    if not products:
        print("No products found.")
        return

    if Workbook is None:
        print("openpyxl is not installed. Run: pip install openpyxl")
        return

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Products"

    headers = ["title", "price", "rating", "product_url", "description", "specs"]
    sheet.append(headers)

    for product in products:
        sheet.append([
            product.get("title", ""),
            product.get("price", 0),
            product.get("rating", 0),
            product.get("product_url", ""),
            product.get("description", ""),
            json.dumps(product.get("specs", {}), ensure_ascii=False),
        ])

    workbook.save(filename)
    print(f"Saved {len(products)} products to Excel: {filename}")


def save_to_sqlite(products, db_name="products.db"):
    if not products:
        print("No products found.")
        return

    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            price REAL,
            rating INTEGER,
            product_url TEXT UNIQUE,
            description TEXT,
            specs TEXT
        )
    """)

    for product in products:
        cursor.execute("""
            INSERT OR REPLACE INTO products
            (title, price, rating, product_url, description, specs)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            product.get("title", ""),
            product.get("price", 0),
            product.get("rating", 0),
            product.get("product_url", ""),
            product.get("description", ""),
            json.dumps(product.get("specs", {}), ensure_ascii=False),
        ))

    conn.commit()
    conn.close()

    print(f"Saved {len(products)} products to SQLite: {db_name}")