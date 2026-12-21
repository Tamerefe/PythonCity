import os

TR = os.environ.get("PYTHONCITY_LANG") == "tr"

def display_menu():
    print("1. Hayvan kayıtlarını göster" if TR else "1. View Animal Directory")
    print("2. Hayvan ekle" if TR else "2. Add Animal")
    print("3. Hayvan sil" if TR else "3. Delete Animal")
    print("4. Hayvan kaydını güncelle" if TR else "4. Update Animal")
    print("5. Hayvan yaşı hesapla" if TR else "5. Calculate Animal Age")
    print("6. Çıkış" if TR else "6. Exit")

def display_directory(directory):
    for animal, details in directory.items():
        print(f"Hayvan: {animal}" if TR else f"Animal: {animal}")
        for type, info in details.items():
            label = {"Species": "Tür", "Age": "Yaş", "Owner": "Sahibi"}.get(type, type) if TR else type
            print(f"  {label}: {info}")

def add_animal(directory):
    animal = input("Hayvanın adı: " if TR else "New Animal Name: ")
    species = input("Tür: " if TR else "Species: ")
    age = input("Yaş: " if TR else "Age: ")
    owner = input("Sahibi: " if TR else "Owner: ")
    directory[animal] = {"Species": species, "Age": age, "Owner": owner}
    print(f"{animal} kayıtlara eklendi." if TR else f"{animal} added to the directory.")

def delete_animal(directory):
    animal = input("Silinecek hayvanın adı: " if TR else "Name of Animal to Delete: ")
    if animal in directory:
        del directory[animal]
        print(f"{animal} kayıtlardan silindi." if TR else f"{animal} deleted from the directory.")
    else:
        print("Hayvan bulunamadı!" if TR else "Animal Not Found!")

def update_animal(directory):
    animal = input("Güncellenecek hayvanın adı: " if TR else "Name of Animal to Update: ")
    if animal in directory:
        species = input("Yeni tür: " if TR else "New Species: ")
        age = input("Yeni yaş: " if TR else "New Age: ")
        owner = input("Yeni sahibi: " if TR else "New Owner: ")
        directory[animal] = {"Species": species, "Age": age, "Owner": owner}
        print(f"{animal} kaydı güncellendi." if TR else f"{animal}'s information updated.")
    else:
        print("Hayvan bulunamadı!" if TR else "Animal Not Found!")

def read_age(prompt):
    while True:
        try:
            age = int(input(prompt))
            if age > 0:
                return age
        except ValueError:
            pass
        print("Yaşı pozitif bir tam sayı olarak girin." if TR else "Enter a positive whole-number age.")

