import os
from pathlib import Path
import sqlite3
import hashlib
from datetime import date, timedelta
from textblob import TextBlob
import tkinter as tk
import barcode
from barcode.writer import ImageWriter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

barcode_dir = Path(SCRIPT_DIR, "Books", "Barcode")

menu = """
                    Welcome to Dolliet's Library Factory <3

1) Donate a Book
2) Borrow a Book
3) View All Books
4) Add Book
5) Remove Book
6) Grammar Check Tool
7) Study with Stopwatch
8) List Borrowed Books
9) Return a Book
Q) Exit

"""

# Create or connect to the database
conn = sqlite3.connect(os.path.join(SCRIPT_DIR, 'Books', 'booklist.db'))

# Create the books table if it doesn't exist
conn.execute('''CREATE TABLE IF NOT EXISTS books
             (title TEXT, author TEXT)''')
with conn:
    conn.execute("BEGIN IMMEDIATE")
    conn.execute("""CREATE TABLE IF NOT EXISTS loans
                    (title TEXT, author TEXT, borrower TEXT, borrowed_on TEXT, due_on TEXT, returned_on TEXT)""")
    if "returned_on" not in {row[1] for row in conn.execute("PRAGMA table_info(loans)")}:
        conn.execute("ALTER TABLE loans ADD COLUMN returned_on TEXT")

def generate_barcode_number(title: str, author: str) -> str:
    return hashlib.sha256(f"{title}\0{author}".encode()).hexdigest()[:12]

def stock_copy(book):
    barcode_number = generate_barcode_number(*book)
    folder = barcode_dir / "by-book"
    folder.mkdir(parents=True, exist_ok=True)
    conn.execute("INSERT INTO books (title, author) VALUES (?, ?)", book)
    if not (folder / f"{barcode_number}.png").exists():
        code = barcode.get_barcode_class("code128")(barcode_number, writer=ImageWriter())
        code.save(str(folder / barcode_number))

def add_book(book, message):
    if not all(book):
        print("Enter both a title and an author.")
    else:
        with conn:
            stock_copy(book)
        print(message)
    input("Press Enter to return to the main menu!")

def take_copy(title, author=None, loan=None):
    # Select and delete one copy in the same write transaction.
    with conn:
        conn.execute("BEGIN IMMEDIATE")
        row = conn.execute(
            "SELECT rowid, author FROM books WHERE title = ? AND (? IS NULL OR author = ?) "
            "ORDER BY rowid LIMIT 1", (title, author, author)
        ).fetchone()
        if row is None:
            return False
        rowid, author = row
        if loan is not None:
            conn.execute(
                "INSERT INTO loans (title, author, borrower, borrowed_on, due_on) VALUES (?, ?, ?, ?, ?)",
                (title, author, *loan),
            )
        conn.execute("DELETE FROM books WHERE rowid = ?", (rowid,))
        if not conn.execute("SELECT 1 FROM books WHERE title = ? AND author = ?", (title, author)).fetchone():
            number = generate_barcode_number(title, author)
            (barcode_dir / "by-book" / f"{number}.png").unlink(missing_ok=True)
        if not conn.execute("SELECT 1 FROM books WHERE title = ?", (title,)).fetchone():
            # Older versions stored a single image per title.
            for image in barcode_dir.glob("*.png"):
                if image.is_file() and image.stem == title:
                    image.unlink()
    return True

def borrow_book(book_title):
    borrower = input("Enter your name: ").strip()
    days = input("Enter the duration you want to borrow the book for (in days): ").strip()
    try:
        duration = int(days)
        today = date.today()
        due_on = today + timedelta(days=duration)
    except (ValueError, OverflowError):
        duration = 0
    if not borrower or duration < 1:
        print("Enter a name and a positive number of days.")
    elif take_copy(book_title, loan=(borrower, today.isoformat(), due_on.isoformat())):
        print(f"{borrower}, you have successfully borrowed the book for {days} days. Happy reading!")
    else:
        print("The book you requested is not available.")
    input("Press Enter to return to the main menu!")

def list_books():
    for title, author in conn.execute("SELECT title, author FROM books"):
        print(f"Book Title: {title}       Author: {author}")
    input("Press Enter to return to the main menu!")

