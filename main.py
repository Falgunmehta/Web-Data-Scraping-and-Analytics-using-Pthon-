import requests
from bs4 import BeautifulSoup
import sqlite3
import csv

# Step 1: Create Database
def create_database():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT UNIQUE,
        price REAL
    )
    """)

    cursor.execute("CREATE INDEX IF NOT EXISTS idx_title ON products(title);")

    conn.commit()
    conn.close()

# Step 2: Scrape Data
def scrape_data():
    url = "https://fakestoreapi.com/products"
    response = requests.get(url)
    products = response.json()

    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()
    total_inserted = 0 
    for product in products:
        title = product["title"]
        price = float(product["price"])

        try:
            cursor.execute(
                "INSERT INTO products (title, price) VALUES (?, ?)",
                (title, price)
            )
            total_inserted += 1
        except:
            pass

    conn.commit()
    conn.close()

    print(f"{total_inserted} products inserted successfully!")

# Step 3: Search Data
def search_data():
    keyword = input("Enter book name to search: ").lower()

    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT title, price FROM products WHERE LOWER(title) LIKE ?",
        ('%' + keyword + '%',)
    )

    results = cursor.fetchall()

    if not results:
        print("No books found.")
    else:
        print("\nSearch Results:")
        print("-" * 40)
        for title, price in results:
            print(f"{title} | £{price}")
        print("-" * 40)

    conn.close()

# Step 4: Export to CSV
def export_csv():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()

    with open("products.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Title", "Price"])
        writer.writerows(rows)

    conn.close()
    print("Data Exported to products.csv")

#Step 4:Show Statistics
def show_statistics():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM products")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT AVG(price) FROM products")
    avg_price = cursor.fetchone()[0]

    cursor.execute("SELECT title, price FROM products ORDER BY price DESC LIMIT 5")
    top_books = cursor.fetchall()

    print("\n--- Data Analytics ---")
    print(f"Total Books: {total}")
    print(f"Average Price: £{round(avg_price,2)}")
    print("\nTop 5 Most Expensive Books:")
    for title, price in top_books:
        print(f"{title} | £{price}")

    conn.close()
# Main Menu
def menu():
    while True:
        print("\n1. Scrape Data")
        print("2. Search Data")
        print("3. Export to CSV")
        print("4. Show Statistics")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            scrape_data()
        elif choice == "2":
            search_data()
        elif choice == "3":
            export_csv()
        elif choice == "4":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    create_database()
    menu()