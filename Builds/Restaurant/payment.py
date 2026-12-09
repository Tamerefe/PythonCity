import os
from decimal import Decimal, DecimalException, InvalidOperation
from tempfile import NamedTemporaryFile

import qrcode
from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

tables = {a: 0 for a in range(20)}

def parse_amount(value):
    try:
        amount = Decimal(value)
    except InvalidOperation:
        raise ValueError("Enter a valid amount.") from None
    if not amount.is_finite() or amount < 0:
        raise ValueError("Enter a finite, non-negative amount.")
    return amount

def add():
    try:
        table_no = int(input("Table No: "))
        if table_no not in tables:
            raise ValueError("Invalid table number!")
        amount_to_add = parse_amount(input("Amount to Add: "))
        save_balance(table_no, tables[table_no] + amount_to_add)
        print("Your transaction is complete! Press Enter to return to the main menu!")
    except (ValueError, DecimalException, OSError) as e:
        print(f"Error: {e}")
    input()

def remove():
    try:
        table_no = int(input("Table No: "))
        if table_no not in tables:
            raise ValueError("Invalid table number!")
        amount_to_remove = parse_amount(input("Amount to Remove: "))
        if tables[table_no] < amount_to_remove:
            raise ValueError("The amount to remove cannot be greater than the current amount!")
        save_balance(table_no, tables[table_no] - amount_to_remove)
        print("Your transaction is complete! Press Enter to return to the main menu!")
    except (ValueError, DecimalException, OSError) as e:
        print(f"Error: {e}")
    input()

def check(file_record):
    try:
        with open(file_record) as file:
            data = file.read().splitlines()
        if len(data) > len(tables):
            raise ValueError("Too many tables in the record file.")
        balances = [parse_amount(value) for value in data]
        tables.update(enumerate(balances))
    except FileNotFoundError:
        update(file_record, tables)
        print("First run! Record file created")

def save_balance(table_no, amount):
    balances = tables.copy()
    balances[table_no] = amount
    update(os.path.join(SCRIPT_DIR, "record.txt"), balances)
    tables[table_no] = amount

def update(record_path, balances):
    file = NamedTemporaryFile(mode="w", dir=os.path.dirname(os.path.abspath(record_path)), delete=False)
    try:
        with file:
            for amount in balances.values():
                file.write(f"{amount}\n")
        os.replace(file.name, record_path)
    finally:
        if os.path.exists(file.name):
            os.remove(file.name)

def show_menu():
    print("""
                    Welcome to the Restaurant Account Application

    1) View Tables
    2) Add Account
    3) Remove Account
    4) Menu (QR)
    Q) Exit
    """)

def main():
    record_path = os.path.join(SCRIPT_DIR, "record.txt")
    try:
        check(record_path)
    except (ValueError, OSError) as error:
        print(f"Could not load table balances: {error}")
        return

    while True:
        os.system("cls" if os.name == "nt" else "clear")
        show_menu()
        choice = input("Enter Operation Number: ").strip().lower()

        if choice == "1":
            for table, amount in tables.items():
                print(f"Account for Table {table}: {amount}")
            print("Your transaction is complete! Press Enter to return to the main menu!")
            input()
        elif choice == "2":
            add()
        elif choice == "3":
            remove()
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
            print("Program is closing")
            break
        else:
            print("Invalid choice! Press Enter to return to the main menu!")
            input()

if __name__ == "__main__":
    main()
