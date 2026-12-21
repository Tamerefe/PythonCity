import os
import random
import calendar
from termcolor import colored

TR = os.environ.get("PYTHONCITY_LANG") == "tr"


# Random name and country pools
names_male = ["Ahmet", "Mehmet", "Can", "Ali", "Murat"]
names_female = ["Ayşe", "Fatma", "Elif", "Zeynep", "Merve"]
countries = ["Türkiye", "Almanya", "Japonya", "ABD", "İngiltere"] if TR else ["Turkey", "Germany", "Japan", "USA", "England"]

# List of random events (Updated for new stats)
events = [
    ("Boşanıyorsunuz. İkiniz de evden ayrılmak istemediniz." if TR else "You are getting divorced. For fun, neither spouse leaves the house.", 0, -2000, -20, 0, -10, 0, 0, -5),
    ("İflas ettiniz! Sadece 200 TL kaldı." if TR else "Bankruptcy! You only have 200 TL left.", 0, -3000, -30, 0, 0, 0, 0, 0),
    ("Büyük bir yangında eviniz hasar gördü." if TR else "A big fire breaks out, your house is damaged.", -40, -5000, -50, 0, -5, -10, 0, 0),
    ("Hastalandınız. Bir gün işe veya okula gidemediniz." if TR else "Sick day: You don't go to work/school for a day.", -10, 0, 0, 0, 0, -5, -5, 0),
    ("Bir çocuk evlat edindiniz." if TR else "You adopted a child.", 0, -1000, 20, 0, 10, 0, 0, 0),
    ("Aldatıldınız!" if TR else "You were cheated on!", 0, 0, -30, 0, -15, 0, 0, 0),
    ("İşinizi kaybettiniz. Yeni bir meslek seçmeniz gerekiyor." if TR else "You lost your job, you have to choose a new career.", 0, -2000, -20, 0, 0, -20, 0, 0),
    ("Yeni bir eve taşındınız." if TR else "You moved to a new house.", 0, -3000, 10, 0, 5, 0, 0, 0),
    ("Evinizde bir odayı yeniden dekore ettiniz." if TR else "You redecorated a room in your house.", 0, -500, 15, 0, 0, 0, 0, 10),
    ("Orta yaş krizinde tüm paranızı eğlence, kıyafet ve arabalara harcadınız." if TR else "Midlife crisis: You spent all your money on fun, clothes, cars.", 0, -5000, 30, 0, 0, 0, 0, 0),
    ("Parti verdiniz!" if TR else "You threw a party!", 0, -1000, 20, 0, 15, 0, 0, 0),
    ("Ailenizle dans ettiniz." if TR else "You danced with your family.", 0, 0, 10, 0, 10, 0, 0, 5),
    ("Saçınızın şeklini ve rengini değiştirdiniz." if TR else "You got a new hairstyle and color.", 0, -500, 5, 0, 0, 0, 0, 0),
    ("Bir bebek evlat edindiniz." if TR else "You adopted a baby.", 0, -1000, 20, 0, 0, 0, 0, 0),
    ("Bir arkadaşınızla okuldan kaçtınız." if TR else "You skipped school with a friend.", 0, 0, -10, 0, 0, 0, 0, 0),
    ("Havuz partisi verdiniz." if TR else "You threw a pool party.", 0, -500, 15, 0, 10, 0, 0, 5),
    ("Tüm ailenizle birlikte yemek yediniz." if TR else "You had breakfast, lunch, or dinner with your whole family.", 0, 0, 10, 0, 5, 0, 0, 0),
    ("Yüzünüze havai fişek isabet etti." if TR else "A firework hit your face.", -20, 0, -10, 0, 0, 0, -10, 0),
    ("Bir bayram seçip evi süslediniz." if TR else "You chose a holiday and decorated the house like a holiday.", 0, -500, 20, 0, 5, 0, 0, 0),
    ("Tatile çıktınız." if TR else "You went on vacation.", 0, -3000, 30, 0, 10, 0, 0, 0),
    ("Evinize bir misafir taşındı." if TR else "A guest moved into your house.", 0, 0, 10, 0, 10, 0, 0, 0),
    ("Zorunlu askerliğe çağrıldınız." if TR else "You were forcibly conscripted.", -10, 0, 0, 0, 0, 10, 20, 0),
    ("Biriyle düello yaptınız." if TR else "You dueled with someone.", -15, 0, -10, 0, 0, 0, 10, 0),
    ("Soyuldunuz!" if TR else "You were robbed!", 0, -500, -20, 0, 0, -5, 0, 0),
    ("Parkta piknik yaptınız." if TR else "You had a picnic in the park.", 0, -100, 10, 0, 5, 0, 0, 5),
    ("Kitap yazdınız." if TR else "You wrote a book.", 0, 500, 20, 10, 0, 0, 0, 5),  # Intelligence increases
    ("Yazar oldunuz ve kitaplarınızdan para kazandınız." if TR else "You became an author and earned money from your books.", 0, 1000, 20, 10, 0, 10, 0, 5),  # Intelligence and career increase
    ("Serbest bir iş alıp para kazandınız." if TR else "You took a freelance job and earned money.", 0, 1500, 20, 0, 0, 15, 0, 0),  # Career increases
    ("İnternette çalışarak para kazandınız." if TR else "You earned money from an online job.", 0, 2000, 15, 0, 0, 10, 0, 0),  # Career increases
    ("Piyangodan büyük ikramiye kazandınız!" if TR else "You won a big prize from the lottery!", 0, 10000, 40, 0, 0, 0, 0, 0),  # Only money
    ("YouTube videonuz çok izlendi ve para kazandınız." if TR else "You made a YouTube video that went viral and earned money.", 0, 3000, 25, 0, 10, 10, 0, 0),  # Social skill and career increase
    ("Borsaya yatırım yapıp para kazandınız." if TR else "You invested in the stock market and earned money.", 0, 5000, 30, 0, 0, 15, 0, 0),  # Career increases
    ("Bir komşunuza yardım ettiniz ve para aldınız." if TR else "You helped a neighbor and got paid.", 0, 800, 15, 0, 10, 0, 0, 5),
    ("İş kurdunuz ve başarılı olup para kazandınız." if TR else "You started a business and succeeded, earning money.", 0, 7000, 35, 0, 0, 20, 0, 0),  # Career increases
    ("Yemek sipariş ettiniz ve pizzayı getiren kişiyle flört ettiniz." if TR else "You ordered food and flirted with the pizza delivery person.", 0, 0, 15, 0, 10, 0, 0, 0),
    ("Bir komşunuzu eve davet edip bir odaya kilitlediniz." if TR else "You invited a neighbor to your house and locked them in a room.", 0, 0, -30, 0, -20, 0, 0, 0),
    ("Biriyle buluşmaya çıktınız." if TR else "You went on a date.", 0, -200, 20, 0, 10, 0, 0, 0),
    ("Mahalle etkinliğinde yeni arkadaşlar edindiniz." if TR else "You attended a community event and made new friends.", 0, 0, 20, 0, 10, 0, 0, 0),
    ("Kişisel gelişim kitabı okudunuz. Zekânız ve mutluluğunuz arttı." if TR else "You read a self-improvement book, increasing your intelligence and happiness.", 0, 0, 15, 10, 0, 0, 0, 0),  # Intelligence increases
    ("Gardırobunuzu yenileyip kendi tarzınızı yarattınız." if TR else "You changed all your clothes and created a new style.", 0, -500, 10, 0, 5, 0, 0, 0),
    ("Balık tuttunuz ve duvara astınız." if TR else "You caught a fish and hung it on the wall.", 0, -100, 5, 0, 0, 0, 0, 5),  # Hobby increases
    ("YouTube kanalı açıp para kazanmaya başladınız." if TR else "You started a YouTube channel and started earning money.", 0, 1000, 20, 0, 10, 15, 0, 0),  # Social skill and career increase
    ("Blog açtınız ve geliriniz arttı." if TR else "You started a blog and your earnings increased.", 0, 2000, 15, 10, 0, 10, 0, 0),  # Intelligence and career increase
]

