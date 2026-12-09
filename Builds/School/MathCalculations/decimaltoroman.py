def decimal(num):
    roman = ''
    roman_numerals = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
    ]
    for value, numeral in roman_numerals:
        count, num = divmod(num, value)
        roman += numeral * count
    return roman

try:
    decimaln = int(input("Enter a number from 1 to 3999: "))
    if not 1 <= decimaln <= 3999:
        raise ValueError
except ValueError:
    print("Please enter a whole number from 1 to 3999.")
else:
    print(decimal(decimaln))
