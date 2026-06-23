import sqlite3
from datetime import datetime

# Connect to SQLite database
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    description TEXT,
    amount REAL
)
""")
conn.commit()

# Add expense function
def add_expense():
    date = input("Date (YYYY-MM-DD) [leave blank for today]: ")
    if not date:
        date = datetime.today().strftime('%Y-%m-%d')
    category = input("Category: ")
    description = input("Description: ")
    amount = float(input("Amount: "))

    cursor.execute(
        "INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)",
        (date, category, description, amount)
    )
    conn.commit()
    print("Expense added.\n")

# Simple view expenses 
def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    for row in rows:
            print(row )

# Show total spent function
def show_total():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]
    print(f"Total Spent: ₹{total:.2f}\n")

# Menu loop
def menu():
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Spent")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            show_total()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

menu()
conn.close()


