import os
import pycountry
from countryinfo import CountryInfo
import plotly.express as px
import pandas as pd
import requests
from xml.etree import ElementTree
from urllib.parse import quote
from geopy.exc import GeocoderServiceError
import webbrowser
from geopy.geocoders import Nominatim

TR = os.environ.get("PYTHONCITY_LANG") == "tr"


def get_current(countryname):
    try:
        country = pycountry.countries.lookup(countryname)
        info = CountryInfo(country.alpha_2).info()
        codes = info.get("currencies") or []
        if not codes:
            return ("Para birimi bilgisi bulunamadı." if TR else "Currency information unavailable.")
        names = []
        for code in codes:
            currency = pycountry.currencies.get(alpha_3=code)
            names.append(currency.name if currency else code)
        if TR:
            return f"{country.name} para birimi: {', '.join(names)}"
        return f"{country.name} uses {', '.join(names)}."
    except (LookupError, ValueError):
        return ("Ülke veya para birimi bilgisi bulunamadı." if TR else "Country or currency information unavailable.")

def get_details(countryname):
    try:
        info = CountryInfo(countryname).info()
    except (LookupError, ValueError):
        return ("Ülke bulunamadı." if TR else "Country not found.")
    fields = {
        "Country": "name", "Capital": "capital", "Population": "population",
        "Area": "area", "Borders": "borders", "Timezones": "timezones",
        "Currencies": "currencies", "Languages": "languages", "Region": "region",
        "Subregion": "subregion", "Demonym": "demonym", "Native Name": "nativeName",
        "Calling Codes": "callingCodes", "Lat, Long": "latlng", "Translations": "translations",
        "Alt Spellings": "altSpellings", "Wikipedia": "wiki", "ISO Codes": "ISO", "Internet TLD": "tld",
    }
    if TR:
        labels = ["Ülke", "Başkent", "Nüfus", "Yüzölçümü", "Komşular", "Saat dilimleri",
                  "Para birimleri", "Diller", "Bölge", "Alt bölge", "Milliyet", "Yerel ad",
                  "Telefon kodları", "Enlem ve boylam", "Çeviriler", "Diğer adlar", "Vikipedi",
                  "ISO kodları", "İnternet uzantısı"]
        fields = dict(zip(labels, fields.values()))
    return {label: info.get(key) for label, key in fields.items()}

def find_country(countryname):
    try:
        country = pycountry.countries.lookup(countryname)
    except (LookupError, ValueError):
        print("Ülke bulunamadı." if TR else "Country not found.")
        return
    data = pd.DataFrame({'Country': [country.alpha_3], 'Values': [100]})
    fig = px.choropleth(data, locations='Country', color='Values', color_continuous_scale='Inferno', title=f'Country Map Highlighting {country.name}')
    fig.show()

def open_map(location):
    webbrowser.open('https://www.google.com/maps/place/' + quote(location, safe=""))

def fetch_service(url, params):
    try:
        return requests.get(url, params=params, timeout=10)
    except requests.Timeout:
        return requests.get(url, params=params, timeout=(10, 20))

def region_search(region):
    try:
        country = pycountry.countries.lookup(region.replace("_", " "))
    except (LookupError, ValueError):
        return ("Bölge bulunamadı." if TR else "Region not found.")
    try:
        response = fetch_service("https://trends.google.com/trending/rss", {"geo": country.alpha_2})
        response.raise_for_status()
        root = ElementTree.fromstring(response.content)
    except (requests.RequestException, ElementTree.ParseError):
        return ("Trendlere ulaşılamıyor." if TR else "Trend information unavailable.")
    return "\n".join(title.text for title in root.findall("./channel/item/title") if title.text) or ("Trend bulunamadı." if TR else "No trends found.")

def get_weather(city):
    try:
        lookup = fetch_service("https://geocoding-api.open-meteo.com/v1/search", {"name": city, "count": 1})
        lookup.raise_for_status()
        places = lookup.json().get("results")
        if not places:
            return ("Konum bulunamadı." if TR else "Location not found.")
        place = places[0]
        forecast = fetch_service("https://api.open-meteo.com/v1/forecast",
                                 {"latitude": place["latitude"], "longitude": place["longitude"],
                                  "current": "temperature_2m"})
        forecast.raise_for_status()
        celsius = float(forecast.json()["current"]["temperature_2m"])
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return ("Hava durumu alınamadı." if TR else "Weather information unavailable.")
    prefix = f"{city} için sıcaklık:" if TR else f"The temperature in {city} is"
    return (f"{prefix} {celsius:g}\N{DEGREE SIGN}C "
            f"{celsius + 273.15:.2f} K {celsius * 9/5 + 32:.2f}\N{DEGREE SIGN}F (Open-Meteo).")

def get_zip(place):
    geo = Nominatim(user_agent="PythonCity-Consulate")
    try:
        location = geo.geocode(place, addressdetails=True, timeout=10)
    except GeocoderServiceError:
        return ("Posta kodu sorgulanamadı." if TR else "Postal code lookup unavailable.")
    if location is None:
        return ("Konum bulunamadı" if TR else "Location not found")
    return location.raw.get("address", {}).get("postcode", ("Posta kodu bulunamadı." if TR else "Postal code not found."))

