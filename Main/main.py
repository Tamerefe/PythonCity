import os
import sys
import subprocess

TR = os.environ.get("PYTHONCITY_LANG") == "tr"


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PLACES = {
    "1": ("Cinema", "Builds/Cinema/cinema.py"),
    "2": ("Restaurant", "Builds/Restaurant/payment.py"),
    "3": ("Library", "Builds/Library/lib.py"),
    "4": ("Pastry", "Builds/Pastry/store.py"),
    "5": ("Veterinary", "Builds/Veterinary/animal.py"),
    "6": ("School", None),
    "7": ("Consulate", "Builds/Consulate/maps.py"),
    "8": ("Bot", "Bot/sim.py"),
}

def exec_script(relative_path):
    script_path = os.path.join(BASE_DIR, *relative_path.split('/'))
    try:
        # Run with the script's directory as its CWD
        cwd = os.path.dirname(script_path)
        subprocess.run([sys.executable, script_path], cwd=cwd, check=True)
    except (OSError, subprocess.CalledProcessError) as e:
        print(f"Error running application: {e}")
        input("Devam etmek için Enter'a basın..." if TR else "Press Enter to continue...")

def show_menu():
    print("Welcome to PythonCity!")
    print("Choose an application to run:")
    for key, (name, _) in PLACES.items():
        print(f"{key}. {name}")
    print("0. Exit")

def run_application(choice):
    if choice == '6':
        school_menu()
    elif choice in PLACES:
        exec_script(PLACES[choice][1])
    elif choice == '0':
        print("Exiting...")
        sys.exit()
    else:
        print("Invalid choice. Please try again.")

def school_menu():
    print("Okul uygulamaları:" if TR else "School Applications:")
    print("1. Not hesaplama" if TR else "1. Grade Generator")
    print("2. Matematik" if TR else "2. Math Calculations")
    print("3. Periyodik tablo" if TR else "3. Periodic Table")
    choice = input("Seçiminiz: " if TR else "Enter your choice: ").strip()
    if choice == '1':
        exec_script('Builds/School/GradeGenerator/generator.py')
    elif choice == '2':
        math_calculations_menu()
    elif choice == '3':
        exec_script('Builds/School/PeriodicTable/peri.py')
    else:
        print("Geçersiz seçim. Ana menüye dönülüyor." if TR else "Invalid choice. Returning to main menu.")

def math_calculations_menu():
    print("Matematik:" if TR else "Math Calculations:")
    print("1. Romen rakamları" if TR else "1. Decimal to Roman")
    print("2. Türev" if TR else "2. Derivatives")
    print("3. Fibonacci dizisi" if TR else "3. Fibonacci")
    print("4. Logaritmik integral" if TR else "4. Logarithmic Integration")
    print("5. Hesap makinesi ve frekans" if TR else "5. Basic Math and Frequency")
    print("6. En büyük ve en küçük sayı" if TR else "6. Maximus Minimus")
    print("7. Palindrom" if TR else "7. Palindrome")
    print("8. Üçgen özellikleri" if TR else "8. Triangle Details")
    choice = input("Seçiminiz: " if TR else "Enter your choice: ").strip()
    if choice == '1':
        exec_script('Builds/School/MathCalculations/decimaltoroman.py')
    elif choice == '2':
        exec_script('Builds/School/MathCalculations/derivatives.py')
    elif choice == '3':
        exec_script('Builds/School/MathCalculations/fibo.py')
    elif choice == '4':
        exec_script('Builds/School/MathCalculations/logaritmic.py')
    elif choice == '5':
        exec_script('Builds/School/MathCalculations/math_and_frequency.py')
    elif choice == '6':
        exec_script('Builds/School/MathCalculations/MaximusMinimusSikitus.py')
    elif choice == '7':
        exec_script('Builds/School/MathCalculations/palindrome.py')
    elif choice == '8':
        exec_script('Builds/School/MathCalculations/triangle.py')
    else:
        print("Geçersiz seçim. Ana menüye dönülüyor." if TR else "Invalid choice. Returning to main menu.")

if __name__ == "__main__":
    if "--school" in sys.argv:
        school_menu()
        sys.exit()
    if "--cli" not in sys.argv:
        from city import launch
        sys.exit(launch(BASE_DIR, PLACES))
    while True:
        show_menu()
        choice = input("Seçiminiz: " if TR else "Enter your choice: ").strip()
        run_application(choice)
