import os
import sqlite3
from contextlib import closing
from datetime import datetime
from decimal import Decimal, DecimalException, InvalidOperation

import qrcode
from PIL import Image

TR = os.environ.get("PYTHONCITY_LANG") == "tr"


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

TABLE_COUNT = 20

def parse_amount(value):
    try:
        amount = Decimal(value)
    except InvalidOperation:
        raise ValueError("Geçerli bir tutar girin." if TR else "Enter a valid amount.") from None
    if not amount.is_finite() or amount < 0:
        raise ValueError("Sıfır veya daha büyük, sonlu bir tutar girin." if TR else "Enter a finite, non-negative amount.")
    return amount

def initialize(db):
    with db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS balances (table_no INTEGER PRIMARY KEY, amount TEXT NOT NULL)")
        db.execute("""CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY, table_no INTEGER NOT NULL, occurred_at TEXT NOT NULL,
            operation TEXT NOT NULL, amount TEXT NOT NULL, balance TEXT NOT NULL
        )""")
        if db.execute("SELECT 1 FROM balances LIMIT 1").fetchone():
            return
        try:
            with open(os.path.join(SCRIPT_DIR, "record.txt")) as file:
                amounts = [str(parse_amount(line.strip())) for line in file]
        except FileNotFoundError:
            amounts = []
        if len(amounts) > TABLE_COUNT:
            raise ValueError("Kayıt dosyasında çok fazla masa var." if TR else "Too many tables in the record file.")
        amounts.extend(["0"] * (TABLE_COUNT - len(amounts)))
        db.executemany("INSERT INTO balances VALUES (?, ?)", enumerate(amounts))

def read_table():
    table_no = int(input("Masa no: " if TR else "Table No: "))
    if table_no not in range(TABLE_COUNT):
        raise ValueError("Geçersiz masa numarası!" if TR else "Invalid table number!")
    return table_no

def record_transaction(db, operation):
    table_no = read_table()
    prompt = "Eklenecek tutar: " if operation == "Add" else "Düşülecek tutar: "
    amount = parse_amount(input(prompt if TR else f"Amount to {operation}: "))
    with db:
        db.execute("BEGIN IMMEDIATE")
        current, = db.execute("SELECT amount FROM balances WHERE table_no = ?", (table_no,)).fetchone()
        balance = Decimal(current)
        if operation == "Add":
            balance += amount
        else:
            if amount > balance:
                raise ValueError("Düşülecek tutar bakiyeyi aşamaz!" if TR else "The amount to remove cannot be greater than the current amount!")
            balance -= amount
        db.execute("UPDATE balances SET amount = ? WHERE table_no = ?", (str(balance), table_no))
        db.execute(
            "INSERT INTO transactions (table_no, occurred_at, operation, amount, balance) VALUES (?, ?, ?, ?, ?)",
            (table_no, datetime.now().astimezone().isoformat(timespec="seconds"), operation, str(amount), str(balance)),
        )
    print("İşlem tamamlandı!" if TR else "Your transaction is complete!")

def show_history(db):
    table_no = read_table()
    print(f"Masa {table_no} işlem geçmişi" if TR else f"Transaction history for Table {table_no}")
    rows = db.execute(
        "SELECT occurred_at, operation, amount, balance FROM transactions WHERE table_no = ? ORDER BY id",
        (table_no,),
    ).fetchall()
    if not rows:
        print("Bu masada henüz işlem yok." if TR else "No transactions recorded for this table.")
    for timestamp, operation, amount, balance in rows:
        if TR:
            label = "Ekleme" if operation == "Add" else "Düşme"
            print(f"{timestamp} | {label}: {amount} | Bakiye: {balance}")
        else:
            print(f"{timestamp} | {operation}: {amount} | Balance: {balance}")

def show_menu():
    print("""
    Restoran hesapları

    1) Masaları göster
    2) Hesaba tutar ekle
    3) Hesaptan tutar düş
    4) Menü (QR)
    5) Masa işlem geçmişini göster
    Q) Çıkış
    """ if TR else """
                    Welcome to the Restaurant Account Application

    1) View Tables
    2) Add Account
    3) Remove Account
    4) Menu (QR)
    5) View Table Transaction History
    Q) Exit
    """)

def main():
    try:
        with closing(sqlite3.connect(os.path.join(SCRIPT_DIR, "restaurant.db"))) as db:
            initialize(db)
            run_menu(db)
    except (ValueError, OSError, sqlite3.Error) as error:
        print(f"Masa hesapları yüklenemedi: {error}" if TR else f"Could not load table balances: {error}")

def run_menu(db):
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        show_menu()
        choice = input("İşlem numarası: " if TR else "Enter Operation Number: ").strip().lower()

        if choice == "1":
            for table, amount in db.execute("SELECT table_no, amount FROM balances ORDER BY table_no"):
                print(f"Masa {table} bakiyesi: {amount}" if TR else f"Account for Table {table}: {amount}")
            print("Ana menüye dönmek için Enter'a basın." if TR else "Your transaction is complete! Press Enter to return to the main menu!")
            input()
        elif choice in ("2", "3", "5"):
            try:
                if choice == "5":
                    show_history(db)
                else:
                    record_transaction(db, "Add" if choice == "2" else "Remove")
            except (ValueError, DecimalException, sqlite3.Error) as error:
                print(f"Hata: {error}" if TR else f"Error: {error}")
            input("Ana menüye dönmek için Enter'a basın." if TR else "Press Enter to return to the main menu!")
        elif choice == "4":
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,  # Changed to high error correction
                box_size=10,
                border=4,
            )
            qr.add_data("https://www.google.com")
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

            logo_path = os.path.join(SCRIPT_DIR, "logo.png")
            logo = Image.open(logo_path)
            logo = logo.resize((128, 128))

            pos = ((img.size[0] - logo.size[0]) // 2, (img.size[1] - logo.size[1]) // 2)
            img.paste(logo, pos, logo)

            qr_path = os.path.join(SCRIPT_DIR, "qr.png")
            img.save(qr_path)
            img.show()
        elif choice == "q":
            print("Program kapanıyor." if TR else "Program is closing")
            break
        else:
            print("Geçersiz seçim! Menüye dönmek için Enter'a basın." if TR else "Invalid choice! Press Enter to return to the main menu!")
            input()

if __name__ == "__main__":
    main()
