import os

TR = os.environ.get("PYTHONCITY_LANG") == "tr"

def hipo(a, b, c):
	a, b, c = sorted((a, b, c))
	if a**2 + b**2 == c**2:
		return ("Bu üçgenin bir açısı 90 derecedir!" if TR else "One angle of this triangle is 90 degrees!")
	else:
		return ("Bu üçgenin dik açısı yoktur." if TR else "No angle of this triangle is 90 degrees!")

def triangle_type(a, b, c):
	if a == b == c:
		return ("Bu bir eşkenar üçgendir." if TR else "This is an equilateral triangle.")
	elif a == b or b == c or a == c:
		return ("Bu bir ikizkenar üçgendir." if TR else "This is an isosceles triangle.")
	else:
		return ("Bu bir çeşitkenar üçgendir." if TR else "This is a scalene triangle.")

def perimeter(a, b, c):
	return a + b + c

try:
    a = int(input("Birinci kenar: " if TR else 'Enter the first side: '))
    b = int(input("İkinci kenar: " if TR else 'Enter the second side: '))
    c = int(input("Üçüncü kenar: " if TR else 'Enter the third side: '))
except ValueError:
    print("Kenar uzunluklarını tam sayı olarak girin." if TR else "Please enter whole-number side lengths.")
else:
    shortest, middle, longest = sorted((a, b, c))
    if shortest <= 0 or shortest + middle <= longest:
        print("Bu kenarlar bir üçgen oluşturamaz." if TR else "These sides cannot form a triangle.")
    else:
        print(hipo(a, b, c))
        print(triangle_type(a, b, c))
        print(f"Üçgenin çevresi: {perimeter(a, b, c)}" if TR else f"The perimeter of the triangle is: {perimeter(a, b, c)}")
