import os

TR = os.environ.get("PYTHONCITY_LANG") == "tr"

allNumb = []

while True:
    try:
        numb = int(input("Kaç sayı karşılaştırılacak: " if TR else "How many numbers do you want to compare: "))
        if numb > 0:
            break
    except ValueError:
        pass
    print("Pozitif bir tam sayı girin." if TR else "Please enter a positive whole number.")

for nb in range(1, numb + 1):
    try:
        number = float(input(f"{nb}. sayıyı girin: " if TR else f"Write the {nb}. number: "))
        allNumb.append(number)
    except ValueError:
        print(f"{nb}. sayı geçersiz. Program kapanıyor." if TR else f"Invalid input for the {nb}. number. Exiting the program.")
        exit()

maxi = max(allNumb)
mini = min(allNumb)

if mini != 0:
    timis = maxi / mini
else:
    timis = ("tanımsız (sıfıra bölme)" if TR else "undefined (division by zero)")

print(("En büyük sayı = " if TR else "Largest of the given numbers = "),maxi,
("\nEn küçük sayı = " if TR else "\nSmallest of the given numbers = "),mini,
("\nEn büyüğün en küçüğe oranı = " if TR else "\nThe ratio of largest to smallest = "),timis)
