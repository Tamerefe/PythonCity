import os

TR = os.environ.get("PYTHONCITY_LANG") == "tr"

def adding(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def dividing(x, y):
    return x / y

def power(x, y):
    return x ** y

def modulus(x, y):
    return x % y

def floor_division(x, y):
    return x // y

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Geçersiz giriş. Bir sayı girin." if TR else "Invalid input. Please enter a number.")

def get_operation():
    operations = ["+", "-", "*", "/", "**", "%", "//"]
    while True:
        op = input("İşlem seçin (+, -, *, /, **, %, //): " if TR else "Choose an operation (+, -, *, /, **, %, //): ")
        if op in operations:
            return op
        print("Geçersiz işlem. +, -, *, /, **, %, // arasından seçin." if TR else "Invalid operation. Please choose from +, -, *, /, **, %, //.")

def check_frequency(fr):
    if 20 <= fr <= 20000:
        return ("Ses frekansı" if TR else "Audio Frequency")
    elif 30000 <= fr <= 300000000:
        return ("Radyo frekansı" if TR else "Radio Frequency")
    else:
        return ("Geçersiz frekans" if TR else "Not a valid frequency")

a = get_number("İlk sayı: " if TR else "Enter the first number: ")
b = get_number("İkinci sayı: " if TR else "Enter the second number: ")
c = get_operation()

operations = {
    "+": adding, "-": subtract, "*": multiply, "/": dividing,
    "**": power, "%": modulus, "//": floor_division,
}
try:
    print(("Sonuç:" if TR else "Result:"), operations[c](a, b))
except ZeroDivisionError:
    print("Hata: Sıfıra bölme" if TR else "Error: Division by zero")
except OverflowError:
    print("Hata: Sonuç çok büyük" if TR else "Error: Result is too large")

try:
    fr = float(input("Frekansı girin: " if TR else "Enter the frequency: "))
    print(check_frequency(fr))
except ValueError:
    print("Geçerli bir sayı girin." if TR else "Please enter a valid number")