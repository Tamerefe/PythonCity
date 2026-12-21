import os
import periodictable
from colorama import init, Fore, Style

TR = os.environ.get("PYTHONCITY_LANG") == "tr"


init()

try:
    atomicNo = int(input("Atom numarası: " if TR else "Enter atomic number: "))
    if atomicNo < 1:
        raise ValueError
    element = periodictable.elements[atomicNo]
except (ValueError, IndexError, KeyError, OverflowError):
    print("Geçerli bir atom numarası girin." if TR else "Please enter a valid atomic number.")
else:
    print(Fore.GREEN + "Element:", Fore.YELLOW + element.name)
    print(Fore.GREEN + ("Simge:" if TR else "Symbol:"), Fore.YELLOW + element.symbol)
    print(Fore.GREEN + ("Atom ağırlığı:" if TR else "Atomic Weight:"), Fore.YELLOW + str(element.mass))
    print(Fore.GREEN + ("Yoğunluk:" if TR else "Density:"), Fore.YELLOW + str(element.density))
    print(Fore.GREEN + ("İzotoplar:" if TR else "Isotopes:"), Fore.YELLOW + str(element.isotopes))
    print(Style.RESET_ALL)
