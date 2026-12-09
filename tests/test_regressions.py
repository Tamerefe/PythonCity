import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path


BUILDS = Path(__file__).resolve().parents[1] / "Builds"
MATH = BUILDS / "School" / "MathCalculations"


class ApplicationTests(unittest.TestCase):
    def run_cli(self, script, *answers):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(script)],
            input="\n".join(answers) + "\n",
            capture_output=True,
            encoding="utf8",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_borrowing_one_donated_copy_after_restart(self):
        with tempfile.TemporaryDirectory() as directory:
            library = Path(directory) / "Library"
            shutil.copytree(BUILDS / "Library", library)
            script = library / "lib.py"
            title = "Example: Volume 1/2"
            self.run_cli(script, "1", title, "Author", "", "4", title, "Author", "", "q")
            self.run_cli(script, "2", title, "Reader", "7", "", "q")
            with closing(sqlite3.connect(library / "Books/booklist.db")) as db:
                copies, = db.execute("SELECT count(*) FROM books WHERE title = ?", (title,)).fetchone()
                self.assertEqual(copies, 1)
                loan = db.execute(
                    "SELECT borrower, julianday(due_on) - julianday(borrowed_on) FROM loans WHERE title = ?",
                    (title,),
                ).fetchone()
                self.assertEqual(loan, ("Reader", 7))
            images = library / "Books/Barcode/by-book"
            self.assertEqual(len(list(images.glob("*.png"))), 1)
            self.run_cli(script, "5", title, "Author", "", "q")
            self.assertFalse(list(images.glob("*.png")))

    def test_returning_one_of_two_legacy_loans_after_restart(self):
        with tempfile.TemporaryDirectory() as directory:
            library = Path(directory) / "Library"
            shutil.copytree(BUILDS / "Library", library)
            script = library / "lib.py"
            database = library / "Books/booklist.db"
            with closing(sqlite3.connect(database)) as db:
                db.execute("DROP TABLE IF EXISTS loans")
                db.execute("CREATE TABLE loans (title TEXT, author TEXT, borrower TEXT, borrowed_on TEXT, due_on TEXT)")
                db.executemany(
                    "INSERT INTO loans VALUES ('Example', 'Author', ?, '2026-01-01', '2026-01-08')",
                    [("Ada",), ("Lin",)],
                )
                db.commit()
            listing = self.run_cli(script, "8", "", "q")
            self.assertIn("#1 | Example by Author | Borrower: Ada | Borrowed: 2026-01-01 | Due: 2026-01-08", listing)
            self.assertIn("#2 | Example by Author | Borrower: Lin", listing)
            self.assertIn("Book returned: Example", self.run_cli(script, "9", "2", "", "q"))
            listing = self.run_cli(script, "9", "2", "", "8", "", "q")
            self.assertIn("Select a loan ID from the list.", listing)
            self.assertIn("Borrower: Ada", listing)
            self.assertNotIn("Borrower: Lin", listing)
            with closing(sqlite3.connect(database)) as db:
                self.assertEqual(db.execute("SELECT author FROM books WHERE title = 'Example'").fetchall(), [("Author",)])
            self.assertTrue(list((library / "Books/Barcode/by-book").glob("*.png")))
            listing = self.run_cli(script, "9", "1", "", "8", "", "q")
            self.assertIn("No books are currently on loan.", listing)

    def test_invalid_payments_preserve_the_balance(self):
        with tempfile.TemporaryDirectory() as directory:
            script = Path(directory) / "payment.py"
            shutil.copyfile(BUILDS / "Restaurant/payment.py", script)
            self.run_cli(script, "2", "1", "0.1", "", "2", "1", "0.2", "",
                         "3", "1", "-2", "", "2", "1", "NaN", "", "q")
            self.assertIn("Account for Table 1: 0.3", self.run_cli(script, "1", "", "q"))
            history = self.run_cli(script, "5", "1", "", "q")
            self.assertEqual(history.count(" | Add:"), 2)
            self.assertNotIn(" | Remove:", history)

    def test_invalid_legacy_balance_file_is_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            script = Path(directory) / "payment.py"
            shutil.copyfile(BUILDS / "Restaurant/payment.py", script)
            record = script.with_name("record.txt")
            record.write_text("invalid\n")
            self.assertIn("Could not load", self.run_cli(script, "q"))
            self.assertEqual(record.read_text(), "invalid\n")

    def test_table_history_survives_restart_and_stays_separate(self):
        with tempfile.TemporaryDirectory() as directory:
            script = Path(directory) / "payment.py"
            shutil.copyfile(BUILDS / "Restaurant/payment.py", script)
            script.with_name("record.txt").write_text("0\n10.50\n")
            self.assertIn("No transactions recorded", self.run_cli(script, "5", "1", "", "q"))
            self.run_cli(script, "2", "1", "2.25", "", "2", "2", "8", "", "3", "1", "1.20", "",
                         "3", "1", "100", "", "q")
            history = self.run_cli(script, "5", "1", "", "q")
            entries = [line.split(" | ", 1)[1] for line in history.splitlines() if " | " in line]
            self.assertEqual(entries, ["Add: 2.25 | Balance: 12.75", "Remove: 1.20 | Balance: 11.55"])
            self.assertIn("Add: 8 | Balance: 8", self.run_cli(script, "5", "2", "", "q"))
            self.assertIn("Invalid table number", self.run_cli(script, "5", "20", "", "q"))

    def test_triangle_accepts_any_side_order_and_rejects_degenerate_sides(self):
        self.assertIn("One angle", self.run_cli(MATH / "triangle.py", "5", "3", "4"))
        self.assertIn("cannot form", self.run_cli(MATH / "triangle.py", "1", "2", "3"))

    def test_zero_divisor_allows_frequency_calculation_to_continue(self):
        for operation in ["/", "%", "//"]:
            with self.subTest(operation=operation):
                output = self.run_cli(MATH / "math_and_frequency.py", "1", "0", operation, "20")
                self.assertIn("Error: Division by zero", output)
                self.assertIn("Audio Frequency", output)

    def test_derivative_accepts_math_and_handles_invalid_expressions(self):
        script = MATH / "derivatives.py"
        self.assertIn("2*x + cos(x)", self.run_cli(script, "x^2 + sin(x)"))
        self.assertIn("valid mathematical expression", self.run_cli(script, "x +"))
