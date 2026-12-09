import periodictable
from colorama import init, Fore, Style

init()

try:
    atomicNo = int(input("Enter atomic number: "))
    if atomicNo < 1:
        raise ValueError
    element = periodictable.elements[atomicNo]
except (ValueError, IndexError, KeyError, OverflowError):
    print("Please enter a valid atomic number.")
else:
    print(Fore.GREEN + "Element:", Fore.YELLOW + element.name)
    print(Fore.GREEN + "Symbol:", Fore.YELLOW + element.symbol)
    print(Fore.GREEN + "Atomic Weight:", Fore.YELLOW + str(element.mass))
    print(Fore.GREEN + "Density:", Fore.YELLOW + str(element.density))
    print(Fore.GREEN + "Isotopes:", Fore.YELLOW + str(element.isotopes))
    print(Style.RESET_ALL)
