import json
import os
from datetime import datetime, timedelta

DATA_FILE = "library_data.json"
ISSUE_DAYS = 14
FINE_PER_DAY = 5


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def find_book(data, book_id):
    return next((b for b in data if b["id"] == book_id), None)


def display(book):
    status = "Issued" if book["issued"] else "Available"
    print("-" * 40)
    print(f"ID        : {book['id']}")
    print(f"Title     : {book['title']}")
    print(f"Author    : {book['author']}")
    print(f"Status    : {status}")
    print(f"Issued To : {book['issued_to']}")
    print(f"Due Date  : {book['due_date']}")
    print("-" * 40)


def add_book(data):
    try:
        book_id = int(input("Book ID: "))
        if find_book(data, book_id):
            print("Book ID already exists.")
            return

        title = input("Title: ").strip()
        author = input("Author: ").strip()

        if not title or not author:
            print("Invalid input.")
            return

        data.append({
            "id": book_id,
            "title": title,
            "author": author,
            "issued": False,
            "issued_to": None,
            "issue_date": None,
            "due_date": None
        })

        save_data(data)
        print("Book added successfully.")

    except ValueError:
        print("Invalid ID.")


def issue_book(data):
    try:
        book_id = int(input("Book ID to issue: "))
        book = find_book(data, book_id)

        if not book:
            print("Book not found.")
            return

        if book["issued"]:
            print("Book already issued.")
            return

        student = input("Student Name/ID: ").strip()
        if not student:
            print("Invalid student details.")
            return

        issue_date = datetime.now()
        due_date = issue_date + timedelta(days=ISSUE_DAYS)

        book.update({
            "issued": True,
            "issued_to": student,
            "issue_date": issue_date.strftime("%Y-%m-%d"),
            "due_date": due_date.strftime("%Y-%m-%d")
        })

        save_data(data)
        print("Book issued successfully.")

    except ValueError:
        print("Invalid input.")


def return_book(data):
    try:
        book_id = int(input("Book ID to return: "))
        book = find_book(data, book_id)

        if not book or not book["issued"]:
            print("Book not issued or not found.")
            return

        due_date = datetime.strptime(book["due_date"], "%Y-%m-%d")
        today = datetime.now()

        fine = 0
        if today > due_date:
            fine = (today - due_date).days * FINE_PER_DAY

        book.update({
            "issued": False,
            "issued_to": None,
            "issue_date": None,
            "due_date": None
        })

        save_data(data)

        print("Book returned successfully.")
        print(f"Fine to be paid: ₹{fine}")

    except ValueError:
        print("Invalid input.")


def search_books(data):
    query = input("Search (title/author): ").lower().strip()
    results = [b for b in data if query in b["title"].lower() or query in b["author"].lower()]

    if not results:
        print("No matching books found.")
        return

    for book in results:
        display(book)


def view_all(data):
    if not data:
        print("Library is empty.")
        return

    for book in data:
        display(book)


def view_issued(data):
    issued = [b for b in data if b["issued"]]

    if not issued:
        print("No books are currently issued.")
        return

    for book in issued:
        display(book)


def menu():
    print("""
========= MINI LIBRARY MANAGER =========
1. Add Book
2. Issue Book
3. Return Book
4. View All Books
5. View Issued Books
6. Search Book
7. Exit
""")


def main():
    data = load_data()

    while True:
        menu()
        choice = input("Select option: ").strip()

        if choice == "1":
            add_book(data)
        elif choice == "2":
            issue_book(data)
        elif choice == "3":
            return_book(data)
        elif choice == "4":
            view_all(data)
        elif choice == "5":
            view_issued(data)
        elif choice == "6":
            search_books(data)
        elif choice == "7":
            print("System closed.")
            break
        else:
            print("Invalid choice.")


if _name_ == "_main_":
    main(
