
import math
from datetime import date, timedelta

# ──────────────────────────────────────────
# Book records stored as dictionary
# Key   : Book ID (string)
# Value : Dictionary with book details
# ──────────────────────────────────────────
books = {
    "B001": {"title": "Python Basics",           "author": "John Zelle",     "available": True,  "issued_to": None},
    "B002": {"title": "Data Structures in C",    "author": "Yashavant Kanetkar", "available": True,  "issued_to": None},
    "B003": {"title": "Database Management",     "author": "Ramez Elmasri",  "available": True,  "issued_to": None},
    "B004": {"title": "Operating Systems",       "author": "Galvin",         "available": True,  "issued_to": None},
    "B005": {"title": "Computer Networks",       "author": "Forouzan",       "available": True,  "issued_to": None},
}

# Issued records stored separately
# Key   : Book ID
# Value : { student_name, issue_date, due_date, days_allotted }
issued_records = {}


# ──────────────────────────────────────────
#         Fine Calculation Logic
# Week 1 extra : Rs. 10/day
# Week 2 extra : Rs. 20/day  (10*2)
# Week 3 extra : Rs. 60/day  (10*2*3)
# Week n extra : Rs. 10*n!/day
# ──────────────────────────────────────────
def calculate_fine(overdue_days):
    fine = 0
    week = 1
    remaining = overdue_days
    while remaining > 0:
        days_this_week = min(7, remaining)
        rate_per_day = 10 * math.factorial(week)
        fine += days_this_week * rate_per_day
        remaining -= days_this_week
        week += 1
    return fine


def fine_notice():
    print("\n  --------- Fine Policy Notice ---------")
    print("  Books must be returned within allotted days.")
    print("  Fine is applied if returned late:")
    print("  - 1st week overdue : Rs. 10 per day per book")
    print("  - 2nd week overdue : Rs. 20 per day per book")
    print("  - 3rd week overdue : Rs. 60 per day per book")
    print("  - 4th week onward  : Fine increases every week")
    print("  --------------------------------------")


# ──────────────────────────────────────────
#              DISPLAY ALL BOOKS
# ──────────────────────────────────────────
def display_all_books():
    print("\n  ============ Book List ============")
    print(f"  {'ID':<6} {'Title':<30} {'Author':<22} {'Status'}")
    print("  " + "-" * 65)
    for book_id, info in books.items():
        status = "Available" if info["available"] else f"Issued to {info['issued_to']}"
        print(f"  {book_id:<6} {info['title']:<30} {info['author']:<22} {status}")
    print("  " + "=" * 65)


# ──────────────────────────────────────────
#              ADD A NEW BOOK
# ──────────────────────────────────────────
def add_book():
    print("\n  -------- Add New Book --------")
    book_id = input("  Enter Book ID (e.g. B006): ").strip().upper()
    if book_id in books:
        print("  [ERROR] This Book ID already exists.")
        return
    title  = input("  Enter Book Title  : ").strip()
    author = input("  Enter Author Name : ").strip()
    books[book_id] = {"title": title, "author": author, "available": True, "issued_to": None}
    print(f"\n  Book '{title}' added successfully with ID {book_id}.")


# ──────────────────────────────────────────
#              ISSUE A BOOK
# ──────────────────────────────────────────
def issue_book():
    print("\n  -------- Issue a Book --------")
    display_all_books()

    book_id = input("\n  Enter Book ID to issue: ").strip().upper()
    if book_id not in books:
        print("  [ERROR] Book ID not found.")
        return
    if not books[book_id]["available"]:
        print(f"  [ERROR] Sorry! This book is already issued to {books[book_id]['issued_to']}.")
        return

    student_name = input("  Enter Student Name : ").strip()
    try:
        days_allotted = int(input("  Enter number of days allotted: "))
        if days_allotted <= 0:
            raise ValueError
    except ValueError:
        print("  [ERROR] Please enter a valid number of days.")
        return

    issue_date = date.today()
    due_date   = issue_date + timedelta(days=days_allotted)

    books[book_id]["available"] = False
    books[book_id]["issued_to"] = student_name

    issued_records[book_id] = {
        "student_name"  : student_name,
        "issue_date"    : issue_date,
        "due_date"      : due_date,
        "days_allotted" : days_allotted
    }

    print(f"\n  ✅ Book '{books[book_id]['title']}' successfully issued.")
    print(f"  Issued To    : {student_name}")
    print(f"  Issue Date   : {issue_date}")
    print(f"  Due Date     : {due_date}  ({days_allotted} days)")
    fine_notice()


# ──────────────────────────────────────────
#              RETURN A BOOK
# ──────────────────────────────────────────
def return_book():
    print("\n  -------- Return a Book --------")
    book_id = input("  Enter Book ID to return: ").strip().upper()

    if book_id not in books:
        print("  [ERROR] Book ID not found.")
        return
    if books[book_id]["available"]:
        print("  [ERROR] This book was not issued. Nothing to return.")
        return

    record = issued_records[book_id]
    return_date   = date.today()
    due_date      = record["due_date"]
    student_name  = record["student_name"]

    overdue_days = (return_date - due_date).days

    print(f"\n  Book         : {books[book_id]['title']}")
    print(f"  Issued To    : {student_name}")
    print(f"  Issue Date   : {record['issue_date']}")
    print(f"  Due Date     : {due_date}")
    print(f"  Return Date  : {return_date}")

    if overdue_days <= 0:
        print(f"\n  ✅ Book returned on time. No fine applied. Thank you, {student_name}!")
    else:
        fine = calculate_fine(overdue_days)
        print(f"\n  ⚠️  Book returned {overdue_days} day(s) late.")
        print(f"  Fine Applied : Rs. {fine}")
        print(f"  Please pay the fine at the library counter, {student_name}.")

    # Mark book as available
    books[book_id]["available"] = True
    books[book_id]["issued_to"] = None
    del issued_records[book_id]


# ──────────────────────────────────────────
#         VIEW ALL ISSUED BOOKS
# ──────────────────────────────────────────
def view_issued_books():
    print("\n  ======== Currently Issued Books ========")
    if not issued_records:
        print("  No books are currently issued.")
        return
    for book_id, record in issued_records.items():
        print(f"\n  Book ID      : {book_id}")
        print(f"  Title        : {books[book_id]['title']}")
        print(f"  Issued To    : {record['student_name']}")
        print(f"  Issue Date   : {record['issue_date']}")
        print(f"  Due Date     : {record['due_date']}")
        today = date.today()
        days_left = (record['due_date'] - today).days
        if days_left >= 0:
            print(f"  Days Left    : {days_left} day(s)")
        else:
            fine = calculate_fine(abs(days_left))
            print(f"  Overdue By   : {abs(days_left)} day(s)")
            print(f"  Fine So Far  : Rs. {fine}")
        print("  " + "-" * 40)


# ──────────────────────────────────────────
#              SEARCH BOOK
# ──────────────────────────────────────────
def search_book():
    print("\n  -------- Search a Book --------")
    keyword = input("  Enter book title or ID to search: ").strip().lower()
    found = False
    for book_id, info in books.items():
        if keyword in book_id.lower() or keyword in info["title"].lower():
            status = "Available" if info["available"] else f"Issued to {info['issued_to']}"
            print(f"\n  Book ID  : {book_id}")
            print(f"  Title    : {info['title']}")
            print(f"  Author   : {info['author']}")
            print(f"  Status   : {status}")
            found = True
    if not found:
        print("  No matching book found.")