def list_loans():
    loans = conn.execute(
        "SELECT rowid, title, author, borrower, borrowed_on, due_on FROM loans "
        "WHERE returned_on IS NULL ORDER BY due_on, rowid"
    ).fetchall()
    if not loans:
        print("No books are currently on loan.")
    for loan_id, title, author, borrower, borrowed_on, due_on in loans:
        print(f"#{loan_id} | {title} by {author} | Borrower: {borrower} | Borrowed: {borrowed_on} | Due: {due_on}")
    return {row[0] for row in loans}

def return_book():
    available_ids = list_loans()
    if not available_ids:
        return
    choice = input("Enter the loan ID to return (Enter to cancel): ").strip()
    if not choice:
        return
    try:
        loan_id = int(choice)
    except ValueError:
        loan_id = None
    if loan_id not in available_ids:
        print("Select a loan ID from the list.")
        return
    with conn:
        book = conn.execute(
            "UPDATE loans SET returned_on = ? WHERE rowid = ? AND returned_on IS NULL RETURNING title, author",
            (date.today().isoformat(), loan_id),
        ).fetchone()
        if book is None:
            print("This loan has already been returned.")
            return
        stock_copy(book)
    print(f"Book returned: {book[0]}")

def remove_book():
    title = input("Enter the title of the book to remove: ").strip()
    author = input("Enter the author of the book to remove: ").strip()
    if take_copy(title, author):
        print("Book successfully removed.")
    else:
        print("The book you want to remove is not in the list.")
    input("Press Enter to return to the main menu!")

def correct(text):
    corrected = str(TextBlob(text).correct())
    return corrected

def study_with_stopwatch():
    stopwatch = StopWatch()
    stopwatch.mainloop()

class StopWatch(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Stopwatch')
        self.minsize(300, 100)
        self.time = 0
        self.running = False
        self.timer = None
        self.label = tk.Label(self, text='0:00:00', font=('Helvetica', 48))
        self.label.pack()
        self.button = tk.Button(self, text='Start', command=self.start_stop)
        self.button.pack()
        self.reset_button = tk.Button(self, text='Reset', command=self.reset)
        self.reset_button.pack()

    def start_stop(self):
        self.running = not self.running
        if self.running:
            self.button.config(text='Stop')
            self.timer = self.after(1000, self.tick)
        else:
            self.after_cancel(self.timer)
            self.timer = None
            self.button.config(text='Start')

    def tick(self):
        if self.running:
            self.time += 1
            minutes = self.time // 60
            seconds = self.time % 60
            hours = minutes // 60
            minutes %= 60
            self.label.config(text=f'{hours}:{minutes:02d}:{seconds:02d}')
            self.timer = self.after(1000, self.tick)

    def reset(self):
        if self.timer is not None:
            self.after_cancel(self.timer)
            self.timer = None
        self.time = 0
        self.label.config(text='0:00:00')
        self.button.config(text='Start')
        self.running = False

def main():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print(menu)

        choice = input("Enter the operation number: ").strip().lower()

        if choice == "1":
            title = input("Book Title: ").strip()
            author = input("Author: ").strip()
            book = (title, author)
            add_book(book, "Thank you for donating the book!")

        elif choice == "2":
            title = input("Book Title: ").strip()
            borrow_book(title)

        elif choice == "3":
            list_books()

        elif choice == "4":
            title = input("Book Title: ").strip()
            author = input("Author: ").strip()
            book = (title, author)
            add_book(book, "Book Successfully Added")

        elif choice == "5":
            remove_book()
        
        elif choice == "6":
            text = input("Enter a sentence: ")
            corrected = correct(text)
            print(f"Corrected: {corrected}")
            input("Press Enter to return to the main menu!")

        elif choice == "7":
            study_with_stopwatch()

        elif choice == "8":
            list_loans()
            input("Press Enter to return to the main menu!")

        elif choice == "9":
            return_book()
            input("Press Enter to return to the main menu!")

        elif choice == "q":
            print("Goodbye! We hope to see you again...")
            break

        else:
            print("Invalid input")
            input("Press Enter to return to the main menu!")

    conn.close()

if __name__ == '__main__':
    main()
