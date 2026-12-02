
import os
import requests

API_URL = "https://api.restcountries.com/countries/v5"
API_KEY = os.getenv("RESTCOUNTRIES_API_KEY")

HEADERS = {
    "Authorization": f"Bearer {API_KEY}"
}

PARAMS = {
    "response_fields": "names.common,capitals,region,population",
    "limit": 25,
    "offset": 0
}


def fetch_countries():
    if not API_KEY:
        print("No API key found.")
        print("Set RESTCOUNTRIES_API_KEY in your terminal.")
        return []

    countries = []
    offset = 0

    try:
        while True:
            PARAMS["offset"] = offset

            response = requests.get(
                API_URL,
                headers=HEADERS,
                params=PARAMS,
                timeout=15
            )

            response.raise_for_status()

            data = response.json().get("data", {})
            objects = data.get("objects", [])
            meta = data.get("meta", {})

            for item in objects:
                name = item.get("names", {}).get("common", "Unknown")

                capitals = item.get("capitals", [])
                capital = (
                    capitals[0].get("name", "N/A")
                    if capitals
                    else "N/A"
                )

                country = {
                    "name": name,
                    "capital": capital,
                    "region": item.get("region", "Unknown"),
                    "population": item.get("population", 0)
                }

                countries.append(country)

            if not meta.get("more", False):
                break

            offset += meta.get("count", len(objects))

            if not objects:
                break

        print(f"Successfully loaded {len(countries)} countries.")
        return countries

    except requests.exceptions.RequestException as error:
        print(f"Request error: {error}")
        return []

    except (KeyError, ValueError) as error:
        print(f"Data processing error: {error}")
        return []


def search_by_name(countries):
    search_term = input("Enter country name: ").strip().lower()

    matches = [
        country for country in countries
        if search_term in country["name"].lower()
    ]

    if not matches:
        print("No countries found.")
        return

    for country in matches:
        display_country(country)


def filter_by_region(countries):
    region = input("Enter region: ").strip().lower()

    matches = [
        country for country in countries
        if country["region"].lower() == region
    ]

    if not matches:
        print("No countries found in that region.")
        return

    matches.sort(
        key=lambda country: country["population"],
        reverse=True
    )

    for country in matches:
        display_country(country)


def display_country(country):
    print("\n------------------------------")
    print(f"Country:    {country['name']}")
    print(f"Capital:    {country['capital']}")
    print(f"Region:     {country['region']}")
    print(f"Population: {country['population']:,}")
    print("------------------------------")


def main():
    countries = fetch_countries()

    if not countries:
        return

    while True:
        print("\n===== COUNTRY EXPLORER =====")
        print("1. Search country by name")
        print("2. Filter countries by region")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            search_by_name(countries)

        elif choice == "2":
            filter_by_region(countries)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


main()
