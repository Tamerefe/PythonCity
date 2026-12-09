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

def movielist():
    print("Current Movie List:")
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
        print(f"{movie}: {textToEmote(emote)}")
    print("🎟️  represents the number of tickets left for the movie.\n")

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

    print("Guess the movie from the emojis!")
    movie, emote = random.choice(list(movies.items()))
    print(f"Emojis: {emote}")
    guess = input("Your guess: ")
    if guess.lower() == movie.lower():
        print("Correct!")
    else:
        print(f"Wrong! The correct answer was {movie}.")

def get_movie_info():
    moviename = input("Enter the movie name: ").strip()
    if not moviename:
        print("Enter a movie title.")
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
            print("Movie information is unavailable.")
            return
        if movie:
            print("Title:", movie.get("l", moviename))
            print("Year:", movie.get("y", "Unavailable"))
            print("Cast:", movie.get("s", "Unavailable"))
            print("IMDb URL:", f"https://www.imdb.com/title/{movie['id']}/")
        else:
            print("Movie not found")
        return
    try:
        movies = ia.search_movie(moviename)
        if not movies:
            print("Movie not found")
            return
        movie = movies[0]
        ia.update(movie)
    except IMDbError:
        print("Movie information is unavailable.")
        return

    def listing(key):
        return ", ".join(map(str, movie.get(key) or [])) or "Unavailable"

    print("Directors:", listing("director"))
    print("Genres:", listing("genres"))
    print("Plot:", (movie.get("plot") or ["Unavailable"])[0])
    print("Year:", movie.get("year") or "Unavailable")
    print("Rating:", movie.get("rating", "Unavailable"))
    runtimes = movie.get("runtimes")
    print("Runtime:", f"{runtimes[0]} minutes" if runtimes else "Unavailable")
    print("Languages:", listing("languages"))
    print("Top 250 rank:", movie.get("top 250 rank") or "Unavailable")
    print("Production companies:", listing("production companies"))
    print("IMDb URL:", ia.get_imdbURL(movie))
    print("Cast:", listing("cast"))

def main_menu():
    while True:
        print("Welcome to the Movie Center!!")
        print("Choose an option:")
        print("1. Guess the movie from emojis")
        print("2. Get movie information")
        print("3. Show Current Movie List")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            guess_movie_from_emojis()
        elif choice == '2':
            get_movie_info()
        elif choice == '3':
            movielist()
        elif choice == '4':
            print("Thank you for using the Movie Center!")
            break   
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()