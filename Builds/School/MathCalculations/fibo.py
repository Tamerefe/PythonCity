import os

TR = os.environ.get("PYTHONCITY_LANG") == "tr"

try:
    first = int(input("İlk Fibonacci sayısı: " if TR else "Select first Fibonacci number: "))
    second = int(input("İkinci Fibonacci sayısı: " if TR else "Select second Fibonacci number: "))
except ValueError:
    print("Tam sayı girin." if TR else "Please enter whole numbers.")
else:
    for _ in range(30):
        print(first)
        first, second = second, first + second