def plot_gdp_map():
    data = {
        "Country": [
            "United States", "China", "Japan", "Germany", "India", "United Kingdom", "France", "Brazil", "Canada", "Russia",
            "Italy", "South Korea", "Australia", "Mexico", "Spain", "Indonesia", "Netherlands", "Saudi Arabia", "Turkey", "Switzerland",
            "Taiwan", "Poland", "Sweden", "Belgium", "Argentina", "Thailand", "Nigeria", "Egypt", "Pakistan", "Philippines",
            "Malaysia", "Vietnam", "Bangladesh", "UAE", "South Africa", "Colombia", "Chile", "Iran", "Israel", "Greece",
            "Portugal", "Czech Republic", "Romania", "Hungary", "New Zealand", "Kazakhstan", "Peru", "Ukraine", "Qatar", "Algeria",
            "Morocco", "Iraq", "Kuwait", "Venezuela", "Ecuador", "Slovakia", "Sri Lanka", "Dominican Republic", "Guatemala", "Oman",
            "Bulgaria", "Croatia", "Serbia", "Lithuania", "Slovenia", "Costa Rica", "Uruguay", "Panama", "Latvia", "Estonia",
            "Paraguay", "El Salvador", "Bolivia", "Luxembourg", "Iceland", "Jordan", "Bahrain", "Tunisia", "Lebanon", "Cyprus",
            "Georgia", "Armenia", "Moldova", "Myanmar", "Mongolia", "Bosnia and Herzegovina", "Albania", "North Macedonia", "Malta", "Brunei",
            "Belarus", "Botswana", "Gabon", "Namibia", "Mauritius", "Eswatini", "Suriname", "Guyana", "Lesotho", "Bhutan"
        ],
        "GDP (in Billion USD)": [
            21433, 14343, 5082, 3846, 2875, 2827, 2716, 2055, 1736, 1699,
            2001, 1657, 1393, 1260, 1246, 1119, 912, 792, 761, 703,
            668, 595, 541, 533, 449, 445, 448, 404, 278, 376,
            365, 340, 329, 421, 351, 323, 282, 231, 387, 209,
            237, 246, 248, 171, 206, 181, 202, 153, 183, 169,
            124, 234, 138, 70, 108, 105, 84, 88, 77, 76,
            69, 68, 65, 62, 61, 60, 59, 58, 57, 56,
            55, 54, 53, 52, 51, 50, 49, 48, 47, 46,
            45, 44, 43, 42, 41, 40, 39, 38, 37, 36,
            35, 34, 33, 32, 31, 30, 29, 28, 27, 26
        ]
    }
    df = pd.DataFrame(data)
    fig = px.choropleth(df, locations="Country", locationmode="country names", color="GDP (in Billion USD)", hover_name="Country", color_continuous_scale=px.colors.sequential.Plasma, title="GDP of 100 Countries in 2024")
    fig.show()

def menu():
    print("\n1. Para birimini öğren" if TR else "\n\033[92m1. Get current currency\033[0m")
    print("2. Ülke bilgilerini göster" if TR else "\033[92m2. Get country details\033[0m")
    print("3. Ülkeyi haritada bul" if TR else "\033[92m3. Find country on map\033[0m")
    print("4. Konumu haritada aç" if TR else "\033[92m4. Open map location\033[0m")
    print("5. Bölge trendlerini ara" if TR else "\033[92m5. Search region trends\033[0m")
    print("6. Hava durumunu öğren" if TR else "\033[92m6. Get weather\033[0m")
    print("7. Posta kodu sorgula" if TR else "\033[92m7. Get ZIP code\033[0m")
    print("8. GSYİH haritasını göster" if TR else "\033[92m8. Plot GDP map\033[0m")
    print("0. Çıkış\n" if TR else "\033[91m0. Exit\033[0m\n")

    choice = input("Seçiminiz: " if TR else "\033[93mEnter choice: \033[0m")
    return choice

if __name__ == "__main__":
    print("Konsolosluğa hoş geldiniz!" if TR else "\n\033[94m\tWelcome to Consulate!\033[0m")
    while True:
        choice = menu()
        if choice == "1":
            countryname = input("Ülke adı (İngilizce) veya ülke kodu: " if TR else "\033[93mEnter country name: \033[0m")
            print(get_current(countryname))
        elif choice == "2":
            countryname = input("Ülke adı (İngilizce) veya ülke kodu: " if TR else "\033[93mEnter country name: \033[0m")
            print(get_details(countryname))
        elif choice == "3":
            countryname = input("Ülke adı (İngilizce) veya ülke kodu: " if TR else "\033[93mEnter country name: \033[0m")
            find_country(countryname)
        elif choice == "4":
            location = input("Konum: " if TR else "\033[93mEnter location: \033[0m")
            open_map(location)
        elif choice == "5":
            region = input("Bölge veya ülke kodu: " if TR else "\033[93mEnter region: \033[0m")
            print(region_search(region))
        elif choice == "6":
            city = input("Şehir: " if TR else "\033[93mEnter city: \033[0m")
            print(get_weather(city))
        elif choice == "7":
            place = input("Adres: " if TR else "\033[93mEnter place: \033[0m")
            print(get_zip(place))
        elif choice == "8":
            plot_gdp_map()
        elif choice == "0":
            break
        else:
            print("Geçersiz seçim. Tekrar deneyin." if TR else "\033[91mInvalid choice. Please try again.\033[0m")