def calculate_animal_age():
    animalage = input("Tür seçin: D · Köpek, C · Kedi, R · Tavşan, B · Kuş, H · Hamster, F · Balık: " if TR else "To calculate the age of your chosen animal:\nPress 'D' for dog \nPress 'C' for cat\
                      \nPress 'R' for rabbit\nPress 'B' for bird\nPress 'H' for hamster\nPress 'F' for fish \n: ").lower()

    if animalage == "d":
        gvmepet = read_age("Hayvanınız kaç yaşında: " if TR else "How old is your pet: ")
        if gvmepet == 1:
            print(("İnsan yaşına göre yaşı: 15" if TR else "Dog's age relative to human age is 15"))
        elif gvmepet == 2:
            print(("İnsan yaşına göre yaşı: 24" if TR else "Dog's age relative to human age is 24"))
        elif gvmepet > 2:   
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Dog's age relative to human age is {0}").format((gvmepet-2)*4 + 24))
    elif animalage == "c":
        gvmepet = read_age("Hayvanınız kaç yaşında: " if TR else "How old is your pet: ")
        if gvmepet == 1:
            print(("İnsan yaşına göre yaşı: 15" if TR else "Cat's age relative to human age is 15"))
        elif gvmepet == 2:
            print(("İnsan yaşına göre yaşı: 25" if TR else "Cat's age relative to human age is 25"))
        elif gvmepet > 2:
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Cat's age relative to human age is {0}").format((gvmepet-2)*4 + 25))
    elif animalage == "r":
        gvmepet = read_age("Hayvanınız kaç yaşında: " if TR else "How old is your pet: ")
        print(("İnsan yaşına göre yaşı: {0}" if TR else "Rabbit's age relative to human age is {0}").format((gvmepet*8)+12))
    elif animalage == "b":
        gvmepetname = input("Kuş türü: B · Muhabbet kuşu, P · Papağan, C · Kanarya: " if TR else "What type of bird: \nPress 'B' for budgerigar\nPress 'P' for parrot\nPress 'C' for canary\n: ").lower()
        gvmepet = read_age("Hayvanınız kaç yaşında: " if TR else "How old is your pet: ")
        if gvmepetname == "b":
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Budgerigar's age relative to human age is {0}").format((gvmepet*6)+10))
        elif gvmepetname == "p":
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Parrot's age relative to human age is {0}").format((gvmepet*2)+2))
        elif gvmepetname == "c":
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Canary's age relative to human age is {0}").format((gvmepet*8)+10))
    elif animalage == "h":
        print("Hamster yaşı ay olarak hesaplanır." if TR else "Information! The ages of the hamsters are calculated in months, and the value you will write here is in months.")
        gvmepet = read_age("Hayvanınız kaç aylık: " if TR else "How old is your pet (in months): ")
        if 3 >= gvmepet > 0:
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Hamster's age relative to human age is {0}").format(((gvmepet-1.5)*6)+17))
        elif 12 >= gvmepet > 3:
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Hamster's age relative to human age is {0}").format((gvmepet*4)+10))
        elif 24 >= gvmepet > 12:
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Hamster's age relative to human age is {0}").format((gvmepet*1)+46))
        elif gvmepet > 24:
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Hamster's age relative to human age is {0} ").format((gvmepet*1.5)+46))
    elif animalage == "f":
        gvmepetname = input("Balık türü: P · Pirana, K · Koi, J · Japon balığı, L · Küçük balık: " if TR else "What type of fish: \nPress 'P' for piranha\nPress 'K' for koi\nPress 'J' for japanese fish\
            \nPress 'L' for little fishes \n: ").lower()
        gvmepet = read_age("Hayvanınız kaç yaşında: " if TR else "How old is your pet: ")
        if gvmepetname == "p":
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Piranha's age relative to human age is {0}").format((gvmepet*8)+2))
        elif gvmepetname == "k":
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Koi's age relative to human age is {0}").format((gvmepet*3)+3))
        elif gvmepetname == "j":
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Japanese fish's age relative to human age is {0}").format((gvmepet*8)+10))
        elif gvmepetname == "l":
            print(("İnsan yaşına göre yaşı: {0}" if TR else "Little fish's age relative to human age is {0}").format(((gvmepet-1)*40)+30))
    else:
        print("Bu hayvan türü henüz desteklenmiyor." if TR else "We will also add other animal age calculations in the future.")

directory = {
    "animal1": {"Species": "Dog", "Age": "5", "Owner": "John Doe"},
    "animal2": {"Species": "Cat", "Age": "3", "Owner": "Jane Smith"},
    "animal3": {"Species": "Rabbit", "Age": "2", "Owner": "Alice Johnson"},
    "animal4": {"Species": "Parrot", "Age": "4", "Owner": "Bob Brown"},
    "animal5": {"Species": "Hamster", "Age": "1", "Owner": "Charlie Davis"},
    "animal6": {"Species": "Fish", "Age": "1", "Owner": "Diana Evans"},
    "animal7": {"Species": "Dog", "Age": "6", "Owner": "Eve Foster"},
    "animal8": {"Species": "Cat", "Age": "4", "Owner": "Frank Green"},
    "animal9": {"Species": "Rabbit", "Age": "3", "Owner": "Grace Harris"},
    "animal10": {"Species": "Parrot", "Age": "5", "Owner": "Henry Irving"}
}

while True:
    display_menu()
    choice = input("Seçiminiz: " if TR else "Your Choice: ")

    if choice == "1":
        display_directory(directory)
    elif choice == "2":
        add_animal(directory)
    elif choice == "3":
        delete_animal(directory)
    elif choice == "4":
        update_animal(directory)
    elif choice == "5":
        calculate_animal_age()
    elif choice == "6":
        print("Çıkış yapılıyor..." if TR else "Exiting...")
        break
    else:
        print("Geçersiz seçim. Tekrar deneyin." if TR else "Invalid choice, please try again.")

    input("Ana menüye dönmek için Enter'a basın." if TR else "Press Enter to Return to Main Menu")
