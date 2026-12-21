import os
import emoji
import random
import requests
from urllib.parse import quote
import pkgutil
import importlib.util

# Polyfill pkgutil.find_loader for Python 3.12+ compatibility
if not hasattr(pkgutil, 'find_loader'):
    def find_loader(fullname):
        try:
            spec = importlib.util.find_spec(fullname)
            return spec.loader if spec is not None else None
        except Exception:
            return None
    pkgutil.find_loader = find_loader

from imdb import IMDb, IMDbError

TR = os.environ.get("PYTHONCITY_LANG") == "tr"


def movielist():
    print("Vizyondaki filmler:" if TR else "Current Movie List:")
    movies = {
        "The Lion King": "5🎟️  left",
        "Finding Nemo": "12🎟️  left",
        "Titanic": "3🎟️  left",
        "Jurassic Park": "7🎟️  left",
        "Star Wars": "10🎟️  left",
        "The Matrix": "8🎟️  left",
        "Frozen": "4🎟️  left",
        "Toy Story": "6🎟️  left",
        "Harry Potter": "2🎟️  left",
        "The Godfather": "9🎟️  left"
    }

    for movie, emote in movies.items():
        print(f"{movie}: {emote.replace('left', 'kaldı') if TR else textToEmote(emote)}")
    print("🎟️  kalan bilet sayısını gösterir.\n" if TR else "🎟️  represents the number of tickets left for the movie.\n")

def textToEmote(text):
    return emoji.emojize(text)

def guess_movie_from_emojis():
    movies = {
        "The Lion King": "🦁👑",
        "Finding Nemo": "🔍🐠",
        "Titanic": "🚢💔",
        "Jurassic Park": "🦖🦕",
        "Star Wars": "⭐⚔️",
        "The Matrix": "🕶️🔫",
        "Frozen": "❄️👸",
        "Toy Story": "🤠🧸",
        "Harry Potter": "⚡🧙",
        "The Godfather": "👨‍👦🍝"
    }

    print("Emojilerden filmi tahmin edin!" if TR else "Guess the movie from the emojis!")
    movie, emote = random.choice(list(movies.items()))
    print(f"Emojiler: {emote}" if TR else f"Emojis: {emote}")
    guess = input("Tahmininiz: " if TR else "Your guess: ")
    if guess.lower() == movie.lower():
        print("Doğru!" if TR else "Correct!")
    else:
        print(f"Yanlış! Doğru cevap: {movie}." if TR else f"Wrong! The correct answer was {movie}.")

def get_movie_info():
    moviename = input("Film adı: " if TR else "Enter the movie name: ").strip()
    if not moviename:
        print("Bir film adı girin." if TR else "Enter a movie title.")
        return
    try:
        ia = IMDb()
    except IMDbError:
        # Recent Cinemagoer versions require a populated local database.
        query = quote(moviename, safe="")
        try:
            response = requests.get(f"https://v3.sg.media-imdb.com/suggestion/x/{query}.json", timeout=10)
            response.raise_for_status()
            matches = response.json().get("d") or []
            movie = next((item for item in matches if item.get("id", "").startswith("tt")), None)
        except (requests.RequestException, ValueError):
            print("Film bilgilerine ulaşılamıyor." if TR else "Movie information is unavailable.")
            return
        if movie:
            print(("Film:" if TR else "Title:"), movie.get("l", moviename))
            print(("Yıl:" if TR else "Year:"), movie.get("y", ("Bilgi yok" if TR else "Unavailable")))
            print(("Oyuncular:" if TR else "Cast:"), movie.get("s", ("Bilgi yok" if TR else "Unavailable")))
            print("IMDb URL:", f"https://www.imdb.com/title/{movie['id']}/")
        else:
            print("Film bulunamadı." if TR else "Movie not found")
        return
    try:
        movies = ia.search_movie(moviename)
        if not movies:
            print("Film bulunamadı." if TR else "Movie not found")
            return
        movie = movies[0]
        ia.update(movie)
    except IMDbError:
        print("Film bilgilerine ulaşılamıyor." if TR else "Movie information is unavailable.")
        return

    def listing(key):
        return ", ".join(map(str, movie.get(key) or [])) or ("Bilgi yok" if TR else "Unavailable")

    print(("Yönetmenler:" if TR else "Directors:"), listing("director"))
    print(("Türler:" if TR else "Genres:"), listing("genres"))
    print(("Konu:" if TR else "Plot:"), (movie.get("plot") or [("Bilgi yok" if TR else "Unavailable")])[0])
    print(("Yıl:" if TR else "Year:"), movie.get("year") or ("Bilgi yok" if TR else "Unavailable"))
    print(("Puan:" if TR else "Rating:"), movie.get("rating", ("Bilgi yok" if TR else "Unavailable")))
    runtimes = movie.get("runtimes")
    unit = "dakika" if TR else "minutes"
    duration = f"{runtimes[0]} {unit}" if runtimes else ("Bilgi yok" if TR else "Unavailable")
    print("Süre:" if TR else "Runtime:", duration)
    print(("Diller:" if TR else "Languages:"), listing("languages"))
    print(("İlk 250 sıralaması:" if TR else "Top 250 rank:"), movie.get("top 250 rank") or ("Bilgi yok" if TR else "Unavailable"))
    print(("Yapım şirketleri:" if TR else "Production companies:"), listing("production companies"))
    print("IMDb URL:", ia.get_imdbURL(movie))
    print(("Oyuncular:" if TR else "Cast:"), listing("cast"))

def main_menu():
    while True:
        print("Sinemaya hoş geldiniz!" if TR else "Welcome to the Movie Center!!")
        print("Bir seçenek seçin:" if TR else "Choose an option:")
        print("1. Emojilerden filmi tahmin et" if TR else "1. Guess the movie from emojis")
        print("2. Film bilgilerini ara" if TR else "2. Get movie information")
        print("3. Vizyondaki filmleri göster" if TR else "3. Show Current Movie List")
        print("4. Çıkış" if TR else "4. Exit")
        choice = input("Seçiminiz: " if TR else "Enter your choice: ")

        if choice == '1':
            guess_movie_from_emojis()
        elif choice == '2':
            get_movie_info()
        elif choice == '3':
            movielist()
        elif choice == '4':
            print("İyi seyirler!" if TR else "Thank you for using the Movie Center!")
            break   
        else:
            print("Geçersiz seçim. Tekrar deneyin." if TR else "Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()