class Character:
    def __init__(self):
        # Random gender selection
        self.gender = random.choice(["Male", "Female"])
        
        # Name selection from the pool according to gender
        if self.gender == "Male":
            self.name = random.choice(names_male)
        else:
            self.name = random.choice(names_female)
        
        # Random country selection
        self.country = random.choice(countries)
        
        # Age starts from 0
        self.age = 0  
        
        # Values like Health, Money, Happiness are assigned randomly
        self.health = random.randint(50, 100)  # Health between 50-100
        self.money = random.randint(1000, 10000)  # Money between 1000-10000 TL
        self.happiness = random.randint(20, 80)  # Happiness between 20-80
        self.intelligence = random.randint(0, 100)  # Intelligence between 0-100
        self.social_skill = random.randint(0, 100)  # Social skill between 0-100
        self.career_experience = random.randint(0, 100)  # Career experience between 0-100
        self.physical_strength = random.randint(0, 100)  # Physical strength between 0-100
        self.hobby_skill = random.randint(0, 100)  # Hobby skill between 0-100

    def show_status(self):
        print(f"\n--- {self.name} · Durum ---" if TR else f"\n--- {self.name}'s Status ---")
        gender = "Erkek" if self.gender == "Male" else "Kadın"
        print(f"Cinsiyet: {gender}" if TR else f"Gender: {self.gender}")
        print(f"Ülke: {self.country}" if TR else f"Country: {self.country}")
        print(f"Yaş: {self.age}" if TR else f"Age: {self.age}")
        print(f"Sağlık: {self.health}" if TR else f"Health: {self.health}")
        print(f"Para: {self.money} TL" if TR else f"Money: {self.money} TL")
        print(f"Mutluluk: {self.happiness}" if TR else f"Happiness: {self.happiness}")
        print(f"Zekâ: {self.intelligence}" if TR else f"Intelligence: {self.intelligence}")
        print(f"Sosyal beceri: {self.social_skill}" if TR else f"Social Skill: {self.social_skill}")
        print(f"İş deneyimi: {self.career_experience}" if TR else f"Career Experience: {self.career_experience}")
        print(f"Fiziksel güç: {self.physical_strength}" if TR else f"Physical Strength: {self.physical_strength}")
        print(f"Hobi becerisi: {self.hobby_skill}" if TR else f"Hobby Skill: {self.hobby_skill}")
        print("----------------------------\n")

    def is_alive(self):
        return self.health > 0

