try:
    first = int(input("Select first Fibonacci number: "))
    second = int(input("Select second Fibonacci number: "))
except ValueError:
    print("Please enter whole numbers.")
else:
    for _ in range(30):
        print(first)
        first, second = second, first + second
