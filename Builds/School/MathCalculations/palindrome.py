import os

TR = os.environ.get("PYTHONCITY_LANG") == "tr"

num = input("Bir sayı girin: " if TR else "Enter a number: ")

if num == num[::-1]:
    print("Sayı palindromdur." if TR else "The number is a palindrome")
else:
    print("Sayı palindrom değildir." if TR else "The number is not a palindrome")