class LifeSimulation:
    def __init__(self, character):
        self.character = character
    
    def play_turn(self):
        if not self.character.is_alive():
            print("Karakteriniz hayatını kaybetti. Oyun bitti!" if TR else "Your character is not alive. Game over!")
            return False

        self.character.age += 1
        print(f"\n{self.character.age} yaşına girdiniz." if TR else f"\nYou turned {self.character.age} years old.")
        
        # Display the holiday calendar for the current month
        self.display_calendar()

        # Generate random events
        event = random.choice(events)
        self.process_event(event)
        return self.character.is_alive()
    
    def process_event(self, event):
        description, health_change, money_change, happiness_change, intelligence_change, social_change, career_change, strength_change, hobby_change = event
        print(f"Olay: {description}" if TR else f"Event: {description}")
        
        # Update character attributes
        self.character.health += health_change
        self.character.money += money_change
        self.character.happiness += happiness_change
        self.character.intelligence += intelligence_change
        self.character.social_skill += social_change
        self.character.career_experience += career_change
        self.character.physical_strength += strength_change
        self.character.hobby_skill += hobby_change
        
        # Check limits
        self.character.health = max(0, min(100, self.character.health))
        self.character.happiness = max(0, min(100, self.character.happiness))
        self.character.intelligence = max(0, min(100, self.character.intelligence))
        self.character.social_skill = max(0, min(100, self.character.social_skill))
        self.character.career_experience = max(0, min(100, self.character.career_experience))
        self.character.physical_strength = max(0, min(100, self.character.physical_strength))
        self.character.hobby_skill = max(0, min(100, self.character.hobby_skill))
        
        # Show character status
        self.character.show_status()

    def display_calendar(self):
        year = 2023  # Fixed year for simplicity
        month = random.randint(1, 12)  # Random month

        cal = calendar.TextCalendar(calendar.SUNDAY)
        month_calendar = cal.formatmonth(year, month).split('\n')

        holidays = {
            (1, 1): 'blue',  # New Year's Day
            (4, 23): 'red',  # National Sovereignty and Children's Day
            (5, 1): 'blue', # Labour and Solidarity Day
            (5, 19): 'red', # Commemoration of Atatürk, Youth and Sports Day
            (7, 15): 'blue', # Democracy and National Unity Day
            (8, 30): 'red', # Victory Day
            (10, 29): 'yellow', # Republic Day
        }

        for i, week in enumerate(month_calendar):
            for day in range(1, 32):
                if (month, day) in holidays:
                    color = holidays[(month, day)]
                    day_str = f"{day:2}"
                    if f" {day_str} " in f" {week} ":
                        week = week.replace(day_str, colored(day_str, color))
            month_calendar[i] = week

        print('\n'.join(month_calendar))

# Main game loop
def main():
    print("MyLifeSim'e hoş geldiniz!" if TR else "Welcome to My Life Simulation!")
    print("İlerlemek için Enter'a basın, çıkmak için q yazın." if TR else "Press Enter to continue, type 'q' to quit")
    
    # Create character
    character = Character()
    simulation = LifeSimulation(character)
    
    # Show initial character status
    character.show_status()
    
    # Game loop
    while simulation.play_turn():  # Infinite loop, will exit when 'q' is entered
        user_input = input("Bir yıl ilerle: " if TR else "Advance the year: ")
        if user_input.lower() == 'q':  # If 'q' is typed, break the loop
            break
    
    print("Oyun bitti." if TR else "Game over.")

# Start the game
if __name__ == "__main__":
    main()